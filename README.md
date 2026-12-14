# Mathematical Proofs

Research directed by [**emelele**](https://github.com/emelele). OpenAI Codex developed the proofs, code and internal checks. Each result page gives the statement, review status, replay instructions and citation.

## Results

| Result | Scope | Review | Cite this release |
| --- | --- | --- | --- |
| [Maximum energy of integral circulant graphs](results/icg-large-primes/) | All maximizing divisor sets for sufficiently large odd primes at fixed exponents | Internally checked draft · priority open | [DOI](https://doi.org/10.5281/zenodo.25184221) · [BibTeX](results/icg-large-primes/citation.bib) |
| [Boolean block sensitivity versus polynomial degree](results/boolean-block-sensitivity/) | Asymptotic upper bound below 15/32 and a strict gap for three polynomial relaxations | Research draft · arithmetic checked | [DOI](https://doi.org/10.5281/zenodo.25207443) · [BibTeX](results/boolean-block-sensitivity/citation.bib) |
| [Upward jumps in Penney’s ante](results/penney-peaks/) | Every cap from five, cubic peak counts and sharp asymptotic bounds | Internally checked draft · priority open | [Source](https://github.com/emelele/proofs/tree/3a75f57c1460f8206fd456f7a3dd01128f55d5d5) |

[Machine-readable catalogue](catalogue.json) · [Verification code](checks/)

## How to cite

Use the version DOI and BibTeX for the result you used. The archives share a Zenodo project, so the project DOI can point to a different finding. For changes after a release, include the exact Git commit.

## Verify the collection

Run from the repository root with Bash, Python 3.11 with SymPy 1.14.0, GNU coreutils, GNU g++ with C++17 and 128-bit integer support, and `diff`. The checks run offline.

```sh
bash verify.sh
```

The script compiles in a temporary directory, runs the checks and compares their output with the saved transcripts.

## Repository layout

Each entry pairs `results/<id>/` (overview, proof and review) with `checks/<id>/` (code, inputs and expected output). The root verifier runs every entry in the catalogue.

See each result page for credits and prior work.
