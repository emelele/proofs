# What the checks establish

[Manuscript](PROOF.md) · [Collection](../../README.md) · 14 December 2026

**Internal review only.** **emelele** directed the research. OpenAI Codex developed and audited this proof. A second Codex agent reviewed the main inequality and equality argument. The draft has no Lean formalization or external referee report. Priority remains open.

## Computational part of the proof

In §2, equation (2) is an inequality on four real parameters. The text treats two regions analytically. [C++](../../checks/icg-large-primes/boxes.cpp) and [Python](../../checks/icg-large-primes/verify.py) bound the rest with outward-rounded intervals. One counts 17,263 visited boxes, the other counts 8,456 strict leaves. Both use the same mathematical reduction. The spectral argument, the consistency of neighboring boxes in §3 and the error bound in §4 require mathematical review.

## Additional tests

Run `bash verify.sh` from the collection root. The [transcript](../../checks/icg-large-primes/checks.txt) also includes the following tests.

- [families.py](../../checks/icg-large-primes/families.py) checks all monotone families through five bits against maximal cross-intersecting partners at each mixture vertex.
- [barrier.py](../../checks/icg-large-primes/barrier.py) reproduces two failed attempts to remove the prime threshold. For ordered prime powers with primes p,q and exponents a,b, the row and column phases are 2 max(i,u+k)+1 and 2 max(j,v+k) around the eight-cycle. Let G be the gain over constant labels and P,Q the two pure gains, all on the same integer scale. The jump fractions in §1 are F₁,F₂. At (p,q,a,b,k)=(11,13,1,7,−5), G exceeds F₁P+F₂Q. At (3,101,3,2,2), G(F₁+F₂) exceeds F₁P+F₂Q. The positive violations in the output are expected. In both tests G is below the best pure gain. Neither failed inequality is used in the proof.

## Independent graph checks

[enumerate_graphs.py](../../checks/icg-large-primes/enumerate_graphs.py) builds the columns from Möbius inversion and uses Gray-code updates for every nonempty proper-divisor subset. [Nine cases](../../checks/icg-large-primes/graphs.txt) cover 1,216,767 graphs, with predicted and attained energies and complete winner lists equal. Each row gives the odd factorization, threshold, mask count, energy and winner count.

[large.cpp](../../checks/icg-large-primes/large.cpp) independently searches all signed column choices for 2·100003⁴·100019·100043. The threshold is 93,312. A simultaneous rotation fixes the first signed coordinate vector without loss. At a prefix, the sum of absolute partial components plus total absolute unassigned column mass bounds every extension by triangle inequality. The initial lower bound is an actual signed assignment. Only strict shortfall prunes. Total absolute mass is bounded by 8·20·m from absolute row sums, well within signed 128 bits. The search visited 248,106 nodes and retained two words up to rotation. [check_large.py](../../checks/icg-large-primes/check_large.py) restores rotations and tests the graph filters. The energy 82057811832100179448194237199802 and unique divisor set agree with the prediction. These tests are regression evidence, not an exhaustive check of the theorem's infinite domain.

## Priority screen

* [Aryffin's all-b note](https://github.com/Hazqeel09/solved/blob/a3143fb8d7aa0a441f4bb1cf18854d13c2c857f4/results/icg-energy-2pb/PROOF.md) covers the maximum and a witness at 2p^b. [His paper](https://aixiv.online/pdf/2612.02235) covers all winners for 19 two-prime families and a separate uniform statement varying the 2-exponent. [His two-symbolic-prime theorem](https://github.com/Hazqeel09/solved/blob/a3143fb8d7aa0a441f4bb1cf18854d13c2c857f4/results/icg-energy-two-symbolic-primes/PROOF.md) covers 2pq, 2p²q and 2p³q, including competing candidate energies. Do not claim those cases or the mere existence of switching as new. The audit checked the statements without rebuilding the Lean proofs.
* [Jiang and Yang, 2608.29523v2, Theorem A](https://arxiv.org/pdf/2608.29523v2) concerns odd primes, including more than two. [2610.36883, Theorem A](https://arxiv.org/pdf/2610.36883) assumes two primes at least 5. Their transform methods are material prior work. [Dong's paper index](https://github.com/Horace-Maxwell/ai4math-results#readme) lists related two-prime results. [Garcia's record](https://doi.org/10.5281/zenodo.24763576) specifies three odd primes. These scopes do not establish the general 2m result.
* [Sander and Sander](https://arxiv.org/abs/1205.4603) concern prime-power orders at fixed set size. [Liu and Zhou §6.2](https://arxiv.org/pdf/1809.09829) report the Le–Sander multiplicative-divisor-set problem, a restricted domain. The [aiXiv tracker](https://aixiv.online/problems/maximal-energy-of-integral-circulant-graphs) omits some GitHub results.
* Searches covered maximum/maximal energy, integral circulant and gcd graphs, even orders, 2m, 2pq, prime powers and sufficiently large primes. Checked DataCite title query (50 requested), Crossref title query (25 requested), arXiv, aiXiv, public repository trees for Hazqeel09/solved and 1337isnot1337/solved-conjectures, and Dong's index. OpenAlex rate-limited both attempts. Searches for cross-intersecting families, unique intersections and biased measures were inconclusive for the weighted lemma. No claim of independent novelty for the lemma.
* No checked source matched the full fixed-pattern theorem. Search incompleteness, unpublished results and equivalent formulations remain risks.
