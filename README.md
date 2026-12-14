# LEMMA · Mathematical proofs

A small collection of mathematical manuscripts, executable checks and notes on prior work.

## Graph theory

### [Maximum energy of integral circulant graphs at sufficiently large odd primes](results/icg-large-primes/PROOF.md)

Which choices of divisors give a graph the largest sum of absolute adjacency eigenvalues? For orders twice an odd number, this draft gives a formula and lists every winning choice when the odd primes exceed an explicit bound. The exponents can have any fixed pattern, even when the primes are close together.

**Worked example.** For order $2\cdot10007^2\cdot10009^2$ the threshold is 6,400. The formula predicts energy **260,772,855,818,956,424** and three winning divisor sets. [Exhaustive enumeration](checks/icg-large-primes/graphs.txt) agrees across all 131,071 nonempty choices.

[Proof](results/icg-large-primes/PROOF.md) · [Review and prior work](results/icg-large-primes/REVIEW.md) · [Checks](checks/icg-large-primes/) · [Catalogue](catalogue.json)

| Evidence | Status |
| --- | --- |
| Computer-assisted argument | Draft, internally checked |
| Exact computational checks | Passed |
| Formal proof and external review | Pending |
| Priority | Unresolved, several known special cases |

## Reproduce

From this folder run the following command with Bash, Python 3.9 or later, GNU g++ with C++17 and 128-bit integer support, and diff. No network access or Python packages are needed.

```sh
bash verify.sh
```

The script compiles in a temporary directory, runs the checks and compares their output with the saved transcripts. The [review](results/icg-large-primes/REVIEW.md) distinguishes the computation used in the proof from tests on individual graphs.

## Adding a result

Use matching folders under `results/` and `checks/`. Include a precise statement, proof, review status, references and replay instructions. Register the entry in `catalogue.json` and link it here.

OpenAI Codex developed the first entry under human direction. The collection layout takes inspiration from [Hazqeel Aryffin’s solved repository](https://github.com/Hazqeel09/solved).
