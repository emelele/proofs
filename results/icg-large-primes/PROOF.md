# Maximum energy of integral circulant graphs at sufficiently large odd primes

**Computer-assisted proof draft** · Mathematical Proofs · 14 December 2026  
Research directed by [**emelele**](https://github.com/emelele) · Proof developed by OpenAI Codex · [Citation and BibTeX](README.md#how-to-cite) · [Review, prior work and limitations](REVIEW.md)

## Statement

Let $n=2m$ with $m=\prod_{i=1}^k p_i^{b_i}$ odd, $k\ge1$, distinct primes $p_i$ and positive integers $b_i$. On the residues modulo $n$, join two vertices if the gcd of their difference with $n$ belongs to a chosen nonempty set of proper divisors. The graph's energy is the sum of absolute adjacency eigenvalues.

Put $p=\min_i p_i$ and $N=\prod_i(2b_i+1)$. Let $L$ be the least common multiple of the exponents $b_1,\ldots,b_k$. Assume

$$p>32k^2NL.$$

For any integer $t\ge 1$ use the character matrix on its positive divisors

$$A_t[e,d]=\varphi(e)c_d(t/e),\qquad c_d(s)=\sum_{u\bmod d,\ \gcd(u,d)=1}\exp(2\pi\mathrm{i}su/d).$$

Here $\varphi$ is Euler's totient. Index the columns of $A_{p_i^{b_i}}$ by exponents $j=0,\ldots,b_i$. Write $D_i$ for the 1-norm of the image of the alternating signs $(-1)^j$. Write $R_i$ for the sum of the 1-norms of the images of the even and odd parts of $(-1)^{\lfloor j/2\rfloor}$, each filled with zeros off its support.

**Claim.** The maximum energy is

$$E_{\max}(2m)=m+\left(\prod_iD_i\right)\max_i\frac{R_i}{D_i}.$$

To recover all winning gcd sets, use each maximizing index $i$ and the following procedure.

1. For each odd order $d=\prod_\ell p_\ell^{j_\ell}$ assign the sign $(-1)^{\lfloor j_i/2\rfloor+\sum_{\ell\ne i}j_\ell}$.
2. Separate these signs by parity of $j_i$ into two vectors $z,h$, zero off their supports. Try both support orders and either overall sign independently for each part.
3. Put $v_d=z_d+h_d$ and $v_{2d}=z_d-h_d$. Retain exactly $v_1=-1$ and $(A_n v)_1\ge0$.
4. Return the gcd divisors $n/d$ for **all** orders $d\mid n$ with $v_d=1$.

The threshold depends on the entire exponent pattern. There is no required spacing between the primes.

## 1. Paths and the first variation

### From adjacency eigenvalues to signs

Let $x_d$ be the bit selecting differences of additive order $d$, so $x_1=0$. Each additive character of order $e$ gives eigenvalue $\sum_d c_d(n/e)x_d$ by applying the adjacency operator to that character. Frequencies of the same order differ by multiplication by a unit, which permutes the allowed differences. Their multiplicity is $\varphi(e)$, so energy equals $\lVert A_n x\rVert_1$. The Chinese remainder theorem gives tensor multiplication across coprime factors.

Write $v=2x-\mathbf1$. Summing all columns gives $A_n\mathbf1=n\mathbf e_1$ by character orthogonality. Since the first row is $\varphi(d)$, its signed sum has magnitude at most $n$. Thus

$$2E=n+(A_nv)_1+\sum_{e>1}|(A_nv)_e|\le n+\lVert A_nv\rVert_1.$$

Equality requires precisely the nonnegative first output in step 3. For each odd $d\mid m$ put $(z_d,h_d)=((v_d+v_{2d})/2,(v_d-v_{2d})/2)$. These pairs are signed coordinate vectors. Since $A_2$ has rows $(1,1),(1,-1)$, the output consists of $2A_m z$ and $2A_m h$. Swapping the supports and flipping either overall sign preserve the norm. Put order 1 in the support of $h$, fix $h_1=-1$, and orient $z$ for nonnegative first output. Hence the signed maximum attains the graph bound. Positive energy is possible, so the empty set cannot win.

### The two sets of labels

Maximize the signed norm by pairing the output with an independent sign vector. On each side encode every pair of signs as above. Write $H=A_2$. Since $H^3=2H$, each interaction between labels $X,Y\in\{\pm e_1,\pm e_2\}$ contributes $2X^THY$ times the odd matrix entry. Call a pair bad if $X^THY=-1$. The bipartite graph of good pairs is an eight-cycle, as can be checked from the four labels.

For a prime power $q^b$, subtracting the multiples of $q$ from the full sum of roots of unity yields $c_{q^j}(s)=q^j[q^j\mid s]-q^{j-1}[q^{j-1}\mid s]$ for $j>0$, with $c_1=1$. Reverse the rows of $A_{q^b}$, divide by $q^b$ and multiply entry $(i,j)$ by $(-1)^{i+j}$. Row and column signs can be absorbed into the labels. Substitution gives the following matrix with $r=1/q$, $a_0=1$ and $a_j=1-r$ for $j>0$.

$$B[i,j]=\begin{cases}
a_j a_{b-i}(-r)^{i-j}&j\le i,\\
1-r&j=i+1,\\
0&j>i+1.
\end{cases}$$

Write $T$ for total signed mass of the product of these matrices and $B_-$ for its signed mass on bad pairs. The objective is $2m(T-2B_-)$, so we minimize $B_-$.

Call (i,i),(i,i+1) short edges. They form the path column 0, row 0, column 1, row 1, …, column b, row b. There are 2b+1 short edges, each of weight 1 at r=0. Call (i+1,i) a jump for 0≤i<b. Each has derivative −1. A pure axis walks around the eight-cycle in one direction on its path and ignores all other coordinates. Thus it has no bad all-short tuples, and a single jump with other edges short is bad exactly when the jump is on its axis. In original signs these are the two parity parts in the statement. Indeed consecutive column labels along this axis are perpendicular with negation on each return. Undoing alternating signs preserves this description, and other columns simply alternate. By tensor multiplication the signed norm for axis $i$ is $2R_i\prod_{\ell\ne i}D_\ell$. This accounts for the two possible directions and all starting labels by the choices in step 2.

For any labeling good on every all-short tuple, let F_i be the fraction of bad tuples when choosing a uniform jump in i and independent uniform short edges elsewhere. We prove

    Σ_i F_i ≤ 1, with equality only on pure axes.                  (1)

## 2. A weighted intersecting-family inequality

In a set of coordinates consider families f,g of subsets with every f-set meeting every g-set. Draw disjoint subsets A,B independently *across coordinates*. In coordinate i choose membership in A only, B only or neither with probabilities a_i,c_i,1−a_i−c_i. Assume each (a_i,c_i) belongs to the convex hull of

    (1/3,1/3), (1/2,0), (0,1/2).

Define S as the sum over i of the probability that forcing i into **both** sets gives membership in f and g, sampling all other coordinates as above. Then S≤1. For all probabilities (1/3,1/3), equality forces f=g={sets containing a fixed coordinate}.

Enlarging to upward closures preserves cross-intersection and cannot decrease S. By separate affinity it suffices to use the three vertices. Call their coordinate groups K,I,J respectively. Under ordinary sampling A sees a uniform subset of I and none of J, and B the reverse.

For a K-subset X put f₀(X)=Pr[X plus the random I-subset belongs to f]. Define g₀ on Y using J. Let U={f₀>0}, V={g₀>0}. They are cross-intersecting by disjointness of I,J. Round f₀ upward to F in {0,1/2,1}, and similarly G. Write u,v for the probabilities of U,V under marginal K sampling, and s,t for the probabilities that F,G equal 1/2. Assume u≥v by exchange.

### The K contribution

For every forced K coordinate the random I,J parts are independent. Thus the K contribution is bounded by the forced-coordinate sum for F and G. On one K bit the centered unit function is (bit−1/3)/√(2/9). Its correlation across the disjoint pair is −1/2. Tensor products give the orthonormal basis indexed by subsets L, with correlations (−1/2)^|L|. Forcing a bit into both arguments gives the same product expectation as taking both discrete differences there because all other terms vanish by cross-intersection on the disjoint remaining bits. A difference removes that bit from a basis product with multiplier 1/√(2/9). Thus the forced sum is

    (9/2) Σ_{L nonempty} |L| (−1/2)^(|L|−1) F̂(L) Ĝ(L)
    ≤ (9/2) √(W(u,s) W(v,t)),
    W(u,s)=(u−s/2)(1−u+s/2)−s/4.

This is Cauchy–Schwarz since d/2^(d−1)≤1, and W is the variance.

### The I and J contributions

Fix disjoint X,Y on K. For a forced i∈I to contribute, some set in g consisting of Y, a J-subset and i must exist. Then **every** accepted I-subset at X must contain i. With h≥1 such possible i, the total conditional contribution is ≤h/2^(h−1)≤1. A nonzero contribution requires F(X)=1/2, Y outside V, and Y meeting every X' with F(X')=1. Indeed any disjoint such X' would have f₀(X')>1/2 despite a mandatory i.

For cross-intersecting families of K-measures x,y we have y≤B(x), where

    B(x)=min((1−x)/(1+3x), (1−x)^(5/2)).

First, the zero joint probability and the centered correlation bound 1/2 imply xy≤√(x(1−x)y(1−y))/2. Second, take the downward complement of the upward closure of the first family. At bias 1/3 it has measure ≤1−x. At bias 2/3 it contains all complements of second-family members. Every downset has its bias-2/3 measure at most the 5/2 power of its bias-1/3 measure. Induct on dimension with the ratio w≤1 of the two section measures at bias 1/3 (zero denominator is trivial). The needed inequality is (1+2w^(5/2))/3 ≤ ((2+w)/3)^(5/2). The right minus left is nonnegative at both endpoints and its derivative changes sign only from positive to negative.

In particular v≤B(u). The possible Y above have measure at most z=B(u−s)−v, since their union with V meets the full F family. Applying the same centered correlation bound to the two necessary events bounds the I contribution by

    C(u,v,s) = min(s,z, sz + √(s(1−s) min(z,1/4))/2).

The J contribution is bounded by C(v,u,t).

### Four scalar parameters

We verify on 0≤v≤u≤1, v≤B(u), u≤B(v), 0≤s≤u, 0≤t≤v that

    (9/2) √(W(u,s) W(v,t)) + C(u,v,s) + C(v,u,t) ≤ 1.          (2)

If u≥.99 put d=1−u. Use W(u,s)≤1/4, W(v,t)≤v≤d^(5/2) and C≤s or t. The bound is 1−d+d^(5/2)+(9/4)d^(5/4)≤1, strict for d>0.

When .31≤v≤u≤.36 and s,t≤.02, write H₀=1−u−v−3uv≥0. Then z≤.52H₀+1.15s≤.071 by the derivative of (1−x)/(1+3x) on [.29,.36] and H₀≤.0917. Thus C≤.071s+(s+z)/4≤.61s+.13H₀ and likewise on exchange. Also W(u,s)≤u(1−u)−.39s. By the arithmetic mean inequality the first term of (2) is at most

    1−.375H₀−.8775(s+t).

Indeed the omitted quadratic loss is 2.25[(u−1/3)²+(v−1/3)²]+1.125(u−1/3)(v−1/3), strictly positive off the center. This proves (2) here, with equality only at u=v=1/3,s=t=0.

Elsewhere [boxes.cpp](../../checks/icg-large-primes/boxes.cpp) checks strict inequality in units 10^−8, and [verify.py](../../checks/icg-large-primes/verify.py) independently uses units 10^−10. For each closed box clip v above by the smaller of the upper u and B(lower u), then clip s,t by the upper u,v. For W bound x(1−x) by 1/4 minus squared distance from 1/2 to the possible interval of x=u−s/2 and subtract the lower s/4. For C use upper s and z, with z bounded using lower u, upper s and lower v. Bound s(1−s) by upper s times one minus lower s. All bounds round outwards. Split overlapping closed halves until strict or in the analytic central box. The C++ root checks its output by integer squaring, and the intermediate products fit signed 64 bits at scale 10^8 (even 4·10^16 is below 2^63). Both checks passed.

For the all-K case s=t=0, equality requires u=v=1/3. Equality in the correlation bound forces only degree-one nonconstant Fourier terms. A Boolean affine function has at most one nonzero bit coefficient (otherwise restrict to the corresponding square). Hence both families are the same dictator. Returning from upward closures, every set containing that bit occurs with positive probability on its shore in the forced-bit test, so equality requires the original families to be full dictators too.

## 3. From boxes on paths to (1)

Choose independently a uniform segment of three consecutive short edges centered on (j,j+1), j=0,…,b−1 in each path. Its endpoints are column j and row j+1. The product of these segments gives a two-level box on each shore. Regard choosing row j+1 as including that coordinate in A and choosing column j as including it in B. All short tuples correspond exactly to disjoint pairs. One jump forces both inclusions in that coordinate.

On a box every row label is good with the empty column label, hence at most two labels occur there. Likewise on the other shore. If a shore is constant, every pair is good. Otherwise exactly one of the four label combinations is bad, since the good graph is an eight-cycle and the empty labels give three good combinations. Let f,g record the sets with the two respective offending labels. These families are cross-intersecting.

Conditional on segment j, choose probabilities

    a=(j+1)/(2b+1), c=(b−j)/(2b+1), 1−a−c=b/(2b+1).

They are the mixture of the three vertices in §2 with weights 3, 2j, 2(b−1−j) divided by 2b+1. Averaging over j gives each short edge probability 1/(2b+1) because a shared diagonal uses the two incident contributions, and boundary diagonals have only one. Forcing both inclusions instead gives a uniform jump. Thus averaging S proves (1).

If equality holds then on **every** box the all-K term must attain equality because its mixture weight is positive. Consequently both labelings are constant off a common dictator coordinate and use distinct labels along it. Adjacent boxes differ by sliding one segment one step. Their overlap fixes one row and one column there and leaves all other bits free. On this overlap either the dictator remains visible or both restrictions are constant, so the dictator is the same on both boxes. Connectivity makes it global. All other coordinates can be varied by adjacent steps inside boxes and do not affect either label. Along the chosen path each length-three segment has good successive edges and a bad endpoint pair. The walk in the eight-cycle cannot backtrack on any two successive steps, since that would make a segment's endpoints good. Every two-step portion belongs to a segment. Thus the walk has constant direction as required.

## 4. Explicit finite-prime transfer

Each F_i has denominator dividing b_i N/(2b_i+1). For nonpure labelings good on all short tuples, (1) therefore gives Σ F_i ≤1−1/(NL).

Set λ_i=b_i/((2b_i+1)p_i), λ=max λ_i≥1/(3p). For a labeling good on all short tuples, its signed bad mass differs from

    −N Σ_i λ_i F_i

by at most 4Nk²/p². To see this, one-jump tuples have their leading magnitude 1/p_i multiplied by at most 2k factors between 1−1/p and 1, so their total correction is at most 2Nk²/p². In a single path the absolute mass at i−j≥2 is at most b/(p²(1−1/p))≤(2b+1)/p². All nonshort edges together have absolute mass at most (2b+1)/p by the same series starting at distance one. Thus terms with just one longer edge add at most Nk/p² and terms with at least two nonshort coordinates at most Nk²/p² by summing the binomial tail for k/p≤1/2.

A pure axis attaining λ beats every nonpure all-short-good labeling by at least λ/L−8Nk²/p²>0 at the stated threshold. A labeling with a bad short tuple has mass at least 1−2k/p−2Nk/p>0 by the same binomial estimate, while the pure comparison is strictly negative. Only pure axes remain. Compare their **exact** scores to select the winners, even for arbitrarily close leading values. This completes the conditional classification.
