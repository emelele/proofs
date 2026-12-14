"""Outward fixed-point arithmetic and shifted sinc products. No external dependencies."""
from fractions import Fraction
from math import factorial, isqrt

Q = 10**40


class I:
    """Closed interval [l/Q, h/Q]. Endpoints lo and hi are exact Fractions."""
    __slots__ = ("l", "h")

    def __init__(self, a, b=None):
        if isinstance(a, I) and b is None:
            self.l, self.h = a.l, a.h
            return
        a = Fraction(a)
        b = a if b is None else Fraction(b)
        if a > b:
            raise ValueError("reversed endpoints")
        self.l, self.h = a*Q // 1, -(-b*Q // 1)

    @property
    def lo(self):
        return Fraction(self.l, Q)

    @property
    def hi(self):
        return Fraction(self.h, Q)

    def __neg__(self):
        return raw(-self.h, -self.l)

    def __abs__(self):
        return raw(max(0, self.l, -self.h), max(-self.l, self.h))

    def __add__(self, y):
        y = interval(y)
        return raw(self.l + y.l, self.h + y.h)

    __radd__ = __add__

    def __sub__(self, y):
        y = interval(y)
        return raw(self.l - y.h, self.h - y.l)

    def __rsub__(self, y):
        return interval(y) - self

    def __mul__(self, y):
        if isinstance(y, int):
            return raw(self.l*y, self.h*y) if y >= 0 else (-self)*(-y)
        y = interval(y)
        v = (self.l*y.l, self.l*y.h, self.h*y.l, self.h*y.h)
        return raw(min(v)//Q, -(-max(v)//Q))

    __rmul__ = __mul__

    def __truediv__(self, y):
        if isinstance(y, int) and y > 0:
            return raw(self.l//y, -(-self.h//y))
        y = interval(y)
        if y.h < 0:
            return (-self)/(-y)
        if y.l <= 0:
            raise ZeroDivisionError("interval contains zero")
        # For a positive denominator the extremizing endpoints depend on sign.
        lo = self.l*Q // (y.h if self.l >= 0 else y.l)
        hi = -(-self.h*Q // (y.l if self.h >= 0 else y.h))
        return raw(lo, hi)

    def __rtruediv__(self, y):
        return interval(y)/self

    def __pow__(self, n):
        if not isinstance(n, int):
            return NotImplemented
        if n < 0:
            return 1/(self**(-n))
        if n == 0:
            return raw(Q, Q)
        if n == 1:
            return self
        a = abs(self)
        square = raw(a.l**2 // Q, -(-(a.h**2) // Q))
        half = square**(n//2)
        return half*self if n % 2 else half


def raw(l, h):
    z = object.__new__(I)
    z.l, z.h = l, h
    return z


def interval(x):
    return x if isinstance(x, I) else I(x)


def sqrt(x):
    x = interval(x)
    h = isqrt(x.h*Q)
    return raw(isqrt(x.l*Q), h + (h*h < x.h*Q))


def atan(q):
    # atan(1/q) by alternating series, including the first omitted term.
    lo = sum(Fraction((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(32))
    return I(lo, lo + Fraction(1, 65*q**65))


pi = 16*atan(5) - 4*atan(239)  # Machin's formula
error = Fraction(2**49, factorial(49))


def sincos(x):
    x = interval(x)
    j = round(Fraction(x.l+x.h, pi.l+pi.h))
    r = x - j*pi
    if abs(r).hi > 2:
        raise ValueError("argument reduction failed")
    # Horner form of Taylor through degree 48. All derivatives have norm <= 1.
    z = r**2
    s, c = raw(0, 0), raw(Q, Q)
    for k in range(48, 0, -2):
        s = 1 - s*z/(k*(k+1))
        c = 1 - c*z/(k*(k-1))
    e = I(-error, error)
    sign = -1 if j % 2 else 1
    return sign*(r*s + e), sign*(c + e)


def sin(x):
    return sincos(x)[0]


def cos(x):
    return sincos(x)[1]


def cardinal(T, nodes, N):
    """F(t) = t sinc(T sqrt(t)) prod_i (1-t/S_i)/(1-t/A_i).

    Return F on 0..N, derivatives at [0] + nodes, and cos on both sets.
    A_i = a*i^2. R is the product of S_i/A_i.
    """
    T, S = interval(T), list(nodes)
    if T.l <= 0 or type(N) is not int or N < 0:
        raise ValueError("invalid frequency or grid")
    if any(type(s) is not int or s <= 0 for s in S) or S != sorted(set(S)):
        raise ValueError("need strictly increasing positive integer nodes")
    a = (pi/T)**2
    if max([N] + S) >= a.lo*(len(S)+1)**2:
        raise ValueError("grid or shifted zero reaches first unshifted zero")
    R = I(1)
    pairs = []
    for j, s in enumerate(S, 1):
        A = a*(j*j)
        R *= s/A
        pairs.append((s, A, A/s))

    def evaluate(k, derivative):
        x = T*sqrt(k)
        sine, cosine[k] = sincos(x)
        v = sine/x
        for s, A, ratio in pairs:
            # Pair factors to keep products well scaled. At k=s the derivative
            # replaces t*(1-t/s) by -1, retaining the denominator.
            v *= (-A if k == s else ratio*(s-k))/(A-k)
        return v if derivative else v*k

    cosine = {0: I(1)}
    deriv = [I(1)] + [evaluate(k, True) for k in S]
    F = [I(0) if k in cosine else evaluate(k, False) for k in range(N+1)]
    return dict(a=a, R=R, F=F, deriv=deriv, cos=cosine)
