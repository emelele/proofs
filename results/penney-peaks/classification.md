# Which races can cause an upward jump?

Candidate theorem, 14 December 2026. Use the ordered races and first-completion rule of [the main proof](rise.md), with 0<p<1/2, q=1−p, x=1−2p, l=|v|>m=|w|, g=l−m. Here a jump compares adjacent open cells, omitting every tie bias. We also consider the individual strict indicator at a tie. A contained w is irrelevant throughout.

**Result.** In the fixed interval 0<x<1/1000, apart from O(n) explicitly described exceptional races, every individual increase as p increases comes from the same mechanism. The shorter word is all zeros, m=l−1, and the longer word has no nonpure border, terminal zero run t at least two longer than its initial zero run s, and at least two ones. Each such pair has at most one upward crossing. Its location depends on just three integers. Even after including the exceptions the number of distinct upward jump locations in this interval is O(n³).

## A positive normalization

Let P(y) be the product probability of y and write C(u,y) for the suffix-prefix sum of [Drexel, Peng and Richey, Theorem 2.3](https://arxiv.org/abs/2409.19195). Define

    G_y = P(y) [ C(y,y) + C(other,y) ].

Thus G_y starts with 1. Each other term is the probability of the remaining suffix of y after deleting a matched prefix, with at most two terms of each length d≥1. By the overlap formula a win is equivalent to

    S = log(P(v)/P(w)) + log G_w − log G_v > 0.

The denominator in the race formula is positive. See the following argument.

**Waiting-time justification.** For a fixed target y of length b, assign a state the sum of the inverse probabilities of all currently matched nonempty prefixes of y (suffixes of the stream). Until completion its conditional expected next value equals its present value plus one, by extending each prefix and adding a fresh length-one match. Stop at completion, which has finite expectation by independent b-blocks. The state value is bounded and the terminal value is C(y,y). From the state after the opposite word u (which has not contained y) the expected remaining time is therefore C(y,y)−C(u,y)>0. Starting empty and stopping both processes at the first race completion gives the same expected value for the two scores. No longer live prefix of the other target can extend past the completed word, by noncontainment. Equating the two linear combinations yields the overlap formula and the stated sign.

## Nonconstant and shorter opponents

Use the fair-coin split of [rise §1](rise.md), following the original paper's fair-coin proof. Except for m=l−1 with constant w or the two exceptional long matches, S(0)≤−g log(24/23), taking x as argument. Indeed the fair ratio is at most 23/24 for gap one, and at most 3·2^−g for g≥2.

Throughout the interval the derivative of each log G in x has magnitude at most

    2 Σ_{d≥1} d (0.5005)^d / 0.999 < 4.02.

The change of log(P(v)/P(w)) from zero is (g/2) log(1−x²)+A atanh(x) where A is the difference of the two zero-minus-one imbalances. At a root we need A atanh(x)≥g log(24/23)−8.04x. Therefore (A−gx)/(1−x²)>33 for x<0.001, and S is strictly increasing in x at the root. Such a race can only drop as p increases.

In the two exceptional cases w alternates or is constant except for the last bit, and v ends with the first m−1 letters of w. There are at most 16 choices per length. Each score is a Laurent sum in p,q. Clearing with (pq)^n gives a polynomial of degree at most 2n, nonzero by the strict fair-coin deficit. These cases therefore contribute O(n²) crossings at most. In the exponentially small ranges used below, the derivative bound on the positive part in rise §1 can be strengthened as explained in the separation proof.

## The constant case

Use z=x for repeated 0 and z=−x for repeated 1. Put Q=(1+z)/2, R=Q/(1−Q), h=m−j, where j counts the run letter in v. Thus h≥0. Multiply the original sign score by (1−Q)Q^m. Section 2 of the main proof gives

    H(z) = 1−R^h + Q^{m−t}−Q^{m−s}−Q^{m−min(s,t)}
           − Σ Q^{m−a}(1−Q)^{1−b}.

The sum runs over nonpure proper borders with a run letters and b≥1 other letters. Every summand is nondecreasing in Q. If h≥1 then H is strictly decreasing throughout −1<z<1. Indeed, after multiplying the derivative by 1+z the only possible positive term is d Q^d with d=m−t≥h. For Q≤1/2 this is at most h Q^h; for Q≥1/2 it is at most Σ_{i=1}^d Q^i ≤ R ≤ R^h. Both are strictly dominated by 2h R^h/(1−z). If h=0 there is one opposite letter, s+t=m, no nonpure border, and H equals −Q^t for s>t or Q^s(1−2Q^{t−s}) otherwise. Its nontrivial roots lie outside the fixed interval.

It follows that in this interval only w all zeros can give an increase from this class. For an interior crossing H(0)>0 is necessary. A nonpure border has length at least s+t+1, so its fair contribution precludes this by [rise §2](rise.md). The remaining condition is exactly t≥s+2. With

    L=m−t,   D=t−s−1,   h=m−j,

the equation is R^h−1 = Q^L(1−2Q^{D+1}). Thus at most n³ different locations arise. Every such race with L→∞ has its crossing in the fixed interval, by evaluation at x=0 and any fixed x in that interval.
