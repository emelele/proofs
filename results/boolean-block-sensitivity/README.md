# Boolean block sensitivity versus polynomial degree — a 15/32 bound and a gap for three relaxations

Research directed by [**emelele**](https://github.com/emelele) · [Cite this release](#how-to-cite)

[Proof](PROOF.md) · [Prior work and verification](REVIEW.md) · [Certificates and code](../../checks/boolean-block-sensitivity/)

How many disjoint groups of input bits can each flip a Boolean function’s output at the same input? This number, maximized over inputs, is its **block sensitivity**.

Let $B_d$ be the largest block sensitivity of a total Boolean function of real polynomial degree at most $d$. We prove

$$
\limsup_{d\to\infty}\frac{B_d}{d^2}<\frac{15}{32}=0.46875.
$$

[Lluís Eriksson’s Theorem 1.2](https://airr.science/papers/ARR-2026-108H82307J8WMRKW/) gives an upper constant of $0.49$. We use his disk estimates and count how often two sign-changing edges meet on a square of the Boolean cube. The exponent remains open.

## What layer averages miss

Three polynomial relaxations have the **same limiting constant**, between $0.484924$ and $0.484925$. Even the strongest leaves a gap.

Take $n=\lfloor 0.48d^2\rfloor$ for sufficiently large $d$. A real polynomial of degree at most $d$ can equal $+1$ at zero and $-1$ after **every** single-bit flip. It can even agree with parity outside a subcube occupying only a $2^{-\lfloor d/200\rfloor}$ fraction of the inputs. Inside that subcube it can take values outside $[-1,1]$. A Boolean function of the same degree cannot have those one-bit answers.

[Section 3](PROOF.md#3-exact-limiting-problem) constructs the polynomial. It satisfies the individual Fourier coefficient spacing, exact mean square and all layer bounds in the strongest relaxation.

## Finite degrees

The $15/32$ result is asymptotic. These separate bounds hold at every degree from the indicated starting point.

| Starting degree | Upper bound on block sensitivity |
|---:|---:|
| 33 | $<0.49d^2$ |
| 3,000 | $<0.486d^2$ |
| 25,000 | $<0.485d^2$ |
| 100,000,000 | $<0.48492499d^2$ |

## Reproduce the arithmetic

From the repository or extracted archive root, use Bash, Python 3.10+ and diff.

~~~sh
bash checks/boolean-block-sensitivity/replay.sh
~~~

The checks run offline with the Python standard library. The analytic argument awaits independent review.

## How to cite

**emelele** (research direction). *Boolean block sensitivity versus polynomial degree — a 15/32 bound and a gap for three relaxations*. v1.0.0, 14 December 2026. Zenodo. [doi:10.5281/zenodo.25207443](https://doi.org/10.5281/zenodo.25207443).

[Download BibTeX](citation.bib) · [GitHub release](https://github.com/emelele/proofs/releases/tag/boolean-block-sensitivity-v1.0.0) · [Archived proof](https://github.com/emelele/proofs/blob/boolean-block-sensitivity-v1.0.0/results/boolean-block-sensitivity/PROOF.md)

OpenAI Codex developed the proof and code and performed the internal checks. Independent review and priority remain open.
