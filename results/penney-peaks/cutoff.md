# The first length cap with a tie-free peak is five

Supplement to [the rise proof](rise.md). Built together with Astra 6.3, 14 December 2026. Candidate result.

Call a triple of biases a peak if 0<a<b<c<1/2, no race has win probability exactly 1/2 at any of the three biases, and F_n(a)<F_n(b)>F_n(c). The term refers to these strict comparisons and permits a constant plateau around b.

**Claim.** A peak exists exactly for n≥5. For every n≥8 there are at least floor(n/2)−3 disjoint peak intervals. The added intervals use k=3 and 4 when in range. The central exponential jumps of the original proof remain unchanged.

## Small caps

For n=1 there are no races. The accompanying [exact checker](../../checks/penney-peaks/verification/pen_small.py) yields the following counts at the three common rational biases 4709/10000, 471/1000, 48/100. It checks all noncontained pairs and rejects every equality. Contained pairs have zero chance to win.

| n | left | center | right |
|---|---:|---:|---:|
| 5 | 27 | 28 | 24 |
| 6 | 84 | 86 | 77 |
| 7 | 208 | 210 | 196 |

At n=2,3,4 the checker clears positive factors by multiplying D by (p(1−p))^n, factors all nonzero score polynomials over the rationals, deduplicates irreducible factors and isolates every real root in (0,1/2). It checks disjointness and evaluates one rational point per complementary interval. The results in increasing p are

    n=2    1, 0
    n=3    9, 7, 4, 3, 2, 1
    n=4    53, 50, 44, 43, 38, 36, 34, 29, 28, 27, 26, 20, 17, 14, 13, 11, 9, 8, 7, 5.

Thus there is no tie-free rise for these caps. The denominator in the noncontained overlap formula is positive. One direct justification is the two-pattern waiting-time identity: starting from completion of w, the added expected time to v equals vv−wv. To see this, stop at first w and then first v afterwards, or start a fresh overlap martingale for v from the known suffix state w. Explicitly, the function summing inverse prefix probabilities over live matches for v increases by one in conditional expectation per toss before hitting v, and takes the value vv at that hit. It is bounded for fixed words and bias, and a disjoint-block geometric bound gives finite mean. Since w does not contain v, the expected added time is strictly positive. Likewise ww−vw>0. Applying this same argument to the **difference** of live-match sums for v and w at their first race completion gives the formula directly. No earlier unseen letters alter these scores at completion: a longer live match containing the completed word would contradict noncontainment.

## Explicit windows from n=8 onward

Use notation from the rise proof. Allow 3 ≤ k ≤ floor(n/2)−1 and n≥8, so n/2≤H≤n−4. Keep a,c as stated there. For k=3,4 only, replace b by the rational bias with

    x_b = X/(1+3X/2),     b=(1−x_b)/2.

This gives y_b=x_b/X−1=−3x_b/2, within the window since H≥4. The intervals are disjoint because 4(2n+1)<M. Both explicit witnesses in §4 still work since the initial long run has length H≥4, and k−2≥1. Here are all necessary changes to the estimates.

**Reduction (§1).** Put L=65/64. We have

    x≤2L/(HM)≤1/500,    nx≤4L/M≤1/63,    (1−x)^(−n−3)<1.03.

For the last inequality use −log(1−x)≤x/(1−x). Relative changes in inverse probabilities are ≤1.03nx by differentiation, hence <1/60. The largest nonexceptional starting ratio is 23/24, and (23/24)(1+1/60)<1−1/60. Also |D(0)|≤4M·1.03nx≤16·1.03L<17 if D vanishes. Thus only integer gaps of size ≤16 need analysis.

In the two exceptional long matches, the suffix of v of length l−2 equals the prefix of w of length l−2. For d=l−j≥2, the imbalance difference between v and the length-j prefix of w has magnitude ≤d by deleting the identical j bits. For d=1 the bound is 3. Thus the sum of absolute log derivatives at zero weighted by the initial ratios is bounded by

    Σ_{d≥1} d 2^−d + 2·2^−1 = 3.

Each log derivative changes by at most 2nx/(1−x)<0.033, and each ratio grows by a factor at most exp(2nx/(1−x))<1.07. Hence the total shift is below 3.5x≤7L/(HM)<2/M, as required.

**Small gaps (§2).** The classification there is exact. For 0<|d|≤16 the bound |R'|≤220 now suffices. With B empty either s,t≤3 or t=4,s=2. The absolute derivative of each term 2r^a/(1−z) is ≤2.06(a+1)2^a. This gives a total at most 2.06·max(3·32,80+2·12)<220. In the nonsimplified B case u≤4, since u≥5 implies |d|≥2^{u−1}+4. Hence t≤2, s+t≤3 and min(s,t)≤1. An upper bound is

    2.06(32+12+4) + 1.03 Σ_{i=1}^4 i2^i < 201.

For the simplified B case use the exact R=−4/(1−z).

**Isolation (§3).** The bounds on |T'| and |T''| can be replaced by 2n and 1.5n². Indeed the derivative bounds for individual summands are 1.03(n+1) and 1.03(n+1)(n+2), valid by the reduction above. Multiply the linearization error by H. It is at most

    H·[8(4/M+L·2nx)+220x] ≤ (32H+32nL²+440L)/M < 4,

using H≤n−4 and checking the decreasing bound at n=8. This suffices since for l<n the subtracted magnitude is at most 2(n−2)/H≤4−4/H. For l=n it is at most 4(n−1)/H≤8−4/H, and its step size is 4/H. There is no gap of size 6 by §3 of the original proof.

**The split (§4).** The second derivatives of the explicit R's have magnitude ≤100 here. For the upward case expand R as −2/(1−z)+2/(1+z)+4/(1+z)^2. Each error divided by x is bounded by

    4n|y|+3L n²x+50x ≤ 16n/M + 12L² n/M + 50/500 < 1

already at n=8. At the modified b, the linear coefficients of x in the two scores are 6+4(k−4) and −6+4(k−1)+λ, each at least 2. At the original b both coefficients are at least 4 for k≥5. At a and c the same opposite signs as before hold since (4k+1)x≤(2n−3)·4L/(nM)<16/M. The monotonicity check remains valid since T+zT'≥1−4nx and 2MH(1−4nx)>100.

This establishes the extension without any exhaustive search beyond n=7.
