# Maximum energy of integral circulant graphs at sufficiently large odd primes

Research directed by [**emelele**](https://github.com/emelele) · [Cite this release](#how-to-cite)

[Spectral graph theory](../../README.md) · 14 December 2026 · Internally checked draft

For a graph on $2\cdot10007^2\cdot10009^2$ vertices, there are **131,071** nonempty choices of gcd divisors. Only **three** attain the maximum energy of **260,772,855,818,956,424**. [Exhaustive enumeration](../../checks/icg-large-primes/graphs.txt) confirms all three.

Can we find every maximizing set without trying them all? The draft gives a formula for orders $2m$ with $m$ odd. For any fixed pattern of exponents, the odd primes must exceed an explicit bound, but the formula requires no minimum gap between them. In the example above, the bound is 6,400.

[Proof](PROOF.md) · [Review and prior work](REVIEW.md) · [Checks](../../checks/icg-large-primes/) · [Catalogue](../../catalogue.json)

| Evidence | Status |
| --- | --- |
| Computer-assisted argument | Draft, internally checked |
| Exact computational checks | Passed |
| Formal proof and external review | Pending |
| Priority | Unresolved, several known special cases |

## Reproduce this result

From the repository root, with the [collection prerequisites](../../README.md#verify-the-collection), run

```sh
bash checks/icg-large-primes/replay.sh
```

The [review](REVIEW.md) distinguishes computations used in the proof from tests on individual graphs.

## How to cite

**emelele** (research direction). *Maximum energy of integral circulant graphs at sufficiently large odd primes*. v0.1.0, 14 December 2026. Zenodo. [doi:10.5281/zenodo.25184221](https://doi.org/10.5281/zenodo.25184221).

[Download BibTeX](citation.bib) · [GitHub release](https://github.com/emelele/proofs/releases/tag/v0.1.0) · [Archived proof](https://github.com/emelele/proofs/blob/v0.1.0/results/icg-large-primes/PROOF.md)

OpenAI Codex developed the proof and code and performed the internal checks. Independent review and priority remain open.
