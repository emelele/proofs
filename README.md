# Mathematical Proofs

Proof drafts and reproducible computational checks. Each result page gives the statement, review status, replay instructions and citation.

## Results

| Result | Scope | Review |
| --- | --- | --- |
| [Maximum energy of integral circulant graphs](results/icg-large-primes/) | All maximizing divisor sets for sufficiently large odd primes at fixed exponents | Internally checked draft · priority open |

[Machine-readable catalogue](catalogue.json) · [Verification code](checks/)

## How to cite

Use the citation on the result page for a specific finding. For the entire first snapshot, cite [Mathematical Proofs v0.1.0 on Zenodo](https://doi.org/10.5281/zenodo.25184221). Later edits on GitHub are outside that snapshot.

## Verify the collection

Run from the repository root with Bash, Python 3.9+, GNU g++ with C++17 and 128-bit integer support, and `diff`. The checks run offline using the Python standard library.

```sh
bash verify.sh
```

The script compiles in a temporary directory, runs the checks and compares their output with the saved transcripts.

## Repository layout

Each entry pairs `results/<id>/` (overview, proof and review) with `checks/<id>/` (code, inputs and expected output). The root verifier runs every entry in the catalogue.

OpenAI Codex developed the first entry under human direction.
