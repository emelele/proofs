# Mathematical Proofs

[Mathematical Proofs v0.1.0 on Zenodo · DOI 10.5281/zenodo.25184221](https://doi.org/10.5281/zenodo.25184221)

Proof drafts and the code used to check them. Each entry records what was proved, what was tested and what remains open.

## [Maximum energy of integral circulant graphs](results/icg-large-primes/PROOF.md)

For a graph on $2\cdot10007^2\cdot10009^2$ vertices, there are **131,071** nonempty choices of gcd divisors. Only **three** attain the maximum energy of **260,772,855,818,956,424**. [Exhaustive enumeration](checks/icg-large-primes/graphs.txt) confirms all three.

Can we find every maximizing set without trying them all? The draft gives a formula for orders $2m$ with $m$ odd. For any fixed pattern of exponents, the odd primes must exceed an explicit bound, but the formula requires no minimum gap between them. In the example above, the bound is 6,400.

[Proof](results/icg-large-primes/PROOF.md) · [Review and prior work](results/icg-large-primes/REVIEW.md) · [Checks](checks/icg-large-primes/) · [Catalogue](catalogue.json)

| Evidence | Status |
| --- | --- |
| Computer-assisted argument | Draft, internally checked |
| Exact computational checks | Passed |
| Formal proof and external review | Pending |
| Priority | Unresolved, several known special cases |

## Run the checks

Run from the repository root with Bash, Python 3.9+, GNU g++ with C++17 and 128-bit integer support, and `diff`. The checks run offline using the Python standard library.

```sh
bash verify.sh
```

The script compiles in a temporary directory, runs the checks and compares their output with the saved transcripts. The [review](results/icg-large-primes/REVIEW.md) distinguishes the computation used in the proof from tests on individual graphs.

## Adding a result

Use matching folders under `results/` and `checks/`. Include a precise statement, proof, review status, references and replay instructions. Register the entry in `catalogue.json` and link it here.

OpenAI Codex developed the first entry under human direction.
