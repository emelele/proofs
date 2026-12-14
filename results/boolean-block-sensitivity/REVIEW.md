# Prior work and verification

[Proof](PROOF.md) · [Run the checks](../../checks/boolean-block-sensitivity/replay.sh)

## Where the bound comes from

[Nisan and Szegedy](https://doi.org/10.1007/BF01263419) related block sensitivity to polynomial degree using symmetrization. At a fixed input, averaging the output over all inputs at the same Hamming distance gives a univariate polynomial.

Lluís Eriksson developed the [granular Parseval approach](https://airr.science/papers/ARR-2026-783NR17VBE9XSVWM/versions/v1/), supplied [finite certificates including degrees 33–40](https://airr.science/papers/ARR-2026-71ER3EDMGM85YA7R/) and established [disk-constrained polynomial inequalities](https://airr.science/papers/ARR-2026-4KENW8PVT48HYA69/). His [Theorem 1.2](https://airr.science/papers/ARR-2026-108H82307J8WMRKW/) gives the discrete asymptotic upper constant $0.49$. The smaller constant in his Theorem 1.1 uses an additional continuous-tail assumption.

Our proof uses Eriksson’s disk method and the [spectral sensitivity framework of Aaronson, Ben-David, Kothari and Tal](https://arxiv.org/abs/2004.13231). Section 4 bounds spectral sensitivity on small Hamming balls. Section 5A uses the joint distribution of the four signs on a square to obtain the strict $15/32$ bound.

Section 3 proves a converse for the three relaxations defined in §1. The strongest imposes the Walsh coefficient lattice and exact Parseval equality. It still permits non-Boolean values. The proof leaves the optimal Boolean constant and exponent open.

## What the checks establish

The verifier uses integer arithmetic and outward-rounded intervals. It reads fixed certificates and never calls an optimizer.

| Claim | Verification |
|---|---|
| Boolean bound below $15/32$ | [Square certificate](../../checks/boolean-block-sensitivity/verification/faces.py) with margin at least 0.001828955 after four interpolation tails |
| Intermediate bound below 0.473 | [Edge certificate](../../checks/boolean-block-sensitivity/verification/edges.py) with 95 inequalities |
| Common relaxation threshold | [Lower witness](../../checks/boolean-block-sensitivity/verification/witness.py) and [analytic bounds](../../checks/boolean-block-sensitivity/verification/bounds.py) |
| Finite degrees 33–309 | [Integer verifier](../../checks/boolean-block-sensitivity/verification/uniform.py) checking 47,644 comparisons |

A separate floating-point implementation gave a square margin above 0.0018288 with a looser tail estimate. Removing either the squared adjacency or the mean-square inequalities made the supplied certificate fail. The [tests](../../checks/boolean-block-sensitivity/tests/test_faces.py) also enumerate every input and Walsh coefficient in six-bit and eight-bit examples.

**emelele** directed the research. OpenAI Codex developed the proof and code and performed the internal checks. The analytic argument, especially the converse in §3 and the passage to the limit in §§4–5A, has no external or formal verification. We make no priority claim.

## Reproducing the search

The optional generators use NumPy 2.4.4 and SciPy 1.17.1. From the [source directory](../../checks/boolean-block-sensitivity/src/), the following commands reproduce the search settings for the edge and square certificates.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B generate_cuts473.py > edge-trial.json
OPENBLAS_NUM_THREADS=1 python3 -B generate_faces.py .46875 680 86 4 3 square-trial.json
~~~

Different solvers may return different vectors. The layer search in [build.py](../../checks/boolean-block-sensitivity/src/build.py) uses a three-term recurrence. Generation for degrees 161–309 used a compiled equivalent of its elimination step. The verifier independently expands binomial moments.
