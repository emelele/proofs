# Counting the whole peak without enumerating pairs

Supplement to [the rise proof](rise.md), using its notation. Candidate result, 14 December 2026.

For n=64 let b=1/2−2^−69 and δ=2^−131. Exact counts predicted by the recurrence are

| Bias | Favorable ordered pairs |
|---|---:|
| b−δ | 15,017,405,476,502,611,618 |
| b | 15,091,839,909,794,560,590 |
| b+δ | 14,527,274,094,781,739,875 |

The changes are +74,434,433,291,948,972 and −564,565,815,012,820,715. The total count includes every permitted word length. None of the three evaluations requires a choice of tie convention at probability 1/2.

## From signs to totals

Fix the letter repeated in w and call it the run letter. Use l,s,t,j of the proof. Let G(l,s,t,j) count v with exactly these initial and final run lengths, j run letters and at least one other letter, with no nonpure proper border. Write G(l,s,t) for the sum over j. Let J(l,t,j) be the same as G(l,0,t,j), except that a nonpure border of length t+1 is allowed. All counts with impossible indices are zero.

The count just below fair (positive x arbitrarily small) is

    L = Σ_{l=2}^n Σ_{s<t≤min(l−s−1,l−2)} (1 + [t>s+1]) G(l,s,t).

Indeed §1 excludes all shorter lengths m other than l−1, and all nonconstant w. By §2, positive fair gaps have t≥s+2 and contribute both orientations. Zero gaps with t=s+1 contribute exactly the all-ones w orientation for positive x. The upper bound on t excludes containment.

Define

    U_i = G(n,0,2,i),
    V_i = G(n,1,0,i) + G(n,1,1,i) + Σ_t (J(n,t,i) − G(n,0,t,i)).

They are the d=4 and d=−4 classes in the switching orientations, respectively. Sections 1–3 work also on the segment from x=0 to the rightmost x in the window, using the same upper bounds. Specifically, outside the two classes the sign stays fixed for x>0. For a class with h=n−1−i, the magnitude of the subtracted linear term at each endpoint is 4h/H up to the error <1/n. Thus i<k has already reversed from the near-fair sign at all three points, and i>k has not. Section 4 handles i=k. Consequently

    F_n(c) = L + Σ_{i<k} (V_i−U_i),
    F_n(b) = F_n(c) + V_k,
    F_n(a) = F_n(b) − U_k.

## Exact recursion

In a length-l word with prescribed runs s,t, the l−s−t interior positions must start and end with the other letter. With at least one such position, the unrestricted count is binom(max(0,l−s−t−2), j−s−t). Subtract by the shortest forbidden border length u, which is at least s+t+1, or at least t+2 for J. The border block has the same exact runs and must itself pass the allowed-border test. Every shorter border of the whole word is a border of that block and conversely.

* If 2u≤l, use two copies of the block with any intervening l−2u letters. For block content i the multiplicity is binom(l−2u,j−2i).
* Otherwise the two copies must overlap in a permitted border of the block, of length r=2u−l. For G, this requires r≤min(s,t) and j=2i−r. For J the only option is r=t+1. Require that border by taking J−G on the shorter block, with j=2i−t. Each valid block forces the whole word.

These are disjoint exhaustive cases, and all calls shorten the length. For unrestricted content replace the binomial choices by powers of two. See [totals.py](../../checks/penney-peaks/verification/totals.py) and [output](../../checks/penney-peaks/results/totals.log). The check of each class through length 15 uses literal strings.

## Independent checks

[peak.py](../../checks/penney-peaks/verification/peak.py) uses a separate count implementation. In §5 of the rise proof the length generating polynomials in a zero marker y satisfy U_l=(1+y)U_{l−1} for odd l≥7. For even l≥8 also subtract U_{l/2}(y²). This follows by cancellation of every old shortest-border term. Only the new square is left. The code seeds lengths through six by direct enumeration. It also solves three length-64 races by sparse rational elimination on the prefix automaton. Each transition either ends the game or retains the longest live suffix. The linear equations have a unique solution since a complete copy of v in an independent block forces termination by the block's end. See [output](../../checks/penney-peaks/results/peak.log).

The independent counts share mathematical reasoning. These tests do not amount to enumerating the entire length-64 space or formally verifying the theorem.
