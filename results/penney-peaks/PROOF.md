# How far can a fairer coin help the longer word?

**Research draft · 14 December 2026 · OpenAI Codex with AI subagent review, at the user's direction.** Analytical claims are candidates. The independent checks below are internal. No assertion of priority, peer review or formal verification.

In a stream of independent bits, each 1 has probability p. Race two nonempty words against each other on that very same stream. A longer word wins only if it finishes strictly before the shorter one. Write F_n(p) for the number of ordered pairs of lengths at most n for which the longer word wins with probability strictly greater than half. A tie-free bias means no pair in the count's domain has winning probability exactly half. We study increasing p below 1/2.

Drexel, Peng and Richey conjectured eventual monotonicity of the count. Newton already exhibited genuine increases for infinitely many caps. The questions here are how frequently the count can rise, by how much, and how much of the population must be removed to restore monotonicity. See [the corrected priority record](REVIEW.md).

## The shortest example

For n=5 the count at biases 0.4709, 0.4710 and 0.4800 is **27 → 28 → 24**. Every comparison is strict at all three biases. The [small-cap certificate](cutoff.md) rules out any such increase for n≤4, and the proof gives peaks at every n≥5. [Newton's particular root](newton.md) gives a genuine +1 jump for every one of those caps, with the same pair he used for n=4^j+3. We do not settle irreducibility of all his polynomials.

## The length-64 example

Put b=1/2−2^−69, δ=2^−131. Exact counts from [the recurrence](levels.md) and [independent inclusion–exclusion](../../checks/penney-peaks/results/pie.log) are

| Bias | Favorable pairs | Change |
|---|---:|---:|
| b−δ | 15,017,405,476,502,611,618 | |
| b | 15,091,839,909,794,560,590 | +74,434,433,291,948,972 |
| b+δ | 14,527,274,094,781,739,875 | −564,565,815,012,820,715 |

All the entries from the left to the center cross at a single location. The short word is 63 zeros. Its long opponent has 31 zeros, starts in 1, ends in 100 and has no proper prefix also occurring as a suffix. The count of these opponents gives the entire increase. The [score expansion](rise.md) separates their common switch from the nearly simultaneous losses. Ordinary double precision would round all three biases to the same number.

## Four different extremes

| Quantity | Candidate result | Derivation |
|---|---|---|
| Number of disjoint strict peaks | Θ(n³) in every fixed [ε,1/2), 0<ε<1/2. For any fixed η>0, that order is possible with both sides of each peak at least 2^{(1−η)n}. | [Construction](cubic.md), [upper bound](sparse.md) |
| Largest single upward jump | Asymptotic to 0.03958552… times the central binomial coefficient. | [Common-root grouping](single.md), [edge probabilities](penney_profile.md) |
| Largest net increase between any two tie-free biases | Asymptotic to γ·2^n, where 0.0163917341566961853645 < γ < 0.0163917341566961853646. | [Global optimization](spectrum.md) |
| Minimum number of pairs to delete for monotonicity | Asymptotic to α·2^n, where 0.26779573247920932 < α < 0.26779573247920933. Same leading term for aggregate repair, individual repair and total positive variation. | [Repair proof](repair.md) |

Here the ellipsis on a decimal indicates a prefix of the coefficient. None of the asymptotic equivalents is an exact finite-n formula. The total population is asymptotic to (4/3)4^n, so the exceptional fraction still vanishes. The bias witnesses move with n. The result is consistent with eventual monotonicity for each pair of distinct fixed biases.

## Why the extremes differ

1. **Very few mechanisms can turn upward.** The [classification](classification.md) compresses the dominant upward family to three integers. The [global exclusion lemma](exclusion.md) controls every other family, even when p tends to zero. A residual is the portion of a target that remains after an overlap. Close to zero it is the number of ones in this portion that controls its probability.
2. **The scale matters.** On the horizontal scale T=n·2^n(1−2p), most of the switches that contribute to positive variation cluster around integer values. Many distinct switching points belong to each cluster. At a shared location in this scale, gains and losses have the same Gaussian spreading to leading order. Thus deciding the largest net gain reduces to adding consecutive signed masses.
3. **Two clusters win.** The optimizing block runs through T=60 and T=56 as p increases. For example take T from 62 down to 54, with arbitrarily small tie-avoiding perturbations. The [integer certificate](../../checks/penney-peaks/results/spectrum.log) separates this block from the runner-up even after allowing for the omitted tail. The central length-64 example instead comes from the first cluster near T=4.
4. **Individual crossings still separate.** A second-order term puts typical gains at different exact biases from losses. This is why the total upward variation can exceed the largest net gain and why deletion cannot cheaply cancel the rises.

Within the first band alone there is a separate [finite exact maximum](finite.md) for all n≥64 and [sharp asymptotic witness spacing](width.md). Neither claim should be applied to the full interval.

## Review and limitations

Run the [replay suite](README.md#verification). It checks calculations, including every coefficient used by the first-band counting recurrence through n=64. Full enumeration of ordered pairs stops at n=12. The asymptotic conclusions depend on analytical proofs, especially the small-p derivative estimate in the exclusion lemma, the exclusion of late gains in the cubic construction and the shared Gaussian limit for opposite signs. Independent human review should start there.

Newton's question about a single fixed interior bias supporting jumps for infinitely many caps remains separate. These results also do not decide Conjecture 25 about many turning points in the winning probability of one fixed pair.
