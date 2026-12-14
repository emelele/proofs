# Boolean block sensitivity versus polynomial degree — a 15/32 bound and a gap for three relaxations

Research draft · 14 December 2026 · Built together with Astra 6.3

Research directed by [**emelele**](https://github.com/emelele) · [Citation and BibTeX](README.md#how-to-cite)

**Abstract.** We prove $\limsup B_d/d^2<15/32$ for the largest block sensitivity $B_d$ of a total Boolean function of real degree at most $d$. For comparison, three relaxations have the same limiting ratio in $(0.484924,0.484925)$. The strongest retains the individual Walsh coefficient lattice, exact Parseval equality, all one-bit answers and bounded Hamming layer means. Its witnesses can agree with parity outside an exponentially small fraction of the cube. We characterize the common threshold by sampling entire functions. The Boolean upper bound uses a local estimate for spectral sensitivity and joint sign distributions on two-dimensional faces. A finite certificate and four interpolation tail bounds give the separation. We also obtain explicit bounds starting at degree 33.

## 1. Statement and reduction

Let $B_d$ be the maximum block sensitivity of a total Boolean function of real multilinear degree at most $d$, over any number of bits. At one input, count disjoint nonempty sets of coordinates, each of which changes the answer when flipped separately. For any $n$ such sets, assign each set a fresh bit that toggles the set. Fix all other coordinates and recode the output as a sign $g$. Substitution is affine in each original variable and multilinearization preserves the degree bound. Thus

$$
g:\{0,1\}^n\longrightarrow\{-1,1\},\qquad g(0)=1,\quad g(e_i)=-1.
$$

Conversely these $n$ individual bits witness block sensitivity at least $n$.

For $n\ge d$ put $t_k=1-2k/n$, and define the normalized Krawtchouk basis by

$$
P_0=1,\quad P_1=t,\qquad (n-j)P_{j+1}=ntP_j-jP_{j-1}.
$$

When $d=1$ the first two definitions suffice. Consider a real polynomial $q=\sum_{j=0}^d F_jP_j$ satisfying

$$
q(1)=1,\qquad q(t_1)=-1,\qquad |q(t_k)|\le1\quad(0\le k\le n).
$$

Define $L_d$ as the largest such $n$ with $\sum_{j=0}^d|F_j|\le 2^{d-1}$. Define $G_d$ using instead $\sum_{j=1}^d|F_j|\le 2^{d-1}(1-F_0^2)$. These are real coefficient relaxations. Neither imposes integrality on individual Fourier coefficients. Parity on $d$ bits witnesses feasibility at $n=d$. Finiteness follows already from the grid conditions, as shown below.

To test the loss from averaging, define $A_d$ as the largest $n\ge d$ admitting a real-valued function $g$ of degree at most $d$ on the $n$-cube with the following properties.

* $g(0)=1$ and $g(e_i)=-1$ for every $i$.
* Every layer mean lies in $[-1,1]$.
* Every individual Walsh coefficient belongs to $2^{1-d}\mathbb Z$ and $\sum_S\widehat g(S)^2=1$.

Only the means are bounded on the remaining layers. A pointwise bound by one in absolute value would force signs everywhere by the last equality. The reduction below shows $B_d\le A_d\le\min(G_d,L_d)$.

**Theorem 1 (the separation).** There is a constant $C_*$ such that

$$
\limsup_{d\to\infty}\frac{B_d}{d^2}
\ <\ \frac{15}{32}\ <\ \lim_{d\to\infty}\frac{A_d}{d^2}
\ =\ \lim_{d\to\infty}\frac{G_d}{d^2}
\ =\ \lim_{d\to\infty}\frac{L_d}{d^2}
\ =\ C_*,\qquad 0.484924<C_*<0.484925.
$$

Thus the loss exceeds $0.016174$ in the coefficient of degree squared. For example, on $n=\lfloor0.48d^2\rfloor$ bits for all sufficiently large $d$, there is a witness for $A_d$ agreeing with a parity on all but at most a $2^{-\lfloor d/200\rfloor}$ fraction of inputs. No sign function of degree at most $d$ has the required one-bit answers there. The lower bound concerns the relaxations alone.

**Theorem 2 (finite degrees).** For every integer $d\ge D$, $B_d\le L_d<cd^2$ for each of the following pairs $(D,c)$.

$$
(33,0.49),\quad (3000,0.486),\quad (25000,0.485),\quad (10^8,0.48492499).
$$

Terminating decimals in estimates denote exact rationals.

**Corollary for exact quantum queries.** Along any sequence of total Boolean functions $f$ with block sensitivity tending to infinity, the number $Q_E(f)$ of queries required to compute $f$ exactly satisfies

$$
\liminf\frac{Q_E(f)}{\sqrt{\operatorname{bs}(f)}}>\sqrt{8/15}>0.730.
$$

Indeed each query increases the degree of the amplitude polynomials by at most one. Squaring and summing the accepting amplitudes gives degree at most $2Q_E(f)$ for the acceptance probability, equal to $f$ in the exact case [7]. Apply Theorem 1 at the actual degree, which tends to infinity by §1. This records the polynomial-method consequence only. A direct search argument gives a stronger bound. In the standard bit-query model compare the base input with each of $m$ disjoint block flips. At a query with base-state probability $p_i$ of querying block $i$, the angle between the two runs increases by at most $2\arcsin\sqrt{p_i}$ by the triangle inequality for unit-vector angles and the oracle overlap at least $1-2p_i$ on that base state. Use purified algorithms. Since $\sum p_i\le1$ and $\arcsin u\le u+O(u^2)$ on $[0,1]$, the sum of the $m$ angles grows by at most $2\sqrt m+O(1)$ per query. Exact answers require orthogonal final states for each pair, giving a limiting lower constant at least $\pi/4$. See [8] for the related optimal search bound.

**Background.** The reduction to a univariate polynomial on Hamming layers goes back to Nisan and Szegedy [9]. For the classical spacing of Fourier coefficients see [10, Theorem 6.4]. Lluís Eriksson's December 2026 manuscripts introduce the granular Parseval framework [1], give finite certificates including degrees 33 through 40 [2], and develop disk-constrained polynomial inequalities [3]. His discrete result [4, Theorem 1.2] gives an asymptotic upper constant of $0.49$. The smaller constant in his Theorem 1.1 uses a continuous tail. The grid in this paper remains discrete. Our analysis uses his disk and arc ideas. We determine the common limiting value for the three relaxations and show how much is lost by discarding the joint signs on edges and squares. The exponent in the degree versus sensitivity problem remains open.

**Reduction to the relaxations.** Let $F_j$ be the sum of the Walsh coefficients of $g$ at level $j$, using characters $(-1)^{\sum_{i\in S}x_i}$. Inclusion-exclusion makes every nonconstant ordinary multilinear coefficient an even integer. Substitution of $x_i=(1-(-1)^{x_i})/2$ puts all Walsh coefficients in $2^{1-d}\mathbb Z$. Hence $|\widehat g(S)|\le2^{d-1}\widehat g(S)^2$. Parseval gives both budgets by summing over all sets or only nonempty sets. The same calculation applies to every witness for $A_d$, since it uses only the lattice and total energy at this step. On layer $k$, the mean of a size-$j$ character is

$$
P_j(t_k)=\binom nj^{-1}\left[v^j\right]\,(1-v)^k(1+v)^{n-k},
$$

by counting intersections. Logarithmic differentiation gives the recurrence. Thus $q(t_k)$ is the layer average of $g$.

**Restriction for the first budget.** An $L_d$ witness passes to fewer bits, down to $d$. Average any size-$j$ character over its support and fix $n-n'$ bits to zero. The new level is the intersection size with the remaining $n'$ bits. Its law splits each coefficient into nonnegative fractions summing to one, so total absolute mass cannot increase. The values on retained layers are unchanged. For $G_d$ we work directly with the given grid size.

**Grid and disk estimates.** Write $M_0=\|q\|_{[-1,1]}$. The Markov brothers' inequality [5] gives $\|q''\|\le d^2(d^2-1)M_0/3$. Linear interpolation at spacing $2/n$ yields

$$
M_0\le1+d^4 M_0/(6n^2).
$$

If $n\ge d^2$ this gives $M_0\le6/5$ and $n\le\|q'\|\le d^2M_0$ by the endpoint constraints. Thus all four maxima are finite. For any fixed $c>0$ the condition $n\ge cd^2$ gives $M_0=O_c(1)$ as $d\to\infty$. To see this even for small $c$, interpolate at $l$ consecutive nodes enclosing the evaluation point. For fixed $l$ the norm of the interpolant there is bounded in terms of $l$ by rescaling to unit spacing. The remainder is at most

$$
M_0\,\frac{(2(l-1)/c)^l}{l!(2l-1)!!},
$$

by the order-$l$ Markov inequality. This coefficient tends to zero as $l$ grows.

For $n>d$ with $n\ge cd^2$ and $d^3\le n^2$, the recurrence bounds every $|P_j|$, $j\le d$, on the complex unit disk by

$$
\prod_{j<d}\frac{n+j}{n-j}\le\exp\left(\frac{d(d-1)}{n(1-d^2/n^2)}\right)\le e^{1/c}.
$$

Use $\log((1+x)/(1-x))\le2x/(1-x^2)$ termwise. For $n=d=1$ the unit bound follows directly from $P_0,P_1$. The disk bound for $L_d$ is $2^{d-1} e^{1/c}$. For $G_d$ replace $2^{d-1}$ by $2^{d-1}+1$ since $|F_0|\le1$.

## 2. A potential for the disk constraint

Take $0.8\le\mu\le0.84$ and let $A$ be the arc through $-1$ on the unit circle between the roots of $D(w)=(w-1)^2+4\mu^2 w$. Off $[0,1]\cup A$ put

$$
R(w)=\sqrt{D(w)},\qquad B(w)^2=(1+R(w)/(w-1))/2,
$$

with $R(w)/w\to1$, $B(w)\to1$ at infinity. We give branch details because the strip width matters.

* Cut $R$ along $A$, so $R$ is positive on the positive axis and $R(0)=1$. On either bank of $A$ the square of $R/(w-1)$ is $1-\mu^2/\sin^2(\arg(w)/2)\in[0,1)$. Thus $B^2$ has positive bank values. It has no zero or pole in the cut plane, since $R=1-w$ would imply $w=0$. Its winding about zero on a tight loop about $A$ is zero, as on a large circle, hence also around $[0,1]$. This proves existence of the stated branch.
* On the banks of $(0,1)$, $B^2<0$. The differential $B(w)\,dw/w$ is purely imaginary along both cuts. At 0 and 1 we have respectively $B^2=-\mu^2w+O(w^2)$ and $B^2=\mu/(w-1)+O(1)$. These singularities of the differential are integrable. At the ends of $A$ it is bounded. The bank signs follow by continuation around 1 from the positive real axis, giving negative imaginary $B$ above $(0,1)$ and positive imaginary $B$ below it. Shrinking loops to the cuts gives zero real periods.

Write $U$ for the single-valued real part of its primitive, normalized to vanish on $[0,1]$. Both banks agree by continuity around an endpoint. Set $V(t)=U(t^2)/2$. It vanishes on $[-1,1]$, grows as $\log |t|+O(1)$ at infinity and is constant on the two circular cuts $t^2\in A$. Denote that constant by $h_*$. On $-1<w<0$ the branch of $B$ is positive by continuation around 0 from the upper bank of $(0,1)$ where it is negative imaginary. Substituting $w=-x^2$ gives

$$
h_*=\int_0^1\frac{\mu}{1+x^2}
\sqrt{\frac{2}{1+\sqrt{1-(2\mu x/(1+x^2))^2}}}\,dx=:h(\mu).
$$

The integrand is strictly increasing in $\mu$. Write $\mu_*$ for the unique solution of $h(\mu_*)=\log 2$. The numerical bounds in §8 put it between $0.83311864$ and $0.8331188$. The minimum principle gives $V>0$ in the cut domain.

**Phase.** Start the phase $r$ near $t=1$ on the lower side of the slit, with $r(1)=0$ and $dr=i B(t^2)\,dt/t$. Then $\operatorname{Im}r=V(t)$ there. On the lower bank $t=\cos\theta$ of the real slit its real value increases, with

$$
\frac{dr}{d\theta}=\lambda(\theta)=
\sqrt{\frac{2\mu^2}{\sin^2\theta+\sqrt{\sin^4\theta+4\mu^2\cos^2\theta}}},\qquad
\mu\le\lambda\le\sqrt\mu.
$$

This follows by squaring the differential and rationalizing. For $b=\sin^2\theta$ the radical lies between $2\mu-b$ and $2-b$, by squaring the positive sides (the lower bound is automatic when $2\mu-b\le0$). This gives the two bounds on $\lambda$. At $t=0$ the zero of $B(t^2)$ cancels the denominator on continuation along the bank. At both ends the primitive has a simple square-root expansion in the distance from the endpoint. Thus its inverse $t=p(r)$ extends analytically across the real axis, even about each endpoint value of $r$. Equivalently invert the positive analytic derivative above on the entire real $\theta$-axis and compose with cosine. This gives a real even periodic function with range $[-1,1]$.

Two additional properties will be useful. First, the radical in $\lambda^2$ is a convex function of $b=\sin^2\theta$, since its square is $(b-2\mu^2)^2+4\mu^2(1-\mu^2)$. Its chord gives the upper bound $2\mu+(1-2\mu)b$. Hence on $[0,\pi]$,

$$
\lambda^2\ge\frac{\mu}{1+(1-\mu)b/\mu}\ge \mu\cos^2(\theta/2),
$$

using $(1-\mu)/\mu\le1/4$ and $\cos^2(\theta/2)\le1-b/4$.

Second, $V$ extends continuously to a subharmonic function on the plane and $V\le h_*$ on the unit circle. On the real slit subharmonicity follows from nonnegativity. On a circular cut the outward radial derivative is the bank value of $B(t^2)$. Both values are positive, with the exterior larger. Indeed at $w=-1$ the exterior branch of $R$ is negative and the interior positive, and $B$ is positive on both sides by continuation along the negative axis from infinity and from zero respectively. The order persists along the arc. Thus the jump in the radial derivative is positive, as required by integration by parts. The cut endpoints are removable for subharmonicity by continuity. Along $t=e^{i\theta}$ for $0<\theta<\arcsin\mu$, one has $\partial_\theta V=-\operatorname{Im}B(t^2)>0$. The sign holds near 1 by the local expansion and cannot change since $(R/(w-1))^2<0$ there. Symmetry gives the circle bound.

## 3. Exact limiting problem

Call a function $y$ admissible at frequency $\tau$ if it is even, entire, real on the real axis, and for some finite $C$ satisfies

$$
|y(z)|\le C e^{\tau|\operatorname{Im}z|},\qquad y(0)=1,\quad y(1)=-1,\quad |y(\sqrt k)|\le1\quad(k=0,1,\ldots).
$$

Let $\tau_*$ be the infimum of admissible frequencies. The cosine at frequency $\pi$ qualifies. We prove

$$
C_*=\frac{4\mu_*}{\tau_*^2}.
$$

**From grids to entire functions.** Take $\mu=\mu_*$ in §2. Suppose $n/d^2\to c>0$ and the real polynomials $q=q_d$ of degrees at most $d$ have uniformly bounded grid values and disk norm at most $C 2^d$ with $C$ independent of $d$. By §1 and subharmonic comparison on the cut plane,

$$
|q(t)|\le C' e^{dV(t)}.
$$

Indeed the boundary bounds hold on the slit and both arcs, and $\log|q|-dV$ is bounded above at infinity, a removable point. The expansion at 1 gives

$$
V(1-2z^2/n)=2\sqrt{\mu_*}\,|\operatorname{Im}z|/\sqrt n+O(n^{-3/2})
$$

uniformly on compact sets, by factoring the square root and choosing the side of the slit. Therefore $q(1-2z^2/n)$ has a locally uniformly convergent subsequence by Montel's theorem. Its limit has growth at frequency $2\sqrt{\mu_*/c}$. Every fixed grid value passes to the limit. The limit is admissible when the two endpoint equations and the grid bounds of §1 hold. This proves the required upper comparison for both budgets once $\tau_*>0$.

**From entire functions to grids.** Fix an admissible $y$ and $0<c<4\mu_*/\tau^2$. We construct witnesses for both budgets for all sufficiently large $d$ at $n=\lfloor cd^2\rfloor$. First arrange uniform strict slack at every sample except 0 and 1 while preserving a strict frequency inequality. Multiply $y$ by

$$
D(z)=\operatorname{sinc}(\delta z)^4(1+(\operatorname{sinc}(\delta)^{-4}-1)z^2),\qquad
\operatorname{sinc}x=\sin(x)/x,
$$

with the continuous value at zero. This adds at most $4\delta$ to the frequency. For small positive $\delta$, $D(0)=D(1)=1$ and $0\le D(x)<1$ for $|x|>1$. Indeed the function $(\sqrt s/\sin\sqrt s)^4$ is strictly convex for $0\le s<\pi^2$ by the positive power series from Euler's sine product. Its secant through $0,\delta^2$ is below it beyond $\delta^2$. For $s=\delta^2x^2\ge\pi^2$ use $D(x)\le(1+s)/s^2$, since $(\operatorname{sinc}(\delta)^{-4}-1)/\delta^2\to2/3$. Thus $D$ tends to zero on the real line. Write $Y=yD$ and $\sigma=\tau+4\delta$.

We give the approximation argument since it supplies the converse to the disk obstruction. With $\mu=\mu_*$, the potential in §2 has a representation

$$
V(t)=v_0+\int\log|t-s|\,d\nu(s)
$$

where $\nu$ is a probability measure on the cuts. Indeed $\nu=\Delta V/(2\pi)$ is positive and supported there. Integrating the outward derivative on a large circle gives mass one from $V=\log|t|+v_0+O(1/|t|)$ and the expansion of its differential. The difference from the log potential is harmonic on the plane by the distributional identity for $\log|t|$, hence constant by its behavior at infinity. Equality holds everywhere by taking shrinking disk means of the subharmonic representatives.

Choose $\sigma\sqrt c/(2\sqrt{\mu_*})<\gamma<\kappa<1$. Put $l=\lfloor\kappa d\rfloor$. Let $W$ be monic of degree $l+1$, with roots on the cuts whose normalized counting measures tend weakly to $\nu$ as $d$ grows. Such measures follow by partitioning the compact support into sets of shrinking diameter and rounding masses with the number of sets $o(l)$. Then

$$
\frac{\log|W|}{l+1}\le V-v_0+o(1)
$$

uniformly on compact sets, with two-sided convergence off the cuts. For the upper estimate truncate the logarithm from below at $-M$. The continuous kernels give uniform convergence on compact sets at fixed $M$, and the limiting integrals decrease uniformly to the continuous potential by Dini's theorem.

The function $Y_d(t)=Y(\sqrt{n(1-t)/2})$ is entire by evenness. On the small fixed ellipse $\Gamma$ parametrized by $\cos(\theta+i\eta)$ and its reflection, $0\le\theta\le\pi$, we have

$$
|Y_d(t)|\le C e^{\gamma d V(t)}.
$$

Indeed the absolute imaginary part of the argument of $Y$ equals $\sqrt n\cos(\theta/2)\sinh(\eta/2)$. Uniformly on the ellipse, $V=\eta\lambda(\theta)+O(\eta^2)$ by the analytic phase in §2, including both endpoints in the angle coordinate. Apply the lower bound on $\lambda$ and choose $\eta>0$ sufficiently small that the estimate holds and the circular cuts are outside.

Integrate counterclockwise to obtain a polynomial of degree at most $l$,

$$
Q_d(t)=\frac{1}{2\pi i}\int_\Gamma Y_d(z)\frac{1-W(t)/W(z)}{z-t}\,dz.
$$

On the slit the term 1 gives $Y_d(t)$, and outside the ellipse it gives zero. The other term has size at most $\exp((l+1)V(t)-\epsilon d)$ on the cuts for some $\epsilon>0$, since $\min_\Gamma V>0$ and $\gamma<\kappa$. Thus $Q_d$ approximates $Y_d$ exponentially well on the slit and is bounded by $C2^l$ on the circular cuts. Replacing it by its real part in the coefficients preserves these bounds by symmetry. A real affine correction setting the values at $1,1-2/n$ exactly costs $O(ne^{-\epsilon d})$ on the disk. Uniform slack ensures all the other grid constraints. Applying the same comparison with $lV$ as above bounds the corrected polynomial on the unit disk by $C'2^l$, using §2.

By Cauchy's inequality its monomial coefficient sum in absolute value is at most $(l+1)C'2^l$. Each $t^j$ is a convex combination of the $P_i$ by induction from the recurrence for $tP_i$. The total Krawtchouk absolute mass is therefore $o(2^d)$. Moreover $F_0$ is the average with binomial weights $2^{-n}\binom nk$, by the character formula. It tends to zero since $Y(\sqrt k)\to0$ and every fixed initial set of layers has vanishing binomial mass. Both budgets follow.

**Individual Fourier coefficients and exact energy.** We prove the converse for $A_d$ as well. This step matters because a list of real level sums need not look like the Fourier spectrum of any sign function. We show exactly which additional requirements can be met here.

Use the corrected polynomial just constructed, of degree $l<d$, and put $H=2^{d-1}$. The endpoint conditions are equivalent to $\sum F_j=1$ and $\sum jF_j=n$. Round $F_j$ for $j\ge2$ to the nearest multiple of $1/H$, retaining zeros above $l$. Set the first two coefficients by these two equations. Denote the rounded coefficients by $f_j$. They are all multiples of $1/H$, with total absolute change $O(d^2/H)$. Since $|P_j(t_k)|\le1$, uniform slack away from the first two layers preserves the grid inequalities. Also $\sum |f_j|=o(H)$. Orthogonality of the level averages gives

$$
\sum_{j=0}^l\frac{f_j^2}{\binom nj}
=\mathbb E\left[\left(\sum_j f_j P_j(t_Z)\right)^2\right]=o(1),
\qquad Z\sim\operatorname{Bin}(n,1/2).
$$

Indeed the sample values approximate $Y(\sqrt k)$ uniformly, the latter tends to zero as $k\to\infty$, and $Z$ tends to infinity in probability.

For each $j\le l$, write $Hf_j=t_j'\binom nj+b_j$ by floor division with $0\le b_j<\binom nj$. Give every $j$-set $S$ integer weight $a_S=t_j'$, adding one on $b_j$ distinct sets. Choose these sets so their vertex degrees differ by at most one. To see existence, minimize the sum of squared degrees. If one vertex exceeds another by at least two, some chosen set containing the first but not the second remains unchosen after exchanging these vertices, by comparing the two lists of sets after deleting the distinguished vertex. Exchanging reduces the sum of squares.

Now permute the coordinates independently at each level. Place vertices with the extra unit of degree consecutively in a common cyclic order, continuing each level where the last one ended. The sums $\sum_{S\ni i}a_S$ then differ by at most one over $i$. They sum to $\sum jHf_j=nH$, so each is exactly $H$. Thus the function with coefficients $a_S/H$ attains $+1$ at the origin and $-1$ at every singleton individually. Its squared norm satisfies

$$
\frac1{H^2}\sum_{j\le l}\left(\frac{(H f_j)^2}{\binom nj}+b_j(1-b_j/\binom nj)\right)
\le \sum_{j\le l}\frac{f_j^2}{\binom nj}+\frac1H\sum_{j\le l}|f_j|=o(1).
$$

Here the first expression is exact by counting the two possible weights. The rounding variance in parentheses is at most $|H f_j|$ for either sign, since it is at most $\min(b_j,\binom nj-b_j)$.

It remains to fill the unused energy without changing any layer mean or singleton. In integer units the deficit $H^2-\sum a_S^2$ is even because $\sum a_S=H$ and $a_S^2\equiv a_S\bmod 2$. It tends to infinity, so is a sum of fours and sixes. Reserve six vertices. For each summand choose a fresh $(d-2)$-set outside the reserved vertices and join it to the successive edges of a cycle of length four or six on the reserved vertices. Assign alternating $+1,-1$ to the resulting $d$-sets. The weights sum to zero and so do the incident weights at each vertex. The sets are distinct across cycles by their different cores. There is room because $\binom{n-6}{d-2}\ge((n-6)/(d-2))^{d-2}\gg4^d$. Level $d$ was empty. These weights give exact norm one after division by $H$. This proves the claimed converse with individual coefficient spacing, exact Parseval and all the singleton equations.

A small example of the arithmetic is included in [test_faces.py](../../checks/boolean-block-sensitivity/tests/test_faces.py). With six bits and $d=4$, give each singleton numerator $-2$ and each triple numerator $1$ in units of $1/8$. The remaining energy in integer units is $20$. Use a four-cycle of weight two and another of weight one on disjoint coefficient slots. The test enumerates the resulting function, verifies every coefficient after extending it by two parity bits, and checks that some values have magnitude greater than one. This illustrates the construction at small size. The asymptotic existence argument is the one above.

The crude universal bound $n\le6d^2/5$ in §1 now forces $\tau_*>0$. Taking the infimum in the two directions proves the existence and formula for all three limits, without assuming that the infimum is attained.

**Agreement with parity.** In fact fix any $0<c<C_*$ and $0<\epsilon<1$ with $c/(1-\epsilon)^2<C_*$. Put $n=\lfloor cd^2\rfloor$ and $r=\lfloor\epsilon d\rfloor$. The construction above works for any sequence of dimensions with the specified limiting ratio strictly below $C_*$, since the ellipse estimate uses a strict margin. Apply it on $n-r$ bits with degree $d-r$, obtaining $g'$. Fix a $d$-set $P$ of coordinates and $R\subset P$ of size $r$. With $\chi$ denoting a Walsh character, set

$$
g(x)=\chi_P(x)+\mathbf 1_{\{x_R=0\}}\big(g'(x_{R^c})-\chi_{P\setminus R}(x)\big).
$$

The indicator is a product of $r$ factors $(1+\chi_{\{i\}})/2$, hence this has degree at most $d$ and the required coefficient spacing. Off the subcube it equals parity, and on it the function is $g'$. Conditioning on the subcube gives exact mean square one. On each layer the conditional mean inside is a layer mean of $g'$ whenever that condition is possible, and outside it is an average of signs. Thus the combined mean remains in $[-1,1]$. Singletons in $R$ flip parity, and all others use $g'$. The exceptional fraction is at most $2^{-r}$, and the squared distance to parity under uniform measure is at most $4\cdot2^{-r}$. For the stated example use $0.48<0.484924(199/200)^2$.

**A numerical lower witness.** Set $T=2.62148$ and $A_j=(j\pi/T)^2$. Take the 25 rational coefficients in the first array of [witness.py](../../checks/boolean-block-sensitivity/verification/witness.py), defining

$$
w(z)=b_0\cos(Tz)+\operatorname{sinc}(Tz)\left(1-b_0+\sum_{j=1}^{24}b_j\frac{z^2}{z^2-A_j}\right).
$$

All poles cancel against sine zeros. The function has the required growth, $w(0)=1$, $w(1)<-1$, and $|w(\sqrt k)|<1$ for $k\ge2$. The verifier encloses the 1,152 samples starting at 1 using rational interval bounds. For $k\ge1152$ apply Cauchy-Schwarz to the cosine and sine coefficients. The squared norm is at most

$$
b_0^2+\frac{\left(1-b_0+\sum_{j=1}^{24}|b_j|/(1-A_j/1152)\right)^2}{1152T^2}<1.
$$

Mixing $w$ with the constant 1 to restore the value $-1$ at 1 proves $\tau_*\le T$, hence $C_*>0.484924$.

## 4. Edges carry extra information

Write $J(w)=\log|w+\sqrt{w^2-1}|$ with the exterior branch, extended by zero on $[-1,1]$. This function is subharmonic on the plane and harmonic off the segment. We have $|w|\le\cosh J(w)$, $J(w)\le\log(2|w|+1)$, and $J(w)=\operatorname{arcosh}|w|$ for real $|w|\ge1$.

**Local spectral lemma.** Let $A$ be the adjacency matrix of a Boolean cube of any dimension, $G$ multiplication by a sign function of degree at most $d$, and $S=(A-GAG)/2$. Thus $S$ keeps exactly the edges that change the sign. For any sequence of Hamming balls of radius $r_d=o(d)$, the norm of the principal submatrix of $S$ on the ball satisfies

$$
\limsup_{d\to\infty}\frac{\|S_{\rm ball}\|}{d}\le\sqrt{\mu_*}.
$$

This local form of spectral sensitivity is useful because the layer constraints below need only finitely many layers at a time. See [6] for the spectral sensitivity framework.

Translate the center to the origin and take real unit vectors $x,y$ supported on the ball. For real $\theta$ the matrix element

$$
\langle x,e^{i\theta A/2}G e^{-i\theta A/2}y\rangle
$$

has absolute value at most one by unitarity. Its imaginary part is $\sin\theta\,R(\cos\theta)$ for a real polynomial $R$ of degree at most $d-1$. To see this, write $A$ as the sum of the commuting bit flips $X_i$. Each Walsh character acts by a product of sign matrices $Z_i$ with diagonal $(1,-1)$. Since $XZ=-ZX$, conjugation sends each such factor to $Z\cos\theta+iXZ\sin\theta$. Only odd numbers $l$ of flips contribute to the imaginary part, and $l>2r_d$ gives a zero matrix element by support. The remaining matrix products are orthogonal. Factoring out one sine and replacing $\sin^2\theta$ by $1-t^2$ gives

$$
\sup_{|t|\le1}|R(t)|\le 2^{d-1}\sum_{1\le l\le 2r_d}\binom dl 2^{(l-1)/2}\le 2^d e^{o(d)}.
$$

Use $\binom dl\le(ed/l)^l$ for the last bound. The disk here is complex.

Take any fixed $\mu\in(\mu_*,0.84]$. The polynomial $Z(t)=1-2(1-t^2)R(t)^2$ is bounded by one on the real segment, and by $4^d e^{o(d)}$ on the unit disk. Therefore $J(Z(t))\le2d V(t)$ for all sufficiently large $d$. Indeed $h(\mu)>\log 2$ gives the comparison on the circular cuts, and the degree at most $2d$ gives removability at infinity. At $t=\cosh u$, $u\downarrow0$, the left side is $2\operatorname{arsinh}(|\sinh u\,R(\cosh u)|)$, while $V(\cosh u)=\sqrt\mu\,u+O(u^3)$. Hence $|R(1)|\le\sqrt\mu\,d$. Differentiation at zero gives $R(1)=\langle x,(AG-GA)y\rangle/2$. Replacing $y$ by $Gy$ gives $S$ between the same test vectors. Let $\mu\downarrow\mu_*$ after taking the limsup. This proves the lemma.

**Limiting edge constraints.** Suppose a sequence of Boolean witnesses satisfies $n/d^2\to c>0$. Write $q_k$ for the layer averages and $p_k$ for the probability of a sign change on a uniform edge going from layer $k$ to layer $k+1$. The endpoints are uniform on the respective layers. We have $p_0=1$ and

$$
|q_k-q_{k+1}|/2\le p_k\le1-|q_k+q_{k+1}|/2.
$$

For a fixed direction, the disagreement indicator on $n-1$ bits equals the square of half the difference between the two restrictions of $g$. Its degree is at most $2d-2$. Averaging these layer polynomials over directions gives $p_k$ because every edge across the layer cut is equally likely. The same coefficient and disk bounds with degree parameter $2d$ apply to $1-2p_k$, by averaging the corresponding sign functions.

Apply §3 to $q_k$ and $1-2p_k$, with degree parameters $d$ and $2d$ and grid sizes $n$ and $n-1$, respectively. The second limiting ratio is $c/4$, doubling the allowed frequency. Pass to a common subsequence and recover $P$ by subtracting the second limit from one and dividing by two. Use the same symbols $q_k,p_k$ for their limits. We obtain even entire $Q,P$, real on the real line, with

$$
Q(\sqrt k)=q_k,\qquad P(\sqrt k)=p_k,\qquad
 |Q(z)|\le C e^{T|\operatorname{Im}z|},\quad |P(z)|\le C e^{2T|\operatorname{Im}z|}.
$$

We may take any $T>2\sqrt{\mu_*/c}$. Put $K=T/2$.

For any finite real vector $(z_0,\ldots,z_r)$ and integer $k\ge0$, the local spectral lemma gives

$$
2\sum_{i=0}^{r-1}z_i z_{i+1}\sqrt{k+i+1}\,p_{k+i}\le K\sum_{i=0}^r z_i^2.
$$

Indeed the matrix between normalized layer indicators at levels $j,j+1$ has entry $\sqrt{(j+1)(n-j)}p_j$ by counting edges. Divide by $\sqrt n$ and pass to the limit, using the ball of radius $k+r$. In particular $0\le p_j\le K/\sqrt{j+1}$. These conclusions hold simultaneously at every fixed index.

We can keep more detail. Fix $\sigma=\pm1$ and put $\sigma_i=(-1)^i\sigma$. In the same test vector keep only vertices with sign $\sigma_i$ at level $j=k+i$, retaining the original normalization by the whole layer. The squared norm contribution is $z_i^2(1+\sigma_i q_j)/2$. The fraction of edges crossing with those signs is $(p_j+\sigma_i(q_j-q_{j+1})/2)/2$, by the two marginal means. This proves

$$
\begin{aligned}
2\sum_{i=0}^{r-1}z_i z_{i+1}\sqrt{k+i+1}
\left(p_{k+i}+\sigma_i(q_{k+i}-q_{k+i+1})/2\right)
\le K\sum_{i=0}^r z_i^2(1+\sigma_i q_{k+i}).
\end{aligned}
$$

No division by the mass of either sign class is needed.

## 5. Sampling and a quantitative separation

**Shifted sampling formula.** Fix $b>0$. Let $Y$ be real on the real axis, even and entire, with $|Y(z)|\le C e^{b|\operatorname{Im}z|}$. Set $a=(\pi/b)^2$, $A_j=aj^2$. Replace the first $m$ positive squared nodes by $0<s_1<\cdots<s_m<A_{m+1}$. Define

$$
F(t)=t\operatorname{sinc}(b\sqrt t)\prod_{i=1}^m\frac{1-t/s_i}{1-t/A_i},\qquad R_\infty=\prod_{i=1}^m s_i/A_i.
$$

The singularities are removable. The zeros are simple and are $0,s_1,\ldots,s_m,A_{m+1},\ldots$. For $u\ge0$,

$$
Y(\sqrt u)=\sum_{F(v)=0} L_v(u)Y(\sqrt v),\qquad L_v(u)=\frac{F(u)}{(u-v)F'(v)},
$$

using the continuous cardinal values at the nodes. Integrate $2zY(z)/((z^2-u)F(z^2))$ on squares of half-side $(l+1/2)\pi/b$. The rational factors tend to nonzero constants and $|\sin(bz)|$ dominates a fixed positive multiple of $e^{b|\operatorname{Im}z|}$ there. The integrand is $O(|z|^{-2})$, sufficient even at equality of frequencies. Each nonzero squared pole contributes twice and the residue at zero has the same factor two from $2z/z^2$. This gives the formula. The tail coefficients are $O(j^{-2})$.

**Real bounds away from the first samples.** We use the Bernstein estimate $\|Y^{(l)}\|_{\mathbb R}\le b^l\|Y\|_{\mathbb R}$. For the even orders needed here, integrate $Y(x+z)/(z^2\sin(b'z))$ on the above squares with $b'>b$. The residue at zero is $Y''(x)/(2b')+b'Y(x)/6$. All the others have absolute sum at most $2b'\|Y\|_{\mathbb R}\sum_{k\ge1} k^{-2}/\pi^2=b'\|Y\|_{\mathbb R}/3$. Let $b'\downarrow b$ and iterate, using Cauchy's estimate for the growth of each derivative. The argument still applies to growth with an extra factor $1+|z|$ when the real norm is finite, by the strict frequency padding. On vertical sides the remaining factor $e^{-(b'-b)|\operatorname{Im} z|}$ has bounded integral, giving $O(1/l)$, and the horizontal sides decay exponentially. Only even orders are used.

Write $T\le2.6664$, $K\le1.46$. The gaps on the real sample grid are at most one, so linear interpolation gives $\|Q\|_{\mathbb R}\le1/(1-T^2/8)$. On a gap beginning at $\sqrt k$ with $k\ge1$ the error is at most $T^2\|Q\|_{\mathbb R}/(32k)$. Consequently

$$
|Q(x)|\le1+2/x^2,\qquad |P(x)|\le3/x\qquad (x\ge40).
$$

The first bound uses $T^2(1600/1599)/(32(1-T^2/8))<2$. For the second inequality, $W(z)=zP(z)$ is bounded on the real axis. Indeed interpolation between the spectral sample bounds gives this using the finite norm of $P''$ and the same shrinking gaps. For fixed $x\ge40$ put $U(z)=W(z)\sin^{24}(\pi z/(2x))$. Its frequency is at most $2T+24\pi/80<6.28$ and its sample values have absolute value at most $K$. Taylor at zero on $[0,\sqrt2]$ bounds $|U|$ by $(6.28\sqrt2)^{24}\|U\|_{\mathbb R}/24!$, a strict fraction of the norm if nonzero. On the other intervals interpolation gives at most $K+6.28^2(\sqrt3-\sqrt2)^2\|U\|_{\mathbb R}/8$. Taking suprema and using symmetry yields $\|U\|_{\mathbb R}\le3$. Now $U(x)=xP(x)$.

We need one more consequence. At every nonnegative grid point $\sqrt k$ the function $U$ is between 0 and $K$. At $x\ge40$ the error of linear interpolation for $U$ is at most $3(6.28)^2/(32\cdot1599)<0.003$. Thus

$$
-e\le xP(x)\le K+e,\qquad e=0.003.
$$

**Edge certificate.** Take $T=2.6544$ and $K=1.3272$. The strict frequency condition holds for $c\ge0.473$ since $T^2\cdot0.473>4\cdot0.8331188$. We describe a certificate of impossibility for the two functions in §4. It uses only nonnegative combinations of the stated constraints, with 50 pointwise rows and 45 tests on alternating sign classes. The exact data are in [edges.json](../../checks/boolean-block-sensitivity/results/edges.json) and the checker is [edges.py](../../checks/boolean-block-sensitivity/verification/edges.py).

Start at zero. Each triple $(k,t,w)$ in the weights list adds $w/10^{10}$ times the expression indexed by $t=0,1,2,3$ in the following order.

$$
p_k+(q_k-q_{k+1})/2,\quad p_k-(q_k-q_{k+1})/2,\quad
 1-p_k-(q_k+q_{k+1})/2,\quad 1-p_k+(q_k+q_{k+1})/2.
$$

Each entry $(k,\sigma,w,z)$ in the cuts list adds $w/10^{22}$ times the right side minus the left side in the alternating sign inequality of §4, using the supplied integer vector $z$. The result is

$$
0\le C+\sum_{k=0}^{1450}u_k q_k+\sum_{k=0}^{1449}v_k p_k.
$$

Use $q_1=-1$ to replace $C$ by $C-u_1-1$ and $u_1$ by $-1$ simultaneously. This leaves the value unchanged.

Use the sampling formula twice. For $Q$ take $b=T$, the 190 positive nodes in the first node list, and subtract $\cos(Tz)$ before interpolating. For $P$ take $b=2T$, the 380 positive nodes in the second list, and interpolate directly. Both node lists consist of distinct positive integers in increasing order. In each formula let $w_k$ denote the corresponding row of coefficients $u_k$ or $v_k$. At any node $s$ the combined coefficient is $d_s=\sum_k w_k L_s(k)$. For the first function add the known $\sum_k u_k\cos(T\sqrt k)$, then bound each shifted contribution by $|d_s|-d_s\cos(T\sqrt s)$. The contribution at zero to the difference is zero. For the second function the contribution at zero is $d_0$, and each shifted contribution is at most $\max(d_s,0)\min(1,K/\sqrt{s+1})$. All these steps give upper bounds.

**Tail accounting.** The following bounds work for either row. Write $N$ for its last index and $A=A_{m+1}>\max(N,s_m,1600)$. Set

$$
M_1=R_\infty\sum_k w_k F(k),\qquad E_1=\frac{R_\infty}{A-N}\sum_k k|w_k F(k)|,
$$

$$
L=2(|M_1|+E_1)\prod_{i=1}^m\left(1+\frac{|s_i-A_i|}{A-s_i}\right).
$$

For each remaining node $X=A_j$,

$$
d_X=\frac{2(-1)^{j+1}}{X}
\prod_{i=1}^m\frac{X-A_i}{X-s_i}\left(R_\infty\sum_k\frac{w_k F(k)}{1-k/X}\right).
$$

This follows by differentiating $F$ at $X$. The parenthesis differs from $M_1$ by at most $E_1$. Thus $|d_X|\le L/X$.

The verifier checks $M_1+E_1<0$ for the first row. The sign of $d_X$ therefore agrees with $\cos(T\sqrt X)=(-1)^j$, so only the overshoot contributes to an upper bound. The sum costs at most $2L/(3a^2(m+1/2)^3)$. For the second row $M_1-E_1>0$, so the signs alternate. One parity costs at most $L(K+e)/(a^{3/2} j^3)$ per term, the other at most $Le/(a^{3/2} j^3)$. The total is at most $L(K+2e)/(4a^{3/2}m^2)$. In both cases use convexity to dominate a sum by integrating over centered intervals, of length one for the full sequence and two for a single parity, dividing by the interval length.

In units of $10^{-9}$, the finite part including $C$ is at most $-231282$. The two tails cost at most 31 and 118381 respectively. Thus the nonnegative combination is strictly negative. These integers are rounded outwards separately. The verifier retains tighter bounds. This proves the intermediate bound $\limsup B_d/d^2<0.473$. We next improve it using additional information on squares.

## 5A. A stronger bound from squares

Edges tell us how often the sign changes. They leave open how often two changing edges meet. We retain this information by sampling a square of the cube. All the quantities below are limits along one subsequence, with the usual diagonal extraction over the countably many fixed layers.

**Square laws.** Choose a uniform vertex of layer $k$ and two distinct zero coordinates uniformly in random order. Flipping them in the two possible orders gives a square. Let $a,d$ be the signs at the bottom and top, and let $b$ be the average of the two middle signs. There are twelve possibilities in $\{\pm1\}\times\{-1,0,1\}\times\{\pm1\}$. Write $\mathbb E_k$ for expectation under this law. With the middle vertex chosen by the random order, each consecutive edge is uniform on its layer cut. Thus

$$
\mathbb E_k\left(a,b,d,\frac{1-ab}{2},\frac{1-bd}{2},
  \frac{\mathbf 1_{b=0}}2,\mathbf 1_{a\ne d}\right)
=(q_k,q_{k+1},q_{k+2},p_k,p_{k+1},B_k,r_k),
$$

where the last two entries define new sequences. When the middle signs differ, exactly one disagrees with the bottom. A path between different endpoints must use a changing edge. Consequently

$$
0\le B_k\le\min(1/2,p_k),\qquad 0\le r_k\le\min(1,p_k+p_{k+1}).
$$

For fixed directions each pairwise product, of the middle signs or of the endpoints, has degree at most twice the degree bound on the $n-2$ free bits. Averaging over directions gives the layer profiles $1-4B_k$ and $1-2r_k$. Apply §3 as in §4 with $(n-2)/(2d)^2\to c/4$. Thus $B_k,r_k$ are samples at $\sqrt k$ of even entire functions of frequency at most $2T$. This applies to the averages because the disk and grid bounds hold uniformly before averaging. We use §5 for each of $P$, the function for $B$, and half the function for $r$. Each has samples in $[0,K/\sqrt{k+1}]$.

**Second moments.** At a uniform vertex of layer $j$ let $D,U$ be the fractions of its downward and upward edges that change sign, with $D=0$ at the origin. Write $\mathbf 1_s$ for the indicator of sign $s\in\{\pm1\}$ there. Define

$$
m_j^s=\frac{1+s q_j}2,\qquad
u_j^s=\frac{p_j}2+\frac{s(q_j-q_{j+1})}4,\qquad v_j^s=u_j^{-s}.
$$

These are respectively the mass of sign $s$ and the probabilities of a changing edge across cut $j$ with bottom or top sign $s$. In particular the first moments of $\mathbf 1_s D,\mathbf 1_s U$ at layer $j$ are $v_{j-1}^s,u_j^s$, with $v_{-1}^s=0$. Define

$$
\begin{aligned}
L_j^s&=j\,\mathbb E[\mathbf 1_s D^2]
 =v_{j-1}^s+(j-1)\Pr_{j-2}(d=s,b=-s),\\
H_j^s&=(j+1)\mathbb E[\mathbf 1_s U^2]
 =(j+1)\Pr_j(a=s,b=-s),\\
X_j^s&=\sqrt{j(j+1)}\,\mathbb E[\mathbf 1_s DU]
 =\sqrt{j(j+1)}\,\mathbb E_{j-1}\left[\mathbf 1_{a=d=-s}\frac{1+sb}2\right].
\end{aligned}
$$

Take $L_0^s=X_0^s=H_{-1}^s=0$ and omit the probability term in $L_1^s$. For $L_j^s$, two downward neighbors chosen independently coincide with probability $1/j$. Distinct choices give the square viewed from its top. For $H_j^s$ the coincidence probability $1/(n-j)$ tends to zero. For $X_j^s$ a uniform monotone two-step path has a uniform middle vertex. Given that vertex the lower and upper choices are independent and uniform. The fraction of the two possible middle vertices of sign $s$ is $(1+sb)/2$.

For every real triple $(x,y,z)$ the following expression is nonnegative, by expanding the mean of $\mathbf 1_s(x+y\sqrt j D+z\sqrt{j+1}U)^2$.

$$
x^2m_j^s+2xy\sqrt j\,v_{j-1}^s+2xz\sqrt{j+1}\,u_j^s
+y^2L_j^s+2yzX_j^s+z^2H_j^s.
$$

**Applying the adjacency operator.** Let $z_i$ be a finitely supported real sequence, zero at negative indices. Put amplitude $z_i/\sqrt{\binom ni}$ on each vertex of sign $-s$ at level $i$ and zero elsewhere. Apply $S/\sqrt n$ in the ball through one layer beyond the support. The output vanishes off sign $s$. At layer $j$ of sign $s$, after multiplying by $\sqrt{\binom nj}$ it is

$$
\sqrt{j(n-j+1)/n}\,D z_{j-1}+\sqrt{(j+1)(n-j)/n}\,U z_{j+1}.
$$

Square, sum over layers and pass to the limit. The input squared norm tends to $\sum_i z_i^2m_i^{-s}$. By the local spectral lemma,

$$
K^2\sum_i z_i^2 m_i^{-s}
-\sum_i z_i^2(H_{i-1}^s+L_{i+1}^s)
-2\sum_i z_i z_{i+2} X_{i+1}^s\ \ge\ 0 .
$$

This retains variation within sign classes. The output need not be constant on such a class.

**Certificate.** For $c\ge 0.46875$ take $T=2.6664$ and $K=1.3332$. We have $T^2\cdot 0.46875>4\cdot0.8331188$. The input [faces.json](../../checks/boolean-block-sensitivity/results/faces.json) and checker [faces.py](../../checks/boolean-block-sensitivity/verification/faces.py) use $N=680$. All multipliers and vector entries in the following lists are integers divided by $10^{14}$. Indices, signs and row types are unscaled.

* Each of the 2713 entries in **weights** adds a positive multiple of a pointwise inequality from §5. Types 0 and 1 appear in the reverse order here, with the minus sign first. Types 2 and 3 are unchanged.
* In **box**, indices $0$ through $N$ denote $q_i$, followed by $p_0$ through $p_{N-1}$. A positive multiplier uses the slack above the lower endpoint for sign $+1$ and the slack below the upper endpoint for sign $-1$. The intervals are $[-1,1]$ and $[0,1]$ respectively.
* The 628 entries $(k,s,z)$ in **ray** use the signed inequality at the end of §4, right side minus left side, starting at layer $k$ with sign $s$.
* The 1723 entries $(k,s,z)$ in **squared** use the last displayed inequality with output sign $s$, placing successive entries at $k,k+2,\ldots$, zero elsewhere.
* The 2877 entries $(j,s,(x,y,z))$ in **gram** use the preceding mean-square inequality at layer $j$.
* The seven arrays in **eq** multiply the seven moment identities in order, left side minus right side, at $k=0,\ldots,N-2$. These multipliers may have either sign.

For each $k$ replace the expectation of the combined function of $(a,b,d)$ by its maximum over the twelve states. This only increases the expression. As in §5 adjust the coefficient of $q_1$ to $-1$ using its known value. We now have a nonnegative affine expression in four rows of samples.

Apply the sampling formula with the 86 positive integer nodes in the first list for $Q$ and the 172 nodes in the second for the other three rows. Use the same cosine subtraction for $Q$, the known value $p_0=1$, and the sample intervals above for $B,r$, including at zero. For the latter two rows the upper endpoints at $k$ are $\min(1/2,K/\sqrt{k+1})$ and $\min(1,2K/\sqrt{k+1})$. For every row use its own $M_1,E_1,L$ from §5. We again check $M_1+E_1<0$ for the first row. For each other row with $|M_1|>E_1$ the parity estimate in §5 applies with either starting sign. Otherwise charge both parities at the larger rate, replacing $K+2e$ by $2(K+e)$. Double the resulting bound for $r$, since the normalized function has samples $r_k/2$.

In units of $10^{-9}$ the finite expression is at most $-2339355$. The four tail costs are at most $423$, $90826$, $33327$ and $385827$ in order. Even rounded separately outwards these give a strictly negative upper bound. This contradicts nonnegativity. Any limsup at least $0.46875$ supplies a sequence as in §4 by the boundedness in §1. This proves the Boolean assertion of Theorem 1.

## 6. Explicit upper bounds on finite grids

We now prove Theorem 2. This also supplies the remaining upper bound on $C_*$ by the equality of limits in §3. Only the first coefficient budget is needed. Fix $c,d$ and take $n=\lceil cd^2\rceil$, the first forbidden integer. By restriction it is enough to exclude this one grid size.

**Degrees 33 through 309.** For $c=0.49$ the two integer witness files [weights.jsonl](../../checks/boolean-block-sensitivity/results/weights.jsonl) and [bridge-weights.jsonl](../../checks/boolean-block-sensitivity/results/bridge-weights.jsonl) give weights satisfying

$$
w_0-w_1-\sum_{k\ge2}|w_k|>
2^{d-1}\max_{0\le j\le d}\left|\sum_k w_k P_j(t_k)\right|.
$$

The left side is a lower bound for $\sum_k w_k q(t_k)$ and the right side an upper bound. Unlisted weights vanish. The [verifier](../../checks/boolean-block-sensitivity/verification/uniform.py) expands $(1-v)^k(1+v)^{n-k}$ as $\sum_i\binom{k}{i}(-2v)^i(1+v)^{n-i}$, and checks all 47,644 comparisons by integer arithmetic.

**Parameters for the analytic bounds.** Use the following rows for all $d\ge D$, with $N=cD^2$. Here $h$ denotes the chosen strip height, $M$ bounds the interval norm, $M_s$ bounds $\sqrt M$, $K_h$ bounds $\coth h$ and $l_N$ bounds $\log N$.

$$
\begin{array}{c|r|c|c|c|c|c|c|r}
c&D&\mu&h&M&M_s&K_h&l_N&m\\ \hline
0.49&310&0.84&0.699&3.27&1.81&1.66&10.77&5\\
0.486&3000&0.834&0.693&3.47&1.87&1.68&16&5\\
0.485&25000&0.83322&0.693&3.47&1.87&1.68&21&16\\
0.48492499&10^8&0.8331188&0.693&3.47&1.87&1.68&37&72
\end{array}
$$

In each case the arc height $h_*=h(\mu)$ (the integral in §2) is greater than $h$, $D(h_*-\log 2)>1/c+0.001$, and $M(1-1/(6c^2))>1$. Thus §1 gives the asserted interval bound. All numerical comparisons in §§6–7 are made in [bounds.py](../../checks/boolean-block-sensitivity/verification/bounds.py).

**Analytic continuation of the inverse phase.** We use the phase from §2.

The inverse $p$ is analytic throughout $|\operatorname{Im}r|<h_*$. Here are details of the extension. Start with the inverse germ just above the real $r$-axis. Along continuation in $0<\operatorname{Im}r<h_*$ it satisfies $\operatorname{Im}r=V(p(r))$. A compact path in this open strip stays between heights $\epsilon$ and $h_*-\epsilon$, so its lift stays in a compact subset of the cut plane away from both boundary levels and infinity. The differential is nonzero there. There is a uniform positive radius for local inverse elements on that compact set, by a finite covering with inverse charts on slightly larger neighborhoods. Choices of primitive differ only by translations. Hence the germ continues all along the path. The monodromy theorem on the simply connected strip gives a single inverse. Uniqueness in overlapping real-axis neighborhoods identifies it with the real periodic parametrization everywhere. Reflection gives the lower strip. Only the strict substrip through height $h$ will be used.

**Control on horizontal lines.** Recall $J$ from §4. $J(t)\ge V(t)$ by harmonic comparison. Indeed on a circular cut $|\sin(\arg t)|\ge\mu$, giving $J(t)=\operatorname{arsinh}\sqrt{|\sin(\arg t)|}$.
Here $\cosh J(t)=(|t-1|+|t+1|)/2$. The circular value exceeds $0.76$ since $\sinh^2(0.76)<\mu$, whereas the integral in §2 gives

$$
h_*\le\frac{\mu\pi}{4}\sqrt{\frac{2}{1+\sqrt{1-\mu^2}}}<0.76.
$$

This proves the comparison on all boundaries, and the difference is bounded at infinity, a removable point.

Let $Q(\theta)=q(\cos\theta)$, $W(\theta)=J(Q(\theta))$. Let $P(t)$ be the harmonic extension of $W$ by the disk Poisson kernel at $v=(t+\sqrt{t^2-1})^{-1}$. Its boundary values on the two banks of the real slit agree by evenness. We claim

$$
J(q(t))\le dV(t)+P(t).
$$

On the real slit we have equality. On the circular cuts, §1 gives

$$
J(q(t))\le\log(2|q(t)|+1)\le d\log2+1/c+\log(1+2^{-d})<dh_*.
$$

The difference of the left and right sides of the claim is subharmonic and bounded above near infinity since $\deg q\le d$. Apply removability and the maximum principle.

We need a bound on $P$ when $V(t)=h$. The trigonometric Bernstein inequality gives $\|Q''\|_\infty\le d^2 M$. This follows from §5 since $Q$ is a trigonometric polynomial of degree at most $d$.

Put $\theta_k=2\arcsin\sqrt{k/n}$ and $\Delta_k=\theta_{k+1}-\theta_k$. Linear interpolation in $\theta$ gives on each interval

$$
|Q|\le1+Md^2\Delta_k^2/8,\qquad W\le\sqrt M\,d\Delta_k/2,
$$

using $\cosh x\ge1+x^2/2$ and real values of $Q$. Extend this envelope evenly and periodically. It is $\pi$-periodic since $\Delta_k=\Delta_{n-1-k}$. Its mean is $\sqrt M\,d\sum\Delta_k^2/(2\pi)$. Integrating $1/\sqrt{x(n-x)}$ gives $\Delta_0\le 2/\sqrt{n-1}$, and for $1\le k\le n-2$ gives $\Delta_k\le1/\sqrt{k(n-k-1)}$. Hence

$$
\sum_k\Delta_k^2\le\frac{8+2\sum_{k=1}^{n-2}1/k}{n-1}\le\frac{10+2\log(n-2)}{n-1}.
$$

Pair opposite angles in the Poisson integral of the envelope. Their average kernel is bounded by $(1+|v|^2)/(1-|v|^2)$, from the even Fourier modes. Since $|v|=e^{-J(t)}\le e^{-h}$, this is at most $\coth h\le K_h$. Thus

$$
P(t)\le\frac{K_h M_s d}{2\pi}\frac{10+2\log(cd^2)}{cd^2-1}\le P_*=
\frac{K_h M_s D(10+2l_N)}{2\pi(N-1)}<0.101.
$$

The first expression decreases for $d\ge D$ by differentiation. The logarithm is bounded by the table only after evaluating at $D$.

## 7. A finite strip interpolation inequality

Set $T=2\sqrt{\mu/c}$, $H=hd/T>82$ and $Y(z)=q(p(Tz/d))$.
This is even, real on the real axis, periodic and analytic on a neighborhood of the closed strip of half-height $H$. There $Y$ is bounded by periodicity. On the real line $|Y|\le M$, and on the two horizontal edges §6 gives

$$
|Y|\le \cosh(TH+P_*).
$$

Set $s(k)=(d r(\theta_k)/T)^2$, writing $r(\theta)$ for the real phase at $t=\cos\theta$. Set $u=s(1)$, and let $s_1,\ldots,s_m$ be the values of $s(k)$ using the first $m$ entries of the list NODES in [bounds.py](../../checks/boolean-block-sensitivity/verification/bounds.py). The list starts at $2,6,13,23,36$ and ends at 7445. Thus $Y(0)=1$, $Y(\sqrt u)=-1$ and $|Y(\sqrt{s_i})|\le1$. For these locations,

$$
k(1-1/N)\le s(k)\le k(1+k/(2N)).
$$

For the upper bound integrate $\lambda\le\sqrt\mu$ and use $(\arcsin x/x)^2\le(1+0.17x^2)^2\le1+x^2/2$ when $x^2\le0.001$, obtained by integrating $(1-x^2)^{-1/2}\le1+0.51x^2$. For the lower bound integrate $\lambda\ge\sqrt\mu\cos(\theta/2)$ from §2 to give $s(k)\ge kcd^2/n\ge k(1-1/N)$.

Use $a,A_j,F,R_\infty$ from §5 at frequency $T$ with these shifted nodes. The sample intervals certify $0<u<s_1<\cdots<s_m<A_{m+1}$ and $u<A_1$. Put

$$
G(z)=\left(\frac{\beta z}{\sinh(\beta z)}\right)^2,\quad \beta=\frac{\pi}{2H}.
$$

The even function $G$ is analytic through the strip, $G(0)=1$, and decreases on the positive axis. Write $G_u=G(\sqrt u)>0.9998$ since $\beta^2 u<0.0004$ and $\sinh x/x\le(1-x^2/6)^{-1}$ for $0\le x<\sqrt6$ by the series.

For a zero $v$ put $L(v)=f/((u-v)F'(v))$ with $f=F(u)>0$. For $y=Y$ or $y(z)=\cos(Tz)$ the residue formula gives

$$
y(\sqrt u)=\sum_{F(v)=0} L(v)\frac{G(\sqrt v)}{G_u}y(\sqrt v)+E_y,\qquad
E_y=\frac{f}{4\pi i G_u}\int_{\partial\mathrm{strip}}\frac{2zG(z)y(z)}{(z^2-u)F(z^2)}\,dz.
$$

Orient the top edge right to left. Use vertical sides at $\pm(l+1/2)\pi/T$, where $|\sin(Tz)|\ge1$. Their integrals vanish in the limit by the exponential decay of $G$. The two poles over $u$ have residue $G_u y(\sqrt u)/f$ each. The two poles over a positive zero $v$ have residue $G(\sqrt v)y(\sqrt v)/((v-u)F'(v))$ each. At $z=0$ the residue includes a factor two from $2z/z^2$. The estimates below also give absolute convergence.

Subtract the formula for $Y$ from that for cosine. The zero terms at the origin cancel. At the $j$th positive zero the sign of $L$ is $(-1)^{j+1}$. At $A_j$ the cosine equals $(-1)^j$, so a positive contribution is possible only from overshoot of $Y$. Since $G(\sqrt{s_i})\le G_u$, we get

$$
\begin{aligned}
D_0&=1+\cos(T\sqrt u)-\sum_{i=1}^m|L(s_i)|(1-(-1)^i\cos(T\sqrt{s_i}))\\
&\le \sum_{j>m}|L(A_j)|\frac{G(\sqrt{A_j})}{G_u}(|Y(\sqrt{A_j})|-1)_+
+E_{\cos}-E_Y.
\end{aligned}
$$

Here $x_+=\max(x,0)$ and $E_{\cos}$ means the error for $\cos(Tz)$.

For evaluating $D_0$ let $y_i=T\sqrt{s_i}$ and $\delta_i<1$ bound $|y_i-i\pi|$. We use

$$
|F'(s_i)|\ge
\frac{\operatorname{sinc}(\delta_i)(i\pi)^2}{y_i(i\pi+y_i)}
\prod_{\ell\ne i}\left|\frac{1-s_i/s_\ell}{1-s_i/A_\ell}\right|.
$$

This follows by cancellation and decreasing sinc. Use $1-\cos\delta_i$ to bound the corresponding cosine loss. At the unshifted nodes, writing $b=(m+1)^2$, the original derivative is $(-1)^j/2$, so

$$
j^2|L(A_j)|\le L_*=\frac{2 f R_\infty}{a-u/b}
\prod_{i=1}^m\left(1+\frac{|s_i-A_i|}{ba-s_i}\right).
$$

**Overshoot at the remaining real samples.** Take $z=\sqrt{A_j}$, $j>m$. First suppose $r=Tz/d\le2$. The real phase is attained before $\theta=\pi$ since $\lambda\ge\mu$. Take its inverse angle $\theta$, so $r/\sqrt\mu\le\theta\le r/\mu$. Write $k=n\sin^2(\theta/2)$ and $l=\lfloor k\rfloor$. Then

$$
\frac{k(n-k)}n=\frac{n\sin^2\theta}{4}\ge z^2\operatorname{sinc}^2\theta,\qquad
\frac{l(n-l-1)}n\ge\frac{k(n-k)}n-1.
$$

The second inequality follows from $l\ge k-1$ and $n-l-1\ge n-k-1$ when both lower bounds are nonnegative, and is immediate otherwise.

* If $z\le d/5$, then $\theta\le T/(5\mu)$, so $\operatorname{sinc}\theta>0.93$. As $z^2\ge ba$, we have $l(n-l-1)/n>0.84 z^2$.
* Otherwise $\theta\le2/\mu<\pi$ gives $\operatorname{sinc}\theta>0.28$. As $z>d/5\ge62$, we have $l(n-l-1)/n>0.078 z^2$.

In both cases $1\le l\le n-2$. Apply §6 on the interval with index $l$. The overshoot is at most $Md^2/(8l(n-l-1))$, bounded respectively by $1.07/z^2$ and $12/z^2$.

For $r>2$ we have $\beta z>\pi/h>4.49$ and $G(z)<0.011$ by monotonicity. Use $M-1$ on overshoot. Let $j_2$ and $j_3$ be the first integers strictly larger than $D/(5\sqrt a)$ and $2D/\pi$ respectively. The checker uses lower bounds on these thresholds. Using $G(z)/G_u\le1$ in the first two cases and extending all positive sums gives an upper bound on the real loss of

$$
E_{\rm real}=L_*\left(\frac{1.07}{3a(m+1/2)^3}+\frac{12}{3a(j_2-1/2)^3}+
\frac{(M-1)0.011}{0.9998(j_3-1/2)}\right).
$$

**Horizontal edges.** Write $z=x+iH$ and

$$
B_0(z)=\frac{z^2}{z^2-u}\prod_{i=1}^m\frac{z^2-A_i}{z^2-s_i}.
$$

Then

$$
|B_0-1|\le\left(1+\frac{u}{H^2-u}\right)
\prod_{i=1}^m\left(1+\frac{|s_i-A_i|}{H^2-s_i}\right)-1=:\delta<0.001.
$$

Indeed expand the product after writing each factor as one plus an error, and use $|z|\ge H$.

On this line $\sinh(\beta z)=i\cosh(\beta x)$, so the integrand above is

$$
-2T R_\infty\beta^2\operatorname{sech}^2(\beta x)\, B_0(z)y(z)/\sin(Tz).
$$

The bottom integrand is its conjugate, traversed in the positive $x$ direction. Subtracting the top integrand gives

$$
E_y=\frac{Tf R_\infty}{\pi G_u}\int_{\mathbb R}
\beta^2\operatorname{sech}^2(\beta x)\operatorname{Im}\left(\frac{B_0(z)y(z)}{\sin(Tz)}\right)\,dx.
$$

Keep the sign of the cosine contribution. With $\epsilon=10^{-6}>e^{-2TH}$,

$$
\left|\frac{Y(z)}{\sin(Tz)}\right|
\le\frac{\cosh(TH+P_*)}{\sinh(TH)}
\le\frac{e^{P_*}+\epsilon}{1-\epsilon},\qquad
|\cot(Tz)+i|\le\frac{2\epsilon}{1-\epsilon}.
$$

The second estimate follows by writing cotangent in terms of $e^{2iTz}$. Thus $\operatorname{Im}(B_0\cot(Tz))\le -1+\delta+(1+\delta)2\epsilon/(1-\epsilon)$. The integral of the weight $\beta^2\operatorname{sech}^2(\beta x)$ is $2\beta=\pi/H$. It follows that

$$
E_{\cos}-E_Y\le E_{\rm edge}=\frac{TfR_\infty}{H G_u}
\left[(1+\delta)\frac{e^{P_*}+\epsilon}{1-\epsilon}
-1+\delta+(1+\delta)\frac{2\epsilon}{1-\epsilon}\right].
$$

The rational checker uses the lower bound $hD/T$ for $H$ and $0.9998$ for $G_u$. Since the bracket increases with $\delta$ and $P_*$ and the upper bound on $\delta$ decreases with $H$, this is valid throughout each range.

In units of $10^{-9}$ the following bounds suffice. The entries are rounded down separately, including the signed costs.

$$
\begin{array}{r|r|r|r}
 D&D_0&-E_{\rm edge}&-E_{\rm real}\\ \hline
 310&3482229&-1522428&-1084419\\
 3000&1918634&-22054&-1003731\\
 25000&57525&-398&-37893\\
 10^8&1439&-1&-427
\end{array}
$$

Every row gives $D_0>E_{\rm edge}+E_{\rm real}$, a contradiction. This proves Theorem 2 and completes Theorem 1.

## 8. Arithmetic and scope of verification

**Arc heights.** The checker uses the composite midpoint rule on 65,536 equal subintervals with error at most $200/(24\cdot65536^2)$. Here is a bound for the second derivative of the integrand. Write $a=\mu/(1+x^2)$, $v=2xa$, $b=1-v^2$, $s=\sqrt b$ and $f(s)=\sqrt{2/(1+s)}$. On $[0,1]$ for the parameters in §2 one has $|a'|\le2$, $|a''|\le 10$, $|v|\le0.84$, $|v'|\le2$ and $|v''|\le24$ by differentiation, using $v'=2\mu(1-x^2)/(1+x^2)^2$. Thus $b>1/4$, $|b'|\le4$, $|b''|\le56$, $|s'|\le4$, $|s''|\le88$. Since $f\le2$, $|f'|\le1$ and $|f''|\le2$, the product $a f(s)$ has second derivative bounded by $20+16+120<200$. Square roots and divisions in the sums are rounded outwards.

**Discrete checks.** All numerical proof checks use only Python integers and rational arithmetic. The checkers for §§5–5A represent an interval by two integers in units of $10^{-40}$. They enclose $\pi$ by Machin's formula and alternating series, square roots by integer square roots and sine and cosine after reduction modulo $\pi$ by degree-48 Taylor polynomials on $[-2,2]$, with error at most $2^{49}/49!$. The lower witness uses a separate interval calculation with scale $10^{20}$ and degree 22. For §7 the checker uses 18 terms of the sine and cosine series at arguments up to 3 with the first omitted term bounding the error, and bounds the exponential remainder starting at term 60 by a geometric series with ratio $x/61$. Linear programming helped find weights. The validity tests consume the frozen numbers and do not call a solver.

The proofs of compactness, interpolation, the local spectral lemma and the passage to the limit are mathematical arguments. The programs certify the numerical inequalities. External review and formal verification remain open. AI agents helped derive the argument, write the code and perform internal checks under human direction. The stability or uniqueness of extremizers and the correct exponent for Boolean functions remain open here.

## Verification guide

The two bounds in Theorem 1 answer different questions. To check the Boolean bound alone, read the forward direction of §3, the local spectral lemma and the estimates and square certificate in §§4–5A. It requires the upper estimate on $\mu_*$ from §8. The construction of interpolants in §3 is needed to show that including joint information on edges and squares makes a provable difference.

The following list identifies which calculations could affect each conclusion. Run the accompanying replay script from the archive root for all of them.

* **Boolean limsup.** The files [faces.py](../../checks/boolean-block-sensitivity/verification/faces.py) and [cardinal.py](../../checks/boolean-block-sensitivity/verification/cardinal.py) verify the square certificate including four infinite tails. The smaller [edge check](../../checks/boolean-block-sensitivity/verification/edges.py) handles the intermediate 0.473 bound with 95 inequalities. The relaxation lower witness is independent of them.
* **Relaxation lower bound.** The file [witness.py](../../checks/boolean-block-sensitivity/verification/witness.py) checks one entire function. The lower estimate on $\mu_*$ and the conversion from frequency to the coefficient of $d^2$ are checked in [bounds.py](../../checks/boolean-block-sensitivity/verification/bounds.py).
* **Relaxation upper bound.** Only the last parameter row of §§6–7 is needed here. It is included in [bounds.py](../../checks/boolean-block-sensitivity/verification/bounds.py).
* **Earlier degrees.** The first three analytic rows and the finite [integer checks](../../checks/boolean-block-sensitivity/verification/uniform.py) supply the remaining coverage. They are independent of the claim about a strict asymptotic separation.

## References

[1] L. Eriksson, [The 2^d-Granular Parseval Theorem, Sparse (d+1)-Node Lagrange-Farkas Duality, and Block-Sensitivity Bounds Below (1/2)d^2 for Degree-d Boolean Functions](https://airr.science/papers/ARR-2026-783NR17VBE9XSVWM/versions/v1/), preprint, 2026.

[2] L. Eriksson, [Certified 2^d-Granular Parseval Extensions Below 0.49 d^2](https://airr.science/papers/ARR-2026-71ER3EDMGM85YA7R/), preprint, 2026.

[3] L. Eriksson, [Exact Sharp Constants for the Disk-Constrained Markov and Bernstein Inequalities](https://airr.science/papers/ARR-2026-4KENW8PVT48HYA69/), preprint, 2026.

[4] L. Eriksson, [Breaking the 1/2 Threshold for Boolean Block Sensitivity versus Polynomial Degree](https://airr.science/papers/ARR-2026-108H82307J8WMRKW/), preprint, 2026.

[5] A. Shadrin, [Twelve Proofs of the Markov Inequality](https://www.damtp.cam.ac.uk/user/na/people/Alexei/papers/markov.pdf), background on the classical Markov brothers' inequality.

[6] S. Aaronson, S. Ben-David, R. Kothari and A. Tal, [Quantum Implications of Huang's Sensitivity Theorem](https://arxiv.org/abs/2004.13231), arXiv:2004.13231.

[7] R. Beals, H. Buhrman, R. Cleve, M. Mosca and R. de Wolf, [Quantum Lower Bounds by Polynomials](https://arxiv.org/abs/quant-ph/9802049), arXiv:quant-ph/9802049.

[8] C. Zalka, [Grover's quantum searching algorithm is optimal](https://arxiv.org/abs/quant-ph/9711070), arXiv:quant-ph/9711070.

[9] N. Nisan and M. Szegedy, [On the degree of Boolean functions as real polynomials](https://doi.org/10.1007/BF01263419), Computational Complexity 4 (1994), 301–313.

[10] H. Hatami, [Analysis of Boolean Functions](https://cs.mcgill.ca/~hatami/Boolean_function_analysis.pdf), lecture notes, §6.2.
