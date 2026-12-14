"""Generate signed layer inequalities. Discovery only, checked independently."""
from math import comb, pi, sin
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog


def nodes(d, n, density):
    # Dense sampling near the sensitive endpoint, a sparser cosine grid elsewhere.
    if d < 33:
        return list(range(n + 1))
    m = round(d * density)
    grid = {round(n * sin(pi * j / (2 * m)) ** 2) for j in range(m)}
    return sorted(grid | set(range(30)) | set(range(n - 8, n + 1)))


def matrix(d, n, layers, bits):
    # Row j consists of normalized Krawtchouk samples, then 2^(1-d) I.
    row, prev = [1] * len(layers), [0] * len(layers)
    table = []
    for j in range(d + 1):
        col = [0] * (d + 1)
        col[j] = 1 << (bits - d + 1)
        table.append([(x << bits) // comb(n, j) for x in row] + col)
        prev, row = row, [((n - 2*k)*x - (n+1-j)*y) // (j+1)
                          for x, y, k in zip(row, prev, layers)]
    return table


def eliminate(table, bits):
    # Fixed-point Gauss-Jordan on the whole row space. Do not pivot on w1.
    pivots = []
    for i, row in enumerate(table):
        p = max(range(len(row)), key=lambda j: abs(row[j]) if j != 1 else -1)
        a = row[p]
        row = table[i] = [(b << bits) // a for b in row]
        for j, other in enumerate(table):
            z = other[p]
            if j != i and z:
                table[j] = [x - ((y*z) >> bits) for x, y in zip(other, row)]
        pivots.append(p)
    return pivots


def solve(d, n, density):
    layers = nodes(d, n, density)
    bits = 2*d + 88
    table = matrix(d, n, layers, bits)
    pivots = eliminate(table, bits)
    A = np.array(table, dtype=float) * 2.**(-bits)
    D, m = d + 1, len(layers)
    # w_1 = -1. Split remaining signed weights except w_0. Free variables
    # t_j absorb the scaled moment errors. Minimize -w_0 + ||w_>=2||_1 + ||t||_inf.
    eq = np.column_stack([A[:, 0], A[:, 2:m], -A[:, 2:m], A[:, m:], np.zeros(D)])
    ub = np.column_stack([np.zeros((2*D, 2*m-3)), np.vstack((np.eye(D), -np.eye(D))),
                          -np.ones(2*D)])
    obj = np.r_[-1, np.ones(2*m-4), np.zeros(D), 1]
    lp = linprog(obj, A_ub=ub, b_ub=np.zeros(2*D), A_eq=eq, b_eq=A[:, 1],
                 bounds=[(None, None)] + [(0, None)]*(2*m-4) + [(None, None)]*D
                        + [(0, None)], method="highs", options={"threads": 1})
    if not lp.success:
        raise ArithmeticError(lp.message)
    r = lp.x
    values = [r[0], -1., *(r[1:m-1] - r[m-1:2*m-3]), *r[2*m-3:-1]]
    x = [int(a * (1 << bits)) for a in values]
    for row, p in zip(table, pivots):
        x[p] -= sum(i*j for i, j in zip(x, row)) >> bits
    return [[a, b >> (bits-d-52)] for a, b in zip(layers, x) if b >> (bits-d-52)]


def passes(d, n, data):
    # Unnormalized recurrence. The standalone audit uses binomial expansion.
    w = dict(data)
    gap = w.get(0, 0) - w.get(1, 0) - sum(abs(v) for a, v in data if a >= 2)
    row, prev = [1] * len(data), [0] * len(data)
    for j in range(d + 1):
        lhs = abs(sum(x*v for x, (_, v) in zip(row, data))) << (d-1)
        if lhs >= gap*comb(n, j):
            return False
        prev, row = row, [((n-2*k)*x - (n+1-j)*y) // (j+1)
                          for x, y, (k, _) in zip(row, prev, data)]
    return True


def threshold(d):
    if d >= 33:
        return (49*d*d + 99)//100
    if d >= 19:
        return (d*d + 1)//2
    return d*d//2 + 3


def main():
    start, stop = map(int, sys.argv[1:3])
    dest = Path(sys.argv[3])
    with dest.open("x") as f:
        for d in range(start, stop + 1):
            t = time.monotonic()
            n = threshold(d)
            for density in ([2, 4, 8, 16] if d >= 33 else [1]):
                data = solve(d, n, density)
                if passes(d, n, data):
                    break
            else:
                raise ArithmeticError(f"no certificate for {d}, {n}")
            print(json.dumps([d, n, data], separators=(',', ':')), file=f, flush=True)
            print(d, n, len(data), density, round(time.monotonic()-t, 3), flush=True)


if __name__ == "__main__":
    main()
