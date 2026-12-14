# Boolean block sensitivity versus polynomial degree — a 15/32 bound and a gap for three relaxations

Research draft · 14 December 2026 · Built together with Astra 6.3

[Result](results/boolean-block-sensitivity/README.md) · [Proof](results/boolean-block-sensitivity/PROOF.md) · [Prior work and verification](results/boolean-block-sensitivity/REVIEW.md)

How many disjoint groups of input bits can each flip the output of a Boolean function at the same input? For functions of real polynomial degree at most d, we prove that the asymptotic upper constant for block sensitivity is strictly below 15/32 (0.46875).

Three polynomial relaxations have the same limiting constant, between 0.484924 and 0.484925. The proof builds on [Lluís Eriksson’s 0.49 bound](https://airr.science/papers/ARR-2026-108H82307J8WMRKW/) and tracks pairs of sign-changing edges on squares of the Boolean cube.

## Verify the arithmetic

Run from this directory with Bash, Python 3.10+ and diff.

~~~sh
bash checks/boolean-block-sensitivity/replay.sh
~~~

The checks run offline with the Python standard library. The analytic proof awaits independent review.
