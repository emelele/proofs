"""Exact bounds on the samples of the lower witness at T = 2.62148."""
from fractions import Fraction as F
from math import factorial, isqrt

T, K = F("2.62148"), 1152
b0, *coeff = [F(n, 10**15) for n in (
    999970906117189, 304125948797235, 1929200186649, -1176360339385,
    -203840976979, -319030735946, 1307696145955, 5106716553534,
    -102959078724, 2569997354496, 934034050504, 132780275833,
    67764713937, 271560385001, 1072112267020, 299231235638,
    302481923114, 111075586919, 652003564093, 696237177291,
    600861104337, 578684901285, 138205979891, 102252593398, 267071291084,
)]
Q = 10**20
unit = F(1, Q)


def require(ok):
    if not ok:
        raise ArithmeticError("failed witness bound")


# Machin's formula and the first omitted alternating term.
def atan(q):
    lo = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(16))
    return lo, lo + F(1, 33*q**33)


l, h = atan(5)
p, q = atan(239)
pi = F((16*l - 4*q)*Q // 1, Q)
require(16*h - 4*p < pi + unit)
poles = [((j*pi/T)**2, (j*(pi+unit)/T)**2) for j in range(1, len(coeff)+1)]


def bounds(k):
    # Enclose x = T sqrt(k) in [x0, x0 + unit]. Reduce by m*pi.
    x0 = F(isqrt(T*T*k*Q**2 // 1), Q)
    m = round(x0/pi)
    r = x0 - m*pi
    require(abs(r) <= 2)
    # Taylor through degree 22, then use the 1-Lipschitz bound for both
    # trig functions to pay for replacing the true reduced argument by r.
    err = F(2**23, factorial(23)) + (m+1)*unit
    terms = [(-1)**(m+i//2)*r**i/factorial(i) for i in range(23)]
    c, s = sum(terms[::2]), sum(terms[1::2])

    # In the bracket 1-b0 + sum b_j*k/(k-A*j^2), each term is monotone
    # between poles. Round outwards to keep denominators small.
    lo = hi = 1-b0
    for b, (a, z) in zip(coeff, poles):
        require(k < a or k > z)
        v, w = b*k/(k-a), b*k/(k-z)
        lo += (min(v,w)*Q // 1)*unit
        hi -= (-max(v,w)*Q // 1)*unit
    products = [t*v/x for t in (s-err, s+err) for v in (lo, hi)
                for x in (x0, x0+unit)]
    return b0*(c-err) + min(products), b0*(c+err) + max(products)


if __name__ == "__main__":
    one = -1-bounds(1)[1]
    require(one > 0)
    margin, k = min((1-max(map(abs, bounds(i))), i) for i in range(2, K+1))
    require(margin > 0)
    # For k >= K, bound the bracket by B and apply Cauchy-Schwarz to
    # (cos x, sin x) dotted with (b0, bracket/x).
    require(0 < b0 < 1 and poles[-1][1] < K)
    B = 1-b0 + sum(abs(b)/(1-z/K) for b, (_, z) in zip(coeff, poles))
    tail = 1 - b0**2 - B**2/(T**2*K)
    require(tail > 0)
    print("Margins in trillionths, rounded down")
    print("k=1 below -1", int(one*10**12))
    print(f"k=2..{K} inside [-1,1] (worst bound at k={k})", int(margin*10**12))
    print("tail squared norm below 1", int(tail*10**12))
