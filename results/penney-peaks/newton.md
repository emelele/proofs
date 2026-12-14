# Newton's specific jump occurs at every cap from five onward

Candidate proof · 14 December 2026. [Tony Newton](https://doi.org/10.5281/zenodo.24748728), Theorem 1, proves a unique +1 jump for n=4^j+3 (j≥1) at his root, and §7 reports a computer-assisted extension through 35. Here we retain **the same root and the same race** for every n≥5. No general irreducibility claim is needed or made.

Write m=n−3, q=1−p, and consider

    H_m(p)=p^m−q^m+(pq)^m(1−2q²).

At its unique root in (0,1/2), the only unequal-length pair up through n with win probability 1/2 is

    v=1^{n−2}00,     w=0^{n−1}.

The aggregate count rises by exactly one between the adjacent open cells.

**Existence and uniqueness for the target pair.** In [the constant-case normalization](classification.md) the score is H_m(p)/p^m. This follows by taking L=h=m and D=1. It is strictly increasing in p and changes sign from negative to positive. Its unique zero therefore gives an upward crossing.

**Isolation.** For n≥8 use the [cutoff supplement](cutoff.md) with k=2, H=n−3 and its same a,c (no middle bias needed). The only change to its bounds is H≤n−3 instead of n−4. The isolation error times H is still at most

    (32(n−3)+32n(65/64)²+440·65/64)/2^n < 4,

from n=8 onward. In the expansion at either endpoint the coefficient after the leading ±4y has magnitude at most 4k+1=9 including error, and 9x<16/2^n. Hence the target crosses inside this window. By isolation every tie there must have l=n and two copies of the repeated letter in the long word. The only possible positive fair gap is +4 with s=0,t=2, which forces the given pair. We need to exclude both types of −4.

**The near cancellation.** In [rise §§2–4](rise.md), the common long part satisfies

    A(−x)=−((1+x)/(1−x))^{k−1} A(x)

by factoring the geometric difference. At the target zero A(x)=−R(x) with

    R(x)=−2/(1−x)+2/(1+x)+4/(1+x)².

As k=2, the entire score for a simultaneous loss candidate is exactly one of

    ((1+x)/(1−x)) R(x) − 4/(1+x)   = −8x²/((1+x)(1−x)²),
    ((1+x)/(1−x)) R(x) − 4/(1−x²)  = −4x/(1−x)².

Both are strictly negative. The first is only quadratic in x, which is why the linear test alone is inconclusive.

For n=5,6,7 the [rational isolation checker](../../checks/penney-peaks/verification/newton.py) bisects the known target root. It bounds every inverse probability in each other race between the two extreme products of inverse letter probabilities. Every other score has a strict sign throughout the resulting interval. The extra n=8 run is an overlap control. [Counts and brackets](../../checks/penney-peaks/results/newton.log) agree with Newton's Table 1 at 5 through 8. At n≤4 [the exact cell test](cutoff.md) rules out any tie-free increase.
