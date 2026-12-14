# The widest rise in the first near-fair band

Assume the setup of the [finite maximum proof](finite.md), n≥64. Let W be the supremum of q−p over tie-free p<q in that band with F_n(q)>F_n(p). Write h=ceil(n/2), M=2^n and η=4/M. Then

    (1−η(h+1))/(M h(h+1)) ≤ W ≤ (1+η(2h+1))/(M h(h+1)).

In particular W is asymptotic to 4/(n²2^n). This concerns separation between witnesses within the stated band only.

To see the lower bound use p=c_K and q=b_{K−1}. To bound carryover between windows sharpen the counting estimate in the finite maximum proof. For 2≤k≤K put m=n−4, A=binom(m,k−2), r=(k−2)/m, α=(k−1)/(n−3). Then

    V_k ≥ 3A/2 > U_k+U_{k−1}.

Indeed the length-three exclusion for both U terms and Pascal's rule give

    U_k+U_{k−1} ≤ binom(m+1,k−2)−binom(m−1,k−4) = (1+r)A.

For V_k, the same arguments as in the finite maximum proof apply also to 2≤k≤4 and yield G(1,0)≥(1−α)A/(2α), G(1,1)≥A/2. There is a disjoint additional class, namely the bit complements of the G(1,1) words with n−k zeros. These have both runs zero and longest border exactly one. Their unrestricted count is binom(m,k)≥A. Applying the same first-unequal-pair argument, the surviving fraction is at least (1+y)/2−y² where y=(n−k−2)/m. Here 1/2≤y≤1−α. This inequality follows from k≥2, since y=1−k/m. The fraction is therefore at least α(3/2−α). Altogether V_k/A≥1/(2α)+α(3/2−α)≥3/2 as 0<α≤1/2.

Consider a positive interval and the first rise in it, belonging to window k. Every k≥2 up to K has a rise, using the explicit long-run witness. There is no rise for k<2. If k≥3, the rise precedes the losses by the main sign split (including the modified middle point for 3 and 4). The interval must end before c_k. Otherwise the gain through c_k is at most −U_{k−1}. This covers any gain from the next window, and inductively each completed window until k=2 adds a further nonpositive change. The interval also starts after a_{k+1} unless k=K, as it cannot include the earlier rise. Thus for 3≤k<K the width is at most c_k−a_{k+1}, largest at k=K−1, which gives the displayed upper bound. For k=K one can start at the outer boundary of the band. The width to c_K is [2(1+η)/n−(1−η)/h]/M, strictly below 3/(Mn²) for n≥64.

Finally if the first rise is k=2 then U_2=1. The loss at k=1 is at least one (the long word 01^{n−1} in run-letter zero coordinates). Thus the interval starts after a_3 and ends before c_1, so its width is at most [2+η(2n−6)]/[M(n−4)(n−2)] < 3/(Mn²). In both edge cases 3/(Mn²) is smaller than the displayed lower bound.
