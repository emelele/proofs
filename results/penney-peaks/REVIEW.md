# Prior work and verification

## What was already known

[Drexel, Peng and Richey](https://doi.org/10.37236/13609) proposed eventual monotonicity in Conjecture 1. We use their overlap identity (Theorem 4, equation 6) and fair-coin analysis (Theorem 8). [Romman](https://github.com/aliromman/math/tree/main/conjectures/PenneyBias) reports an exact-tie counterexample. [Newton](https://doi.org/10.5281/zenodo.24748728) already proved a genuine upward jump for caps 4^j+3 with j≥1 and reported computational evidence through 35. See also [Richey’s update](https://jfrichey.github.io/pagedocs/ai/penney-ante-updates.pdf).

We claim no priority for disproving the conjecture. The proposed extension keeps Newton’s race and isolates its root for every cap ≥5 without requiring general irreducibility. The other results quantify the frequency and size of increases and the minimum cost of deleting races. See the [proof map](PROOF.md) for precise domains and constants.

[Gao](https://github.com/Leo66Gao/solved-conjectures/tree/main/35-biased-penney-races) studies fixed biases and removal of a vanishing fraction of races. Our extremal biases can depend on the cap. Related work includes [Schubr on weak bias](https://doi.org/10.5281/zenodo.24801158), [Harju and Nowotka on borders](https://doi.org/10.1016/j.tcs.2005.03.040), [best responses](https://doi.org/10.5281/zenodo.25027600) and [constant symmetry](https://doi.org/10.5281/zenodo.25025459).

A literature, citation, GitHub and DOI search through 14 December 2026 found no matching all-cap proof or sharp aggregate bounds. Indexing delays, unpublished work and other formulations leave priority open.

## What the checks establish

The [replay](../../checks/penney-peaks/replay.sh) checks saved outputs and exact symbolic identities. Small caps use polynomial root isolation. At cap 64 a prefix-state calculation checks representative races independently of overlap scores. Inclusion–exclusion checks counting coefficients against the recurrence. The extended run also compares an independent C++ enumeration with the signed spectrum calculations. The scripts use Python, SymPy and GNU tools. No third-party libraries are bundled.

Finite checks cannot establish uniform error bounds. In particular, review the [small-bias derivative argument](exclusion.md), [late gains](cubic.md), [period counts](sparse.md) and [shared Gaussian transition](spectrum.md). The proofs were internally reviewed by AI agents. No external referee or proof assistant has certified them.
