# Upward jumps in Penney’s ante — all length caps and sharp asymptotic bounds

Can a fairer coin help a longer word win? In each race, two words wait for their first appearance in the same random bit stream. Count the races in which the longer word wins more than half the time. At length cap five, increasing the probability of a 1 from 0.4709 to 0.4710 raises the count from **27 to 28**. At 0.4800 it falls to **24**. No race ties at any of these three biases.

[Tony Newton](https://doi.org/10.5281/zenodo.24748728) already proved genuine increases for infinitely many length caps. We extend his specific jump to **every cap from five onward**. We also study how many peaks can occur, how large a single jump or a net rise can be, and how many races must be removed to restore monotonicity.

**Internally checked research draft, 14 December 2026.** Built together with Astra 6.3. OpenAI Codex developed the proofs, software and internal checks with AI subagent review. External review and priority remain open. No formal verification.

[Proof map and exact counts](PROOF.md) · [Prior work and limits](REVIEW.md) · [All-cap proof](newton.md)

## Verification

Use Bash, Python 3.11 with SymPy 1.14.0, GNU coreutils and diff. The extended run also uses GNU g++ with C++17 and undefined-behavior trap support. From the archive or repository root, run either command offline.

```sh
bash checks/penney-peaks/replay.sh
bash checks/penney-peaks/replay.sh --full
```

The second command adds exhaustive race checks through cap 12 at selected biases and an independent C++ enumeration. At cap 64 the totals come from counting arguments. The programs check those computations and representative races. The proofs of the asymptotic statements require mathematical review.

## How to cite

emelele, *Upward jumps in Penney’s ante — all length caps and sharp asymptotic bounds*, v1.0.0, 2026. Zenodo software archive. [doi:10.5281/zenodo.25208554](https://doi.org/10.5281/zenodo.25208554) · [Download BibTeX](citation.bib) · [GitHub release](https://github.com/emelele/proofs/releases/tag/penney-peaks-v1.0.0) · [Source](https://github.com/emelele/proofs/tree/83c432ccab1e983a5d4ba656d99430c6fb8326ae).
