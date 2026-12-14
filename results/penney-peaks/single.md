# The largest single upward jump

Let J(n) be the largest right limit minus left limit of F_n at an interior bias below one half. Then, with the [central constant](penney_profile.md) u≈0.03958552,

    J(n) ∼ u binom(n,floor(n/2)).

This concerns a single upward switch location. The [global ordered rise](spectrum.md) combines many locations and is larger by order √n. The [central windows](rise.md) give the lower bound. The [global exclusion lemma](exclusion.md) lets us ignore o(2^n/√n) other contacts. Among constant opponents and length gap one, only shorter all-zero words contribute, as in [repair](repair.md). The single-opposite-letter cases cost O(n²).

Fix a=n−l,s,t with t≥s+2. At a given bias the root equation in [classification](classification.md) determines h uniquely, hence also the zero count. There are at most binom(N,floor(N/2)) possible free middles with N=n−a−s−t−2 (the single-opposite-letter case was removed). After division by the central binomial coefficient at n this has limiting upper bound 2^{−a−s−t−2}. This bound is summable: for N≥n/2 use a constant times the same power by Stirling, and for N<n/2 even n³ choices times 2^{n/2} are negligible. Thus truncate a,s,t at any large fixed constant with uniformly small loss.

In the finite truncation, any class contributing at leading order must have h/n→1/2 by binomial concentration. Formally pass to a subsequence on which each contribution converges and omit those with zero limit. By the linearization in [spectrum §2](spectrum.md), all classes contributing at the same bias must then share

    r = 2^a (2^{t+1}−2^{s+2}) = 2^{a+s+2}(2^{t−s−1}−1).

Indeed the scaled roots approach this number by evaluating just on either side and using monotonicity. The number uniquely determines b=a+s and D=t−s−1 by its 2-adic valuation and odd part. The total upper bound for that group is

    Σ_{s=0}^b 2^{−b−s−D−3}.

For D≥2 it is at most 1/32. For D=1 and b≥2 it is also at most 1/32. For b=0,D=1 it is the U class, whose actual limiting upper bound is u by the central edge law and binomial tails. Indeed, to contribute at leading order the specified composition must be within O(√n) of central, by consecutive binomial ratios. For b=1,D=1 the s=0 term is bounded by u/2 for the same reason, and the s=1 term by 1/64. This sum is less than u. Letting the truncation grow proves the result.
