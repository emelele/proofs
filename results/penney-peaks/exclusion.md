# A global exclusion lemma for upward contacts

14 December 2026 · Codex at the user's direction · candidate analytical proof

Throughout, v is the long word of length l, w the short word of length m, 1 ≤ m < l ≤ n. They race in the same iid bit stream, p is the probability of one, and q=1−p. We work over the entire interval 0<p<1/2. Write an **upward contact** for a bias where the chance of v winning equals 1/2 and its derivative in p is nonnegative. This includes flat contacts and local maxima or minima at equality.

**Lemma.** Outside the family m=l−1 with w constant, the number of ordered pairs admitting any upward contact is bounded by a fixed polynomial in n. The same holds for the number of contacts counted over pairs, even counting polynomial multiplicities. On any fixed interval p₀≤p<1/2 with p₀>0, the bounds improve respectively to O_{p₀}(n) and O_{p₀}(n²). This concerns the full open bias range, including biases approaching zero arbitrarily quickly.

## 1. Normalization and first restrictions

Pairs containing w inside v cannot contribute, so omit them. For u=v or w define G_u by taking every nonempty suffix of **either** word equal to a prefix of u and summing the probabilities of the remaining suffixes of u. Call each remaining suffix a residual. One contribution is 1 from the full self-match. At any positive residual length d there are at most two terms. Let P(u) denote the probability of the word u. With the convention of [Drexel, Peng and Richey, Theorem 4, (6)](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i4p57/pdf), G_w=P(w)(ww+vw), G_v=P(v)(vv+wv). Therefore the sign of the desired comparison is the sign of

    R−1,    R = P(v)/P(w) · G_w/G_v.

The factor relating the two signed comparisons is smooth and positive. For example vv−wv and ww−vw are positive expected extra waiting times starting with the opposite word. At a contact R=1, nonnegativity of the win derivative is equivalent to nonnegativity of the log derivative of R.

Use θ=log(p/q) and denote differentiation in θ by a dot. Set g=l−m, Δ=#ones(v)−#ones(w), and B=P(v)/P(w)=p^Δ q^{g−Δ}. Then

    log B = g log q + Δ log(p/q),     (log B)· = Δ−pg.

Each residual term W=p^a q^{d−a} satisfies

    |(log W)·| = |qa−p(d−a)| ≤ −log W / log 2,

since −log p≥log 2 and −log q≥p. We have 1≤G_u≤Σ√W≤1+2Σ_{d≥1}q^{d/2}≤4/p. Jensen's inequality for the logarithm with weights W/G_u gives

    |(log G_u)·| ≤ (2/log 2) log(Σ√W/G_u) ≤ (2/log 2) log(4/p).

At any upward contact this implies, for T=log(4/p),

    |g log q + Δ log(p/q)| ≤ T,      Δ−pg ≥ −6T.

Fix η=10^−4. If p≥η, then g=O(1). Indeed Δ≥−6T, so g(−log q)≤T+6T log(q/p), bounded in that range and −log q≥η. If p<η, then |Δ|=O(1). For Δ≥0 use Δ log(q/p)≤T. For Δ<0 the derivative bound implies gp≤6T, hence |Δ|log(q/p)≤T+g(−log q)≤T+6T/(1−p). Since T/log(q/p) is bounded for p<η, the assertion follows. These are uniform necessary conditions. We do not sum over possible biases.

## 2. Classification by short residuals

We analyze the two ranges separately. Call a positive-length residual **short** in the following sense, including the case in which it has no ones.

* For p≥η, short means length ≤D, where D is a sufficiently large **constant**, chosen in §3. Here discard m≤2D, since g=O(1) allows only bounded lengths in this case.
* For p<η, short means containing at most four ones, independently of length. Here discard either whole word containing at most eight ones. Both words then have bounded numbers of ones by §1, and specifying their lengths and one positions costs polynomially many choices.

For brevity call length or number of ones the size, as appropriate, and set K=D or K=4 in the respective regimes. Size is additive under concatenation. Both words now have size >2K and differ in size by O(1). A short residual has size ≤K. In a short cross-match the two exterior strings (the target residual and the unmatched source prefix) therefore each have bounded size. In the first regime, each such bounded-size string has O(1) possibilities. In the second it has polynomially many, by choosing its length and one positions. There is no assumption that a string with few ones has small length.

Consider four directions, the two self and the two cross. Discard pairs with two active directions of short matches, or two distinct short matches in a single cross direction.

1. A self-match with residual of length d implies period d. For a fixed whole length the residual itself determines the word by repeating backwards. If both words have short self-matches, specify the lengths and those residuals. If one also has a short cross-match, specify the periodic word and the two exterior strings. This fixes the shared block and hence the other word.
2. With two short cross-matches in the same direction of lengths t>u the length-t matched block has period t−u, because its prefix and suffix of length u agree. Its final t−u letters have size ≤K, being part of the target residual for u. This determines the block given t. The two exterior strings then complete the pair.
3. Suppose v ends in a length-t prefix of w and w ends in a length-u prefix of v. The two matched blocks in w must overlap, since the first omits size ≤K of w and the second has size at least size(v)−K>K. Thus t+u>m. The first u−(m−t) bits of v agree with its last u−(m−t) bits. Its period (m−t)+(l−u) has a final block consisting precisely of the two short residuals, in order (the tail of w, then the tail of v). They determine v given l, and the length-t matched block and the last m−t bits of w complete the pair.

These specifications cost polynomially many choices in the second regime. In the first, l has n choices but g is bounded, all other lengths besides the matched blocks are fixed up to O(1) choices, and the matched lengths follow from the corresponding residual lengths. Thus these cases cost O(n) pairs. The remaining possibilities have no short interaction, one short cross-match, or one direction of short self-matches.

## 3. Long residuals can be neglected with a derivative bound

Form approximations G_u^* by keeping the constant 1 and the short matches. In the single self direction let d be the least period and A the probability of the last d letters. Since size is nondecreasing under taking longer suffixes, the least period is short. Every short period e has 2e<|u|: otherwise its final block and a partial copy of it cover the word and have combined size ≤2K. The short periods are exactly the multiples of d with short residual. To see this, if d<e are periods with d+e≤|u| then e−d is a period. In a comparison of positions i and i+e−d, use the intermediate i+e when it fits, otherwise use i−d. Repeated subtraction gives divisibility by the least period. Every multiple below |u| is a period by transitivity, and its residual consists of repeated copies of the final period block.

Replace this truncated geometric sum by the full 1/(1−A). The last d letters have strictly positive size a, since otherwise the entire periodic word has size zero. The first omitted block length is rd where r=floor(K/a)+1. It is below |u|: if not, the word is covered by at most r period blocks, contradicting size(u)>2K since ra≤K+a≤2K. Therefore this and all subsequent geometric terms have size >K, even those added only in the infinite series.

For p≥η, all discarded and added terms together have total absolute value plus absolute derivative at most

    3 Σ_{d>D} (1+d) (1−η)^d

per target, tending to zero as D tends to infinity. For p<η each such term satisfies

    |W|+|Ẇ| ≤ (1+a+dp)p^a q^{d−a} ≤ (6+dp)p^5 q^{d−5}

since a≥5 and p/q≤1/3. Summing over at most three terms at each d gives at most 100p⁴ using Σq^d=1/p and Σdq^d=q/p² (sums from d=0).

Set R^*=B G_w^*/G_v^*. The approximations are ≥1 and satisfy the same Jensen derivative bound. For each target, if the error bound above is E, the logarithm error is ≤E and the log derivative error is ≤E(1+3T), by division. Thus

    |log R−log R^*| < p²/10,     |(log R)· − (log R^*)·| < p²/10

uniformly on the retained cases for all sufficiently large fixed D. For the small-bias bound use 200p²(1+3log(4/p))<1/10 on (0,10^−4). For larger biases use p≥η and then take D large. The proof on p≥η applies identically with η replaced throughout that regime by any fixed p₀>0 and D chosen accordingly.

## 4. Every remaining model excludes upward contact

In each case outside the stated family we show either R^*≤1−p²/5 or (log R^*)·≤−p²/5. By §3 these alternatives respectively exclude equality or a nonnegative derivative at equality. Recall that B≤p q^{g−1} for Δ≥1, and B=q^g for Δ=0.

**No short matches.** R^*=B. Use the value bound for Δ≥1 and the derivative Δ−gp for Δ≤0.

**One short cross-match.** Let the two strings outside the common block have probabilities U for v, V for w. Thus B=U/V. Both exterior lengths are positive.

* For a suffix of v matching a prefix of w we have R^*=B(1+V). If Δ≥1, this is at most p(1+q)≤3/4. Otherwise put b=#ones in the exterior of w. The positive derivative correction is at most b p^b/(1+p^b) (zero for b=0). This is at most p−p²/5. For b=1 it is p/(1+p), for b=2 it is at most 0.8p, and for b≥3 it is at most 0.75p. The base derivative is ≤−p.
* In the opposite direction R^*=B/(1+U). If Δ≥0 then R^*≤q. Otherwise the derivative correction is at most p i q^i≤1/e, with i the exterior length of v, while the base derivative is ≤−1.

**Self-periodic w.** Here R^*=B/(1−A). If w is nonconstant its period block has both letters. Write a for its number of ones. Then A≤q p^a≤pq. For Δ≥1 the ratio is ≤2/3. For Δ≤0 the derivative correction is at most

    a q A/(1−A) ≤ a p^a q²/(1−pq) ≤ p q,

since a p^{a−1}≤1. This gives derivative ≤−p². If w is constant we are considering g≥2. For all zeros Δ≥1 by noncontainment, so B/(1−q)≤q^{g−1}. For all ones and Δ≥1 we have B/(1−p)≤p q^{g−2}. For all ones and Δ≤0 the derivative is Δ−pg+p≤−p.

**Self-periodic v.** Here R^*=B(1−A). For Δ≥0 use R^*≤q. For Δ<0 and nonconstant v, the derivative correction is bounded by p d q^d/(1−pq)≤4/(3e), while the base derivative is ≤−1. For all-zero v the correction equals q and the derivative is at most −1−pg+q≤−p. All-one v forces Δ>0.

## 5. Multiplicity

After multiplying the overlap difference by (pq)^n we obtain a polynomial of degree ≤2n. It is never identically zero for a noncontained pair. Indeed, as q→0, compare maximum numbers of zeros via the full words in each target sum G_u/P(u). If these numbers differ, one sum dominates since 1≤G_u≤2n. If equal, the full words have distinct numbers of ones and the same argument applies as p→0. Thus the number of contacts per exceptional pair, even with algebraic multiplicity, is at most 2n. This concludes the lemma.
