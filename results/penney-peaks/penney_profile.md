# The central profile of the Penney peaks

This supplement assumes the [exact levels](levels.md) and the [fair-score classification](rise.md). Each window has an up-step and then a fall. The magnitude ratio tends to a universal constant, and the many windows together have a Gaussian profile.

Use G, J, U and V from the counting argument. Let U_l and V_l be the sums of all the U and V composition counts at length l (take U_2=0 and V_2=2). Let B_l count the G words with s<t with weight 1+[t>s+1], **including** the otherwise excluded word 10^(l−1) in run-letter zero coordinates. Thus the near-fair baseline at cutoff n is

    L_n = Σ_{l=2}^n (B_l − 1 − [l≥3]).

Define these absolutely convergent constants, with all sums starting at l=2,

    u = 1/16 − Σ U_l 4^−l,
    v = 25/48 − Σ V_l 4^−l,
    β = 1 − 2 Σ B_l 4^−l.

For fixed C, uniformly on |k−n/2|≤C√n, the two ratios U(n,k)/binom(n,k) and V(n,k)/binom(n,k) converge to u and v. Also L_n/2^n tends to β. For any admissible windows with (2k−n)/√n → z ≤ 0,

    F_n(a)/2^n, F_n(b)/2^n, F_n(c)/2^n → β + (v−u) Φ(z),

where Φ is the standard normal distribution function. The fall divided by the rise tends to v/u. Summing over the stated windows, the increases total (u/2+o(1))2^n and the decreases total (v/2+o(1))2^n.

## Edge laws

Use a uniformly random binary word of length n, either unconditioned or conditional on exactly k zeros in the above central band. Any fixed number of positions from the two ends tends jointly to independent fair bits, uniformly by factorial cancellation. It is legitimate to compute limiting probabilities involving all proper borders using independent infinite left and right ends. Indeed, without conditioning, the probability of a border of length d is 2^−d, since the word has period n−d. For d≤n/4 the same probability conditioned on k is at most C'2^−d. Sum over the 2^d possible border blocks, using the bound O(2^{n−2d}/√n) for each middle count and the uniform lower bound of order 2^n/√n for the denominator by Stirling. For d>n/4 a bound C'√n·2^−d follows simply by conditioning. Thus the probability of any border of length at least D has limsup O(2^−D). Initial and terminal run tails vanish similarly by first fixing D. Truncating both runs and border lengths to D now proves the asserted use of independent ends.

Fix runs s,t. Their joint probability in the limiting ends is 2^−(s+t+2). To count G, subtract all possible shortest nonpure borders. Each specified length-l block with those runs and no shorter nonpure border contributes 4^−l, since the two ends must be copies of the block. The copies force those exact runs. These events are disjoint, since a shorter border of both ends would also be a border of the block.

For G(0,2) this gives u. For the weighted sum with s<t, the run probabilities before subtraction sum to 1/2 by summing the geometric series. The resulting limit for B_n/2^n is β/2. Summing over lengths gives β for the normalized baseline by geometric weighting and boundedness.

For V, the terms G(1,0) and G(1,1) start with probabilities 1/8 and 1/16. In the remaining terms, s=0 and t=d−1, both ends have to match the specific block 10^{d−1}. This has probability 4^−d. Subtract the shortest longer matching block of length l>d. It must itself have the required border d and no longer proper border, so the subtraction coefficient is exactly J(l,t)−G(l,0,t). Summing over d≥1 starts these terms at 1/3. Hence the overall starting probability for V is 1/8+1/16+1/3=25/48, proving its formula.

Finally, U and V are each counts of disjoint classes within one composition. Thus tails outside a central band divided by 2^n are bounded by binomial tails. The central limit theorem applied to the cumulative switches in the levels formula gives all three limits, since single central jumps divided by 2^n are O(1/√n). The same argument gives the totals by taking the upper cutoff floor(n/2)−1 and dropping the negligible k<5 terms.

## Exact bounds

The signed position-partition calculation in penney_pie.py uses inclusion-exclusion on entire border lengths. Start with singleton positions. To exclude a border of length j, retain each signed partition and add its negative with each of the first j positions identified with the corresponding last position. Merge equal partitions by summing their weights. After excluding all lengths above d, force the runs at the ends. For G use d=min(s,t). For J−G use d=t+1 and explicitly impose a border of length d. For unrestricted content each unforced class gives factor two. With content marked by y, each free class of size r gives factor 1+y^r and each forced-zero class contributes y^r. This is independent of the shortest-forbidden-border recurrence.

Since U_l,V_l≤2^l and B_l≤2·2^l, cutting after length 64 costs at most 2^−64 for u,v and 4·2^−64 for β. The rational enclosure script penney_limits.py yields

    0.0395855217065882 < u < 0.0395855217065883
    0.3057387517117599 < v < 0.3057387517117600
    0.6857948315253786 < β < 0.6857948315253787
    7.7234993636796196 < v/u < 7.7234993636796197

The limiting normalized count at z=0 is between 0.8188714465279645 and 0.8188714465279646.
