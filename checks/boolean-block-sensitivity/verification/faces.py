"""Exact dual certificate on monotone squares. Standard library only."""
import json
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
from cardinal import I, cardinal, pi, sqrt

DEFAULT = Path(__file__).resolve().parents[1] / 'results' / 'faces.json'
TARGET = F(15, 32)
SCALE = 10**14
ATOMS = list(product((1, -1), (1, 0, -1), (1, -1)))


def need(ok):
    if not ok:
        raise ValueError('invalid square certificate or insufficient margin')


def ints(*xs):
    need(all(type(x) is int for x in xs))


def combine(data, K):
    N = data['N']
    ints(N)
    need(N >= 3)
    c = I(0)
    q, p, B, r = ([I(0)]*l for l in (N+1, N, N-1, N-1))
    atoms = [[I(0)]*12 for _ in range(N-1)]

    def mass(j, s, w):
        nonlocal c
        c += w/2
        q[j] += s*w/2

    def change(j, s, w):
        # u_j^s = v_j^(-s).
        p[j] += w/2
        q[j] += s*w/4
        q[j+1] -= s*w/4

    def low(j, s, w):
        change(j-1, -s, w)
        if j >= 2:
            for i, (a, b, d) in enumerate(ATOMS):
                if d == s and b == -s:
                    atoms[j-2][i] += (j-1)*w

    def high(j, s, w):
        for i, (a, b, d) in enumerate(ATOMS):
            if a == s and b == -s:
                atoms[j][i] += (j+1)*w

    def cross(j, s, w):
        v = w*sqrt(j*(j+1))/2
        for i, (a, b, d) in enumerate(ATOMS):
            if a == d == -s:
                atoms[j-1][i] += (1+s*b)*v

    for j, t, w in data['weights']:
        ints(j, t, w)
        need(0 <= j < N and 0 <= t < 4 and w > 0)
        y = I(w)/SCALE
        u, v = ((-1, 1), (1, -1), (-1, -1), (1, 1))[t]
        q[j] += u*y/2
        q[j+1] += v*y/2
        p[j] += y if t < 2 else -y
        if t >= 2:
            c += y

    for i, s, w in data['box']:
        ints(i, s, w)
        need(0 <= i <= 2*N and s in (-1, 1) and w > 0)
        y = I(w)/SCALE
        if i <= N:
            c += y
            q[i] += s*y
        else:
            if s == -1:
                c += y
            p[i-N-1] += s*y

    def tests(key):
        for k, s, entries in data[key]:
            ints(k, s, *entries)
            need(k >= 0 and s in (-1, 1) and len(entries) >= 1)
            yield k, s, [I(t)/SCALE for t in entries]

    for k, s, z in tests('ray'):
        need(k+len(z) <= N+1)
        for i, t in enumerate(z):
            j = k+i
            sign = s*(-1)**i
            mass(j, sign, 2*K*t*t)
            if i+1 < len(z):
                change(j, sign, -4*t*z[i+1]*sqrt(j+1))

    for k, s, z in tests('squared'):
        need(k+2*(len(z)-1) <= N-2)
        for i, t in enumerate(z):
            j = k+2*i
            mass(j, -s, K**2*t*t)
            if j:
                high(j-1, s, -t*t)
            low(j+1, s, -t*t)
            if i+1 < len(z):
                cross(j+1, s, -2*t*z[i+1])

    for j, s, (x, y, z) in tests('gram'):
        need(1 <= j <= N-2)
        mass(j, s, x*x)
        change(j-1, -s, 2*x*y*sqrt(j))
        change(j, s, 2*x*z*sqrt(j+1))
        low(j, s, y*y)
        high(j, s, z*z)
        cross(j, s, 2*y*z)

    eq = data['eq']
    need(len(eq) == 7 and all(len(row) == N-1 for row in eq))
    for k, col in enumerate(zip(*eq)):
        ints(*col)
        w = [I(t)/SCALE for t in col]
        for (arr, j), t in zip(((q,k), (q,k+1), (q,k+2), (p,k), (p,k+1),
                                (B,k), (r,k)), w):
            arr[j] -= t
        for i, (a,b,d) in enumerate(ATOMS):
            twice = (2*a, 2*b, 2*d, 1-a*b, 1-b*d, int(b == 0), 2*int(a != d))
            atoms[k][i] += sum(t*v for t, v in zip(w, twice))/2
        # Max over a probability simplex, taking upper endpoints.
        c += I(max(t.hi for t in atoms[k]))

    c -= q[1]+1
    q[1] = I(-1)
    return c, q, p, B, r


def upper(weights, S, tab, K, name):
    N = len(weights)-1
    m = len(S)
    a, R = tab['a'], tab['R']
    A = a*(m+1)**2
    need(A.lo > 1600)
    uk = [w*f for w, f in zip(weights, tab['F'])]
    base = I(0)
    if name == 'q':
        base = sum(w*tab['cos'][k] for k, w in enumerate(weights))
    scale = 2 if name == 'r' else 1
    cap = F(1,2) if name == 'B' else F(1)
    active = [(k,t) for k,t in enumerate(uk) if t.l or t.h]
    for j, s in enumerate([0]+S):
        v = sum((t/(k-s) for k,t in active if k != s), I(0))/tab['deriv'][j]
        if s <= N:
            v += weights[s]
        if name == 'q':
            base += (v if j == 0 else abs(v))-v*tab['cos'][s]
        elif name == 'p' and j == 0:
            base += v
        else:
            base += I(0, min(cap, (scale*K/sqrt(s+1)).hi))*v
    moment = sum(uk, I(0))*R
    err = R*sum(abs(t)*k for k,t in enumerate(uk))/(A-N)
    factor = I(1)
    for i, s in enumerate(S, 1):
        factor *= 1+abs(s-a*i*i)/(A-s)
    L = 2*(abs(moment)+err)*factor
    if name == 'q':
        need(moment.hi+err.hi < 0)
        tail = 2*L/(3*a**2*(I(m)+I(1)/2)**3)
    else:
        alternating = abs(moment).lo > err.hi
        cost = K+2*F('.003') if alternating else 2*(K+F('.003'))
        tail = scale*cost*L/(4*a*sqrt(a)*m**2)
    return base.hi, tail.hi


def check(data, target=TARGET):
    T, K = I(data['T']), I(data['K'])
    need(0 < T.lo and T.hi <= F('2.6664') and T.lo**2*target > 4*F('.8331188'))
    need(0 < K.lo and K.hi <= F('1.46') and 2*K.lo >= T.hi)
    D = T.hi**2
    need(D/(1-D/8)/32*F(1600,1599) < 2)
    b = F('6.28')
    need(2*T.hi+24*pi.hi/80 < b)
    need((b*sqrt(2).hi)**24 < factorial(24))
    need(3*(1-b**2*(sqrt(3).hi-sqrt(2).lo)**2/8) > K.hi)
    need(3*b**2/(32*1599) < F('.003'))
    c, q, p, B, r = combine(data, K)
    S, Z = data['q_nodes'], data['p_nodes']
    need(len(S) == data['J'] and len(Z) == 2*len(S))
    first = cardinal(T, S, len(q)-1)
    second = cardinal(2*T, Z, len(p)-1)
    parts = [upper(q, S, first, K, 'q')]
    parts += [upper(row, Z, second, K, name) for row,name in ((p,'p'), (B,'B'), (r,'r'))]
    finite = -c.hi-sum(v for v,t in parts)
    slack = finite-sum(t for v,t in parts)
    print('square rows', *(len(data[k]) for k in ('weights','box','ray','squared','gram')))
    print('lower margin before tails, negative q p B r tail costs, net (floor billionths)')
    print(*(x*10**9//1 for x in (finite, *(-t for v,t in parts), slack)))
    need(slack > 0)
    print('PASS strict upper bound on limsup', target)
    return slack


if __name__ == '__main__':
    check(json.loads(DEFAULT.read_text()))
