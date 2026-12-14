# The exact largest rise throughout the near-fair band

Assume the sign analysis and notation in the [peak proof](rise.md) and [counting supplement](levels.md). Write M=2^n, K=floor(n/2)−1 and consider all biases p in the band

    0 < 1−2p ≤ 4(1+4/M)/(nM).

For **every n≥64**, the largest value of F_n(q)−F_n(p) over **any** two tie-free biases p<q in this entire band is exactly U(n,K). The maximizing pair can be the explicit a,b for k=K. The central profile therefore yields an asymptotic equivalent u·2^n√(2/(πn)). No assertion here bounds rises outside the band.

## No unaccounted switches

Throughout the band x≤5/(nM), so the small-gap classification of the main proof applies. Taking z=σx, its estimates give

    |D(z) − (d − σ 2^{l+1} h x)| < 1/n

for 0<|d|≤40. Indeed the correction is at most 2^{l+1}hx·4nx + 10^4 x. If l<n the linear term has magnitude at most 4(1−2/n)(1+4/M). If l=n it is at most 8(1−1/n)(1+4/M), and falls below 4−1/n when h<n/2. Thus only l=n, |d|=4, σ=sign(d), and h≥ceil(n/2) matter. Their compositions are 0≤k≤K. The strict derivative test from the main proof holds on the whole band. Extending the same windows to k=0,...,4 still brackets each possible switch, since at the two endpoints (4k+17)x<16/M and the same Taylor error bound holds. No order of the switches within these extra windows is needed. The disjoint windows occur in order of decreasing k as p increases.

This already permits much wider spacing. For 5≤k<K, replace a_k by c_{k+1} and keep b_k. No intervening switches occur from c_{k+1} to a_k. The rise is still exactly U(n,k), across the distance

    b_k−c_{k+1} = (1−4H/M)/(M H(H−1)),   H=n−1−k,

asymptotic to 4/(n²2^n) centrally. This is a separation between witness biases, not a bound on the width of the peak plateau.

## Every full window for k≥5 has nonpositive net change

Fix 5≤k≤K, and write A=binom(n−4,k−2). We prove

    A/2 ≤ U(n,k) ≤ A ≤ V(n,k).

All counts below fix k zeros in a binary word of length n. Use the same G as the counting supplement. In a uniformly random string with a fixed number of zeros, any chosen free positions are exchangeable. In particular the chance that the first unequal pair in a prescribed list of disjoint consecutive pairs is 01 is at most 1/2, by swapping the two entries of that pair. This also holds conditional on a prescribed bit outside the pairs.

Both U=G(n,0,2,k) and G(n,1,1,k) start with A unrestricted possibilities, fixing respectively the ends 1...100 or 01...10. The probability of a nonpure border of length 3 is at most 1/4: it forces two additional zeros among m=n−4 free positions with R=k−2≤m/2 zeros. For a shortest nonpure border of length j=4+q, the two copies force q pairs of equal free bits and two each of additional zeros and ones. The only possible overlap is by one zero for G(n,1,1,k), in which case they force q equal pairs, one zero and two ones. This follows by writing the repeated block as 1...100 or 01...10 with q unspecified internal bits. A longer overlap would itself force a shorter nonpure border.

By exchangeability, for each q these constraints have the same probability as requiring a first free one, then q equal pairs, then the pair 01, then a further zero unless there is overlap. This is an upper bound for the shortest-border event. With the new arrangement the events over q are disjoint because they specify the first unequal pair after position one. Summing costs at most (1−R/m)/2. The length-three cost is at most (R/m)², so the combined cost is at most 1/2 because R/m≤1/2. Hence U and G(n,1,1,k) are both at least A/2.

For G(n,1,0,k) the fixed ends are 01...1 with B=binom(n−3,k−1) unrestricted possibilities and free zero fraction α=(k−1)/(n−3)≤1/2. A length-two border costs α. A shortest border of length 3+q has no overlap, and forces q equal pairs, another zero and two ones. Rearrange these as a first free one, q equal pairs, then 01. The sum costs at most (1−α)/2. Thus G(n,1,0,k)≥B(1−α)/2≥A/2 since A=αB. These two G classes suffice for V≥A.

## Central rises increase strictly in k

We prove U(n,k)>U(n,k−1) when n/3+1≤k≤K. In the shortest-border identity subtract the formula at k−1 from that at k. The unsubtracted term is

    ΔA = (n−2k+1)/N · binom(N,R),    N=n−3, R=k−2.

This uses binom(m,i)−binom(m,i−1) = (m+1−2i)binom(m+1,i)/(m+1), also at the edges. Put θ=R/N in [1/3,1/2]. The subtraction from the sole length-three border 100, divided by ΔA, is at most

    N/(N−2) · (1+2/(n−2k+1)) · R(R−1)/(N(N−1)) ≤ 61/59 · 5/3 · 1/4.

For length j=4+q, a border word has z zeros with 2≤z≤q+2. Its contribution divided by ΔA is

    N/m · [1+2(2z−j)/(n−2k+1)] · binom(m,R−(2z−2))/binom(N,R),
    m=N−4−2q ≥ 1.

The bracket is bounded above by 1+2q/3. Summing the binomial ratios over border words is bounded by the conditional probability of two prescribed zeros, two prescribed ones and q equal pairs among N bits with R zeros. Indeed each border fixes a distinct assignment of the q duplicated bits. Before conditioning, take independent bits with zero probability θ. The specified event then has probability θ²(1−θ)²(θ²+(1−θ)²)^q ≤ (5/9)^q/16.

Conditioning on R zeros costs a factor at most (8/5)√(N/m). For clarity, write v=θ(1−θ). Any point probability on m bits is bounded by √(π/(8mv)) by Fourier inversion. The modulus of the characteristic function on [−π,π] is (1−4v sin²(t/2))^{m/2} ≤ exp(−2mv t²/π²), whose integral over the line divided by 2π gives this bound. The probability of R=Nθ zeros on N bits is at least exp(−1/(12Nv))/√(2πNv) by Stirling's factorial bounds with log error between zero and 1/(12n). The ratio is at most (π/2) exp(1/(12Nv)) √(N/m), which suffices since v≥2/9 and N≥61.

Thus all j≥4 together subtract at most the following fraction of ΔA. Put L_q=max(61,2q+5), f_q=L_q/(L_q−4−2q)≥N/m, and use f^{3/2}≤f(1+f)/2:

    Σ_{q≥0} T_q,  T_q=(1+2q/3)(5/9)^q f_q(1+f_q)/20.

For q≥29 the ratio of successive terms is at most (63/61)(65/63)(66/64)(5/9)<2/3. Direct rational arithmetic gives Σ_{q=0}^{28} T_q + 3T_29 < 531/1000. Together with the length-three term this is less than one, as required.

## Global comparison

For k<n/3+1 with k≥2, put m=n−4≥60 and R=k−2<(m+1)/3. The central index K−2 is at least R+4. The first four ratios in binom(m,R)/binom(m,K−2) are at most (m+13)/(2m−10)≤73/110 each and the rest are at most one. Hence U(n,k)<binom(m,K−2)/2≤U(n,K). Even summing the possible rises for k=0,...,4 costs at most Σ_{i=0}² binom(m,i)<binom(m,3)/2≤U(n,K).

Each window for k≥5 in increasing p consists of a rise and then losses. Every suffix through its right endpoint has nonpositive net change. A positive change ending in such a window or the subsequent constant stretch is therefore bounded by that window's rise. One ending after all these windows is bounded by the sum of all possible increases at k≤4. This proves the claimed maximum, including comparisons across multiple windows.
