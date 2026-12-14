# The sharp size of a monotonicity repair

Candidate proof · 14 December 2026. [Leo Gao](https://github.com/Leo66Gao/solved-conjectures/blob/33812d582b7f4b2e8ccdf16a646c53e00a98f13d/35-biased-penney-races/uniform-repair.md) showed that removing an exponentially small fraction of races makes every surviving favorable indicator nonincreasing on 0<p≤1/2. His estimate motivates asking for the actual minimum. The proof here uses positive, target-normalized overlap sums and a short-residual analysis in the [global exclusion lemma](exclusion.md).

Define α as twice the limiting probability that a uniformly random binary word of length l has initial and terminal zero runs s,t satisfying t≥s+2 and has no nonpure proper border. A nonpure border here is one containing a 1. Then

    0.2677809 < α < 0.2678039.

The following quantities **all** equal (α+o(1))2^n.

1. The minimum number of ordered pairs to delete to make every surviving indicator nonincreasing.
2. The minimum number to delete to make their aggregate nonincreasing.
3. The total positive variation of the original count, i.e. the supremum of the sums of positive increments along increasing finite sequences of biases.

This holds on the tie-free domain or the entire interval (0,1/2). One can include 1/2 in the latter. For the deletion statement on a tie-free domain use the original set of allowed biases. If removing pairs adds back newly tie-free points, the same sandwich applies. The total eligible count is asymptotic to (4/3)4^n by summing 2^l(2^l−2) over lengths, so the optimal removed fraction is asymptotic to (3α/4)2^−n.

## Upper bounds

Outside w constant, m=l−1, the [exclusion lemma](exclusion.md) gives o(2^n) upward contacts, even counted with multiplicity. A positive change of a strict indicator requires an upward contact by continuity, including the case of an isolated equality at a local minimum. No new favorable pair can enter at the final endpoint 1/2 by strictness and continuity.

For the remaining family use the exact derivative argument of [classification](classification.md) on the whole half-interval. With h≥1, w all ones never contributes an increase. With w all zeros, an upward switch occurs exactly when the fair score is positive: H→−∞ as z→1, H is strictly decreasing in z, and H(0)>0 precisely in the stated run and border class. With h=0, the explicit formula there gives at most one upward switch and only polynomially many pairs. Contained pairs with a constant short word affect the run-class count by at most polynomially many.

Let A_l count all length-l words of the stated class, including the possible contained word. Then

    α = 2 lim A_l/2^l = 2(1/6 − Σ_{l≥2} A_l 4^−l).

Indeed the two independent fair infinite ends have t≥s+2 with probability 1/6. Subtract the shortest nonpure border events as in [the edge law](penney_profile.md). Equivalently α=2 Pr(d>0) in the [spectrum](spectrum.md), whose integer computation gives the displayed bounds. Summing over l≤n with geometric weights now proves the upper bounds by deleting every increasing pair, or summing their individual positive variations.

## Matching lower bounds

Fix a large constant J and keep l=n−a, 0≤a≤J, s,t≤J, t≥s+2 and |h/n−1/2|≤0.02 in the class counted by A_l. The omitted fraction on the 2^n scale is O(2^−J)+o(1), by geometric run tails, geometric length weights, and binomial concentration. Every retained upward switch has **no simultaneous downward switch** by the last paragraph of the [separation lemma](cubic.md). Thus even aggregate monotonicity forces every one of these pairs to be deleted. At each such location compare the adjacent tie-free cells: if even one of the entering pairs remains, the surviving total strictly increases. The same disjoint adjacent-cell increments count towards total positive variation. Let n tend to infinity and then J to infinity.

This gives sharp cost for deletion of whole races. The [largest ordered rise](spectrum.md) is a different optimization, governing approximation by arbitrary nonincreasing functions.

For a tighter numerical value, the [integer partition calculation](../../checks/penney-peaks/verification/repair.py) evaluates A_l directly for l≤64. For fixed s exclude all borders longer than s, force the leading 0^s1 and the final s+2 zeros and allow the remaining equivalence classes to vary independently. This is equivalent to the required run class. The omitted series costs ≤2·2^−64 because A_l≤2^l. [Result](../../checks/penney-peaks/results/repair.log):

    0.26779573247920932 < α < 0.26779573247920933.
