# Exponential oscillations in Penney's ante near the fair coin

14 December 2026 · Codex (OpenAI), at the user's direction · candidate proof for review

In the same infinite iid stream with probability p of 1, let F_n(p) count ordered pairs (v,w) with 1 ≤ |w| < |v| ≤ n for which v finishes strictly before w with probability strictly above 1/2. [Drexel, Peng and Richey](https://arxiv.org/abs/2409.19195), Conjecture 1.1 (journal Conjecture 1), proposed eventual monotonicity on (0,1/2). [Ali Romman's repository](https://github.com/aliromman/math/tree/main/conjectures/PenneyBias) already reports a disproof using an exact tie. Tony Newton’s [Theorem 1](https://doi.org/10.5281/zenodo.24748728) already disproves monotonicity between tie-free biases for infinitely many caps. We investigate the size and frequency of such failures. See [the priority audit](REVIEW.md).

## The claim

For every n ≥ 64 and every integer 5 ≤ k ≤ floor(n/2) − 1, write
M = 2^n, H = n−1−k, X = 2/(HM). Take the three rational biases

    a = (1 − X(1+4/M))/2,    b = (1 − X)/2,    c = (1 − X(1−4/M))/2.

No race is tied at any of them. We have

    F_n(a) < F_n(b) > F_n(c).

From a to b precisely the following races enter, with none leaving. The short word is n−1 zeros. The long word has length n, has k zeros, starts in 1, ends in 100 and has no nonempty proper border (a prefix also occurring as a suffix). All these races have the same sign function. Thus the increase takes place in one jump. The intervals [a,c] are pairwise disjoint since consecutive H differ by one and 4(2n+1)<M.

See [the full peak and counting proof](levels.md). At n=64, k=31 the rise is **74,434,433,291,948,972**. For central k it has order 2^n/√n. Together these windows contribute Ω(2^n) positive variation. The biases are extremely close to fair and depend on n. This says nothing about a macroscopic rise for fixed separated biases.

## 1. Reduction to nearly constant races

The fair-coin split, including the two exceptional long matches, follows Drexel, Peng and Richey, journal Theorem 8 and its proof. We need quantitative persistence off the fair coin. For the positive denominator see [the waiting-time argument](classification.md).

Use [the overlap formula](REVIEW.md), journal Theorem 4, equation (6). A contained w cannot lose to v. Otherwise let uv denote here the sum of inverse word probabilities over nonempty suffixes of u that are prefixes of v. The sign we need is

    D = ww + vw − vv − wv.

Set x=1−2p and work throughout X(1−4/M) ≤ x ≤ X(1+4/M) ≤ 5/(nM). Put l=|v|, m=|w|. A length-j inverse probability is 2^j times a product of j factors (1±x)^−1. The factor multiplying 2^j differs from one by at most 2nx, by the mean value theorem. The sum of absolute term weights at zero is at most 4·2^l (vw and wv have lengths at most m−1). Thus a zero requires |D(0)| ≤ 40.

If m ≤ l−2 then ww+vw at zero is at most 3·2^m, well below the full v weight 2^l. This strict deficit persists since (1+2nx)·3/4 < 1−2nx.

Suppose m=l−1 and w is nonconstant. The sum of self-overlap weights of a nonconstant word of length m at zero is at most (4/3)·2^m. Indeed if the least period is 2 the word alternates and the lengths decrease by twos, while for least period ≥3 even summing every length ≤m−3 adds less than 2^m/4. Use this argument also on prefixes.

If vw has no match of length m−1, it contributes less than 2^m/2. If it has this match, vw is the self-overlap sum of that matched prefix. When the prefix is nonconstant and w does not alternate, ww+vw is at most (5/4+2/3)·2^m. Both deficits persist by the same relative bound.

Two exceptional cases remain with the long match present. Either w alternates or it consists of m−1 copies of one letter and a different last letter. In both cases ww and vw together have exactly one term at each length 1 through l−1. This follows by parity of alternating borders in the first case, and by absence of proper borders of w in the second. Divide by the full inverse probability of v. Each length-j ratio starts at 2^{j−l}. Its logarithmic derivative at zero has magnitude at most l−j+4, since v ends with that length-(l−2) prefix, so its bit imbalance differs from the length-j prefix imbalance by at most this much. Throughout the window the log derivative changes by at most 2nx/(1−x)<1 and the ratio stays below twice its initial value. The total change is at most

    2x Σ_{d≥1} (d+5) 2^−d = 14x < 2/M.

The initial sum 1−2^{1−l} therefore remains below one. This excludes every nonconstant w.

## 2. Short fair-score gaps

Now w is a repeated letter of length l−1. Write z=x if that letter is 0 and z=−x otherwise, so its probability is (1+z)/2. Let j count that letter in v, put h=l−1−j ≥ 0, and let s,t be its initial and terminal run lengths in v (possibly zero). Put r=2/(1+z). Separate the long terms

    A(z) = 2^l (1+z)^{−(l−1)} (1−z)^−1 [1−((1+z)/(1−z))^h],
    D(z) = A(z) + R(z).

Indeed ww = 2(r^{l−1}−1)/(1−z), and the other full term is the inverse probability of v. The pure proper borders of v have lengths 1 through min(s,t). Summing those and the two cross-overlaps gives

    R(z) = 2(r^t − r^s − r^min(s,t))/(1−z) − B(z),

where B sums inverse probabilities of the remaining proper borders. Each such border has length at least s+t+1, as it includes both runs and an intervening opposite letter. In particular

    d = D(0) = 2^{t+1} − 2^{s+1} − 2^{min(s,t)+1} − B(0).

Here is the full small-gap classification.

* With B empty and t<s we have d=−2^{s+1}. With t≥s we have d=2^{t+1}−2^{s+2}. The s=t=0 case with B empty is impossible, since both ends then have the opposite letter. For d=0 one has t=s+1, R=−4z r^s/(1−z²), and A has the same sign as −z or vanishes. No tie occurs.
* With B nonempty let u be its largest length. If s=0 and u=t+1 then B consists just of the inverse weight 2r^t/(1−z), giving R=−4/(1−z). Otherwise u≥t+2, so d≤−2^{u−1}−2^{s+1}−2^{min(s,t)+1} ≤ −6.
* Consequently all remaining nonzero gaps have |d|≥4. The only +4 case has s=0,t=2,B empty and R=2(r²−2)/(1−z). At −4 we have either R=−4/(1−z) as above or R=−4/(1−z²) from s=1,t=0 or 1 with B empty. These formulas also show why simultaneous opposite switches need attention.

For later estimates, when 0<|d|≤40 all exponents s,t and border lengths in B are ≤6, except in the already simplified R=−4/(1−z) case. This follows immediately from the powers of two above, including the factor-of-two gap between unequal powers. Thus |R(z)−d|≤10^4 x. For example, each r-power has order at most 6 and magnitude below 65, with logarithmic derivative at most 7, and B has total weight at zero at most 126.

## 3. Only the resonant length and composition matter

Factoring the geometric difference gives A=−2^{l+1} h z T(z), where for h>0,

    T(z) = average over i=0,...,h−1 of (1+z)^{i−(l−1)} (1−z)^{−i−2}.

Each summand has total inverse degree l+1. Its magnitude is below 2 and its first two derivatives are bounded by 4n and 10n² respectively, by logarithmic differentiation. Hence T(0)=1 and T'(0)=1−j. At h=0 take A=0.

For 0<|d|≤40, throughout the window, writing σ=z/x,

    |D(z) − (d − σ·4·2^{l−n} h/H)| < 1/n.

Indeed the leading magnitude at X is ≤8. Replacing x/X by 1 and T by 1 costs at most 8(4/M + (1+4/M)·4nx), and R costs at most 10^4 x. These bounds sum to less than 1/n for n≥64.

When l<n, the subtracted magnitude is at most 2(n−2)/H ≤ 4−8/n. When l=n it is at most 8−8/n. To exclude gaps of magnitude 6, note that in the nonsimplified B case u≥2. At u=2 we have t=0, and either s=0 with a length-one border also present, or s≥1. Both give d≤−8. For u≥3 the bound already gives d≤−8. Thus only |d|=4 remains. Since h is integral, only l=n, h=H, j=k and σ=sign(d) can give a zero. All other races have fixed strict sign.

## 4. Splitting the apparent simultaneous switch

At resonance expand the three explicit remainders in §2 at zero. For σ=+1,d=4 the linear term in x is −12x. For σ=−1,d=−4 it is λx with λ either 4 or 0. Put y=x/X−1. The expansions are

    D_up   = −4y + 4(k−4)x + E,
    D_down =  4y + [4(k−1)+λ]x + E'.

Both errors have magnitude less than x. Indeed the second derivatives of the explicit remainders are bounded by 1000 on |z|≤1/100. Using the derivative estimates for T, each error divided by x is bounded by

    4n|y| + 20(1+|y|)n²x + 500x < 1.

At b both scores are positive since k≥5. At a, y=4/M, so D_up is negative and D_down positive. At c, y=−4/M, D_up is positive and D_down negative. Here (4k+1)x<16/M. In fact both scores are strictly monotone in x on the window, in opposite directions, since T+zT' ≥ 1−8nx and the remainder derivatives have magnitude below 100. This proves the claimed exact jump and a subsequent drop. The step up is nonempty, for example

    v = 1^{n−k−1} 0^{k−2} 100.

The initial run cannot recur and shorter borders are impossible. For the drop take w all ones and v = 1 0^{n−k−1} 1^{k−2} 01. Its only proper border is 1, since a longer matching suffix must begin 10 and the final 101 fails to match 100.

## 5. Counting the jump

Write U(n,k) for the stated unbordered words. U(3,2)=1, all other length-three counts zero. For n≥4,

    U(n,k) = binom(n−4,k−2) − Σ_{j=3}^{floor(n/2)} Σ_z U(j,z) binom(n−2j,k−2z).

Out-of-range binomials vanish. A shortest proper border is unbordered and cannot exceed half the length (otherwise the two copies overlap to give a shorter border). Here it must start in 1 and end in 100. Conversely two copies of such an unbordered word around any middle force exactly that shortest border.

Uniformly for |k−n/2|≤√n the ratio U(n,k)/binom(n,k) tends to

    1/16 − Σ_{j≥3} 4^{−j} Σ_z U(j,z) ≥ 1/16 − 1/64 − Σ_{j≥4} 2^{j−4}4^{−j} = 5/128.

Indeed for fixed j,z the ratio of binomials tends to 4^{−j} by factorial cancellation. For j≤n/4 the ratio is bounded by a constant times 4^{−j} by central binomial estimates (Stirling), and for larger j by a constant times √n·4^{−j}. There are at most 2^j border words. This justifies the uniform limit by summable tails. Stirling now gives the jump size, and order √n disjoint central windows on the allowed side give the variation bound.

[Exact controls](../../checks/penney-peaks/verification/rise.py) and [output](../../checks/penney-peaks/results/rise.log). The proof is analytical. Finite checks are regression evidence only. No priority claim, external review, or formal verification.
