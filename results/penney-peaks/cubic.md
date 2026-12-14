# Cubically many peaks, each with exponentially large sides

Candidate proof. For each fixed ε>0 and all sufficiently large n there are Ω_ε(n³) disjoint intervals in 0.4995<p<0.5. In each interval one can find three tie-free biases a<b<c with

    F_n(b)−F_n(a) ≥ 2^{(1−ε)n},   F_n(b)−F_n(c) ≥ 2^{(1−ε)n}.

By [classification](classification.md) the number of disjoint strict peaks there is O(n³): each requires a distinct upward switch. Thus the power **three** is sharp. The construction is asymptotic. The much earlier [explicit windows](rise.md) are preferable at practical caps.

## A separation lemma

We use the original unnormalized score and notation in [rise §§1–3](rise.md), indexing the candidate race by l, h, j=l−1−h and signed fair score d. For a chosen target with positive gap d₀ and parameters l₀,h₀, define

    X = d₀/(2^{l₀+1}h₀),    x = X(1+α nX),    −2 ≤ α ≤ 2.

Assume l₀=n−O(1), h₀/n→1/2 or 0.48≤h₀/n≤0.52, and 4≤d₀≤2^{n/100000}. Among races with w constant and m=l−1:

1. Only those with d≠0 and
   |d|=2^{l+1} h X and σ=sign(d)
   can switch or tie here, where σ=+1 for zeros and −1 for ones.
2. Every such race has a unique crossing in this interval. At its root

       |α − σ(j−1)/n| < 0.02.

Consequently the chosen positive race crosses above α=0.4. Every loss as p increases occurs below α=0.1. Here p increases as α decreases.

**Proof.** Throughout, x=O(2^{−0.99999n}/n). The absolute fair-score weight bound in rise §1 forces |d|≤8n2^n x at a zero. The zero-gap case has strict sign by §2. For d≠0 the run part satisfies

    |R(σx)−d| ≤ 100 (log₂ |d|+5) |d| x.

To see this, treat the simplified −4/(1−z) separately. Without nonpure borders the terms at zero are three signed powers of two. When t<s cancellation leaves only one term, and otherwise unequal powers after combining have largest magnitude ≤2|d|. When nonpure borders occur outside the simplified case, the positive term 2^{t+1} is at most half the largest negative border weight. Thus after cancellation the total absolute weight at zero is at most 5|d| in every case. Each exponent or border length retained is ≤log₂ |d|+2. The corresponding terms have absolute derivative at most twice their initial magnitude times (log₂ |d|+5), by logarithmic differentiation and nx=o(1). This proves the bound, which is ≤0.005 n |d| x for sufficiently large n.

As in rise §3, A=−σ 2^{l+1} h x T(σx), with T=1+O(nx). A zero therefore implies

    |d − σ 2^{l+1} h X| = O(n² 2^n X²) = o(1/n).

For this estimate use the initial bound on |d|. If l<l₀ the expression is an integer multiple of 1/(h₀ 2^{l₀−l}), and if l≥l₀ of 1/h₀. Since |d|≥1, the estimate itself forces 2^{l₀−l}=O(d₀) when l<l₀. The error is exponentially smaller than 1/(n d₀), so exact equality is forced even in that case.

At equality use T(σx)=1−σ(j−1)x+O(n²x²). Dividing the score by |d| n X yields

    −σ α + (j−1)/n + error,     |error|<0.02,

uniformly, since the run error costs ≤0.005 x/X and the other errors tend to zero. This proves the endpoint signs and localization. Strict monotonicity at fixed h≥1 follows from the normalized formula in [classification](classification.md), so there is exactly one switch. This proves the lemma.

## Many separately visible switches

Choose a sufficiently small fixed δ>0 depending on ε, with δ<10^−6. Choose integers

    δn ≤ s ≤ 1.5δn,   4δn ≤ t ≤ 5δn,   (1/2−δ)n ≤ h ≤ (1/2+δ)n.

Use l=n, j=n−1−h and d₀=2^{t+1}−2^{s+2}. There are Θ_δ(n³) such triples. The centers are distinct: different t give disjoint scales by the narrow h range, for fixed t the relative effect of s is exponentially small compared with the spacing of distinct h, and for fixed h,t the dependence on s is strict. The intervals are disjoint as well, since different d₀/h differ by at least 1/n² and nX²=o(2^−n/n²).

The exceptional nonconstant races of [classification](classification.md) have only O(n²) roots in total. Discard any intervals they touch. All other nonconstant cases and length gaps ≥2 have no roots in these windows by the fixed relative deficits in rise §1. To obtain witnesses take α=2, any α in (0.1,0.15) avoiding the finitely many roots, and α=−2, respectively. All can be rational. The choice at the middle keeps the target gains and precedes every loss. Any additional gain as p moves from the middle to the right endpoint must have j≤0.18n by the separation lemma. There are at most n times the sum of binom(n,j) for j≤0.18n such races, by padding v to length n with the opposite bit at each fixed l. The binomial entropy bound makes this O(n·2^{0.69n}), since H₂(0.18)<0.69. These possible late gains are subtracted from the losses below.

## Exponential multiplicity on both sides

For the gain use w all zeros, and v of form 0^s C 0^t. Let C start and end in 1, have no run of s zeros and give v exactly j zeros. Any nonpure border would have to start with another occurrence of 0^s1. There is none. Thus every such word has the desired positive gap.

For the loss use w all ones. Put u=t+1 and build

    A = 1^s 0^{u−2s−2} 1^{s+2},     v = A C A.

Let C start with 01 and end with 0, have no run of s ones, and give v exactly j ones. The middle zero run of A has length at least two. The prefix 1^s00 occurs just twice: at each copy of A. In particular it cannot start in the final ones of the first A, since C starts with 01. Every nonpure border has length at least 2s+3 and hence begins with that prefix. Thus A is the unique nonpure border. The fair score is 2^{s+3}−2^{s+2}−2^u=−d₀, so this is a resonant loss by the separation lemma.

For either construction the freely chosen positions number N=n−O(δn)−O(1), and the required fraction of the marked letter is 1/2+O(δ)+O(1/n), with absolute constants. For sufficiently small δ, a uniform choice at that composition has probability at most n(0.6)^{s−1} of violating the run condition by sampling without replacement (at most one fixed marked bit in C). By Stirling the base-two log of the number of remaining choices divided by n tends uniformly to within o_{δ→0}(1) of one. Choose δ small enough that both counts exceed 2^{(1−min(ε/2,0.1))n} for all sufficiently large n. Even subtracting the possible late gains leaves the required drop.

## Further use of the lemma

For any fixed initial and terminal runs s,t with t≥s+2 and fixed a≥0, almost all length n−a words of this run type without nonpure borders have h/n within [0.48,0.52]. The complement is o(2^n) by binomial concentration. In this application X=O(2^−n/n) with a constant depending on a,s,t. Even the exceptional nonconstant words have no roots here for large n, by the bound 14x<2/2^n in rise §1. Thus each of these typical upward switches is free of simultaneous downward crossings, even when many upward classes coincide. This observation feeds the [global repair theorem](repair.md).
