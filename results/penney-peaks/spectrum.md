# The largest net increase over the entire bias interval

Candidate asymptotic theorem · 14 December 2026. Let E_n be the maximum of F_n(b)−F_n(a) over tie-free 0<a<b<1/2. The cap applies to both words. Then

    E_n = (γ+o(1)) 2^n,       0.0163726 < γ < 0.0164109.

The same leading constant holds if ties are allowed in choosing a,b with the original strict winning convention. One asymptotically optimal pair of biases is

    a_n = 1/2 − 31/(n·2^n),       b_n = 1/2 − 27/(n·2^n).

For the tie-free version, take arbitrarily small perturbations avoiding ties, e.g. of magnitude below 1/(n²2^n). This result concerns a **net** change across many crossings. A single jump is smaller. On the scale of the entire eligible population the net change vanishes. It is consistent with the fixed-bias monotonicity result of [Gao](https://github.com/Leo66Gao/solved-conjectures/tree/main/35-biased-penney-races).

## 1. Limiting jump sizes

Use independent infinite fair bits read inward from the two ends of a word. A border of length i means that the first i bits on the left agree with the first i bits on the right in reverse reading order. Its probability is 2^−i, so there are almost surely finitely many borders. Let s,t be the zero runs at left and right. Set

    d = 2^{t+1} − 2^{s+1} − 2^{min(s,t)+1}
        − Σ_{nonpure borders i} 2^i,        μ(d₀) = Pr(d=d₀).

This is the limiting fair gap of [rise §2](rise.md), in coordinates where the short repeated letter is called zero. Every d is divisible by four: if s=t=0 the length-one nonpure border cancels the −2 modulo four, and in every other case the pure-run expression is a multiple of four. For positive multiples r of four put

    J_r = Σ_{a≥0, 2^a divides r} 2^−a [ μ(r/2^a) − μ(−r/2^a) ].

The sum of absolute masses is at most 2. The constant in the theorem is

    γ = max over consecutive blocks of multiples of four of Σ J_r = J_56 + J_60.

## 2. Why a signed block determines the optimum

Let T=n2^n(1−2p), decreasing as p increases. For l=n−a with fixed a consider v drawn uniformly from its 2^l words. The all-zeros w orientation has one increasing crossing when d>0, the all-ones orientation one decreasing crossing when d<0, up to negligible degeneracies. Here and below a gap for the all-ones orientation uses the complemented word. For fixed end data of bounded runs and borders the score expansion in [rise §§2–3](rise.md) gives, uniformly on bounded T,

    D = d − σ 2^{1−a} (h/n) T + O(2^−n),

where σ is +1 for all zeros and −1 for all ones. Constants may depend on the end data and T bound. With probability tending to one h/n→1/2 in the sense of concentration. Thus the relevant crossing is near r=2^a |d|. The opposite sign of d cannot give that orientation's switch, and d=0 has fixed sign by the exact formula. Monotonicity over all p follows from [classification](classification.md). The cases with h=0 and containment in this constant family have negligible mass.

More precisely, conditional on any fixed finite bit pattern at the ends, (2h−n)/√n converges to a standard normal, since the free middle is binomial. The same limit holds jointly with the gap event with its probability as multiplier. Truncate runs and border lengths at J first. The probability of any omitted feature is at most 3·2^−J, uniformly even for overlapping borders, since a length-i border of a length-l word has probability 2^−i by periodicity. The truncated gap is determined by the ends alone. Then let J increase. In particular for T_n→r>0, if √n(T_n/r−1)→z in the extended reals, the fraction of the r layer crossed **as p increases** tends to Φ(−z), where Φ is the standard normal cdf. Indeed the crossing threshold in T is r n/(2h)+O(2^−n) for typical h, so a switch has occurred when T_n is below that threshold. The Gaussian law is continuous, so equality conventions contribute o(1) even if an endpoint is a tie. Every positive and negative sublayer with this r has exactly the same limiting fraction.

Now take any sequence of ordered bias intervals. Pass to a subsequence on which both scaled endpoints have extended limits, and at any limiting layer pass again for the scaled offsets above. The normalized change from the constant family is the sum of the signed masses between the endpoints, with possible fractions of the two boundary masses. If both endpoints lie at the same layer, take the difference of the two crossed fractions. This remains valid at zero and infinity: truncate a and the end data, use monotonicity and the bounded locations for typical words of each retained type, then remove the truncations. The normalized truncation error is O(2^−J) when both limits are taken in that order. A block with endpoint fractions cannot exceed the supremum for whole blocks or the empty block, by linearity. Infinite blocks are limits of finite ones.

The [exclusion lemma](exclusion.md) bounds all **positive** contributions from other races by o(2^n). Their negative changes could only reduce this upper bound. Conversely any finite block can be isolated by fixed scaled endpoints halfway between consecutive layers. Over this bounded T interval no other race switches for sufficiently large n: the fixed deficits in rise §1 persist, and for its two exceptional families 14x<2/2^n. This proves matching bounds. In particular T=62 down to 54 captures just 60 and 56. This proof optimizes over arbitrary moving biases, including ones far from fair.

## 3. Integer certificate for the maximizing block

[Code](../../checks/penney-peaks/verification/spectrum.py) · [receipt](../../checks/penney-peaks/results/spectrum.log). Truncate s,t to values <K and borders to length ≤K. Begin with mass 2^{−s−t−2} at each pure-run score. Process each length-j binary block containing a 1 for 1≤j≤K. When both ends equal this block the mass is 4^−j, its runs are fixed, and its shorter matching lengths are precisely the proper borders of the block. Move this mass from the score including all shorter nonpure matches to the same score minus 2^j. This telescopes even when one end has multiple matches. Such blocks never require a run ≥K.

In ℓ¹ the dropped run mass costs at most 2·2^−K and the omitted moves cost at most 2 Σ_{j>K} 2^j 4^−j = 2·2^−K. Map the truncated distribution to J with a<K. Multiplying the distribution error by the sum of length weights and adding the omitted length mass gives at most 10·2^−K in ℓ¹. For the event d>0 alone, the probability error is at most 3·2^−K by the same run and border union bounds.

At K=19 the integer denominator is 2^57. The sum for 56 and 60 is 2362302361763840 units. Every different block scores at most 2291967838912512 units. To check the latter, maximize a contiguous partial sum ending at or before 56, or starting at or after 60, by resetting negative running sums to zero. A competing block containing both must extend to 52 or 64. Maximize the extension on each side independently. Both best extensions are negative. Missing keys are zeros. The margin exceeds twice the error of 2748779069440 units, certifying the maximizing block for the infinite distribution.

## Consequence for approximation

The uniform distance to a nonincreasing real function on the same bias domain is E_n/2. Any ordered rise forces half that error. Writing the bias variable as p, the nonincreasing function sup_{q≥p} F_n(q) − E_n/2 attains the bound. This is separate from the cost of deleting races in [repair.md](repair.md).

## 4. Finer enclosure and separate checks

The [independent partition into longest retained matches](../../checks/penney-peaks/verification/pen_secondary.py) subtracts the weights of longer maximal blocks in descending length order. It finds the two best intervals by retaining the two smallest earlier cumulative sums at each endpoint. [Its output](../../checks/penney-peaks/results/secondary.log) agrees at K=19. At K=15 [a direct C++ loop](../../checks/penney-peaks/verification/penney_spectrum_check.cpp) sums the scores for all (2^15−1)² ordered end pairs with the runs visible, subtracting every border explicitly, including pure ones. It [selects the same block](../../checks/penney-peaks/results/spectrum_independent.log).

The optimum actually satisfies

    0.0163917341566961853645 < γ < 0.0163917341566961853646.

Only d=±28,±56,±60 contribute, with absolute coefficients 1/2,1,1 respectively. The other dyadic divisors are impossible modulo four. By rise §2, these scores require s,t<7 and no border of length ≥8. Indeed an unsimplified nonpure border of that length forces |d|≥128, and the simplified case gives −4. In the absence of nonpure borders the nonzero power differences at these magnitudes likewise have s,t<7.

[The refinement](../../checks/penney-peaks/verification/penney_gamma.py) first considers all pairs of seven-bit ends with visible runs, recording the score from these bits and the mask of matching lengths 1 through 7. To retain this score require no longer border. Remove by the first longer border of length l≥8. Each length-l word of that end type with no proper border of length ≥8 contributes 4^−l. Count these words directly for l≤13. For l≥14 start with the number of end pairs of that type times 2^{l−14}. Subtract by each shortest long proper border j≥8. Each eligible length-j block gives 2^{l−2j} words for disjoint copies, or one if the overlap 2j−l is in its mask. An overlap ≥8 is impossible by minimality. The copies preserve the type since j≥8. The sum through 80 leaves absolute error at most Σ_{l>80} 2^−l=2^−80. The [exact result](../../checks/penney-peaks/results/gamma.log) also reproduces both earlier truncations.
