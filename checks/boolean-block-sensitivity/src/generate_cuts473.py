"""Find a candidate joint q,p witness by truncated interpolation.

Run OPENBLAS_NUM_THREADS=1 python generate_cuts473.py > candidate.json.
The independent verifier must check the proposed witness, including both
discarded tails. Different numerical libraries can choose different duals.
"""

import json
import warnings

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import linprog, OptimizeWarning

T, K = 2.6544, 1.3272
N, J = 1450, 190
ROUNDS = 5
SCALE = 10**10


def cardinal(points, frequency, count):
    """Truncated cardinal matrix for the relocated sine zeros."""
    i = np.arange(1, count + 1)
    original = i**2 * (np.pi / frequency)**2
    moved = np.maximum(i, np.rint(original))
    if frequency == T:
        moved[0] = 2
    nodes = np.r_[0, moved]

    def kernel(y):
        return (y * np.sinc(frequency * np.sqrt(y) / np.pi)
                * np.prod((1 - y / moved) / (1 - y / original)))

    def derivative(y):
        return (-np.sinc(frequency * np.sqrt(y) / np.pi)
                * np.prod(np.where(moved == y, 1, 1 - y / moved)
                          / (1 - y / original)))

    slopes = np.r_[1, [derivative(y) for y in moved]]

    def row(y):
        if y in nodes:
            return (nodes == y).astype(float)
        return kernel(y) / (y - nodes) / slopes

    return np.array([row(y) for y in points]), nodes


def generate():
    x = np.arange(N + 1)
    q_card, s = cardinal(x, T, J)
    p_card, v = cardinal(x[:-1], 2 * T, 2 * J)
    # Approximate q by baseline - cost_matrix @ deficits at the shifted
    # q nodes. Approximate p directly by p_card @ p_values.
    sign = (-1.0)**np.arange(J + 1)
    baseline = np.cos(T * np.sqrt(x)) + q_card @ (sign - np.cos(T * np.sqrt(s)))
    cost_matrix = q_card * sign
    # Minimize the contribution to q(1) from the deficits, while imposing
    # q(1) = -1 in the local Boolean inequalities.
    objective = np.r_[-cost_matrix[1], np.zeros_like(v)]
    baseline[1], cost_matrix[1] = -1, 0
    bounds = ([(0, 0)] + [(0, 2)] * J + [(1, 1)]
              + [(0, min(1, K / np.sqrt(t + 1))) for t in v[1:]])

    matrix, rhs, labels = [], [], []
    def add(k, tag, q, p, constant=0):
        """Impose constant + q @ q_values[k:] + p @ p_values[k:] >= 0."""
        matrix.append(np.r_[-np.array(q) @ cost_matrix[k:k + len(q)],
                            np.array(p) @ p_card[k:k + len(p)]])
        rhs.append(-constant - np.array(q) @ baseline[k:k + len(q)])
        labels.append((k, tag))

    for k in range(N):
        add(k, 0, [.5, -.5], [1])
        add(k, 1, [-.5, .5], [1])
        add(k, 2, [-.5, -.5], [-1], 1)
        add(k, 3, [.5, .5], [-1], 1)
    for iteration in range(ROUNDS + 1):
        with warnings.catch_warnings():
            # SciPy forwards the HiGHS thread option with a warning.
            warnings.filterwarnings("ignore", "Unrecognized options detected.*threads",
                                    category=OptimizeWarning)
            result = linprog(objective, -np.array(matrix), -np.array(rhs),
                             bounds=bounds,
                             options={"primal_feasibility_tolerance": 1e-9,
                                      "dual_feasibility_tolerance": 1e-9,
                                      "threads": 1})
        if not result.success:
            raise RuntimeError(result.message)
        if iteration == ROUNDS:
            break

        q = baseline - cost_matrix @ result.x[:J + 1]
        p = p_card @ result.x[J + 1:]
        for first in (1, -1):
            # The sensitivity graph splits by the product of the sign
            # and layer parity. Search vectors on one part at a time.
            signs = first * (-1)**x
            diagonal = -K * (1 + signs * q)
            edges = np.sqrt(x[1:]) * (p - signs[:-1] * np.diff(q) / 2)
            _, eigvecs = eigh_tridiagonal(diagonal, edges, select="v",
                                          select_range=(1e-5, 100))
            for vec in eigvecs.T:
                z = np.rint(1e6 * np.abs(vec))
                z[z < 1000] = 0
                nonzero = np.flatnonzero(z)
                if nonzero.size < 2:
                    continue
                start = int(nonzero[0])
                stop = int(nonzero[-1]) + 1
                local = signs[start:stop]
                coeff = z[start:stop] / 1e6
                f = coeff[:-1] * coeff[1:] * np.sqrt(x[start + 1:stop])
                a = K * local * coeff**2
                a[:-1] -= f * local[:-1]
                a[1:] += f * local[:-1]
                tag = (int(local[0]), z[start:stop].astype(int).tolist())
                add(start, tag, a, -2 * f, K * (coeff @ coeff))

    weights, cuts = [], []
    for y, (k, tag) in zip(-result.ineqlin.marginals, labels):
        if y < 1 / SCALE:
            continue
        w = int(round(y * SCALE))
        if isinstance(tag, tuple):
            cuts.append([k, tag[0], w, tag[1]])
        else:
            weights.append([k, tag, w])
    return dict(T=str(T), K=str(K), N=N, J=J,
                q_nodes=s[1:].astype(int).tolist(),
                p_nodes=v[1:].astype(int).tolist(),
                z={}, weights=weights, cuts=cuts)


if __name__ == "__main__":
    print(json.dumps(generate(), indent=1), end="")
