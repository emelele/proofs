"""Small cutoff isolation via rational interval arithmetic, plus symbolic identities."""
from fractions import Fraction as Q
import sympy as S
from pen_small import words, terms


def root(n):
    def score(p):
        q=1-p
        return p**(n-3)-q**(n-3)+(p*q)**(n-3)*(1-2*q*q)
    a,b=Q(0),Q(1,2)
    assert score(a)<0<score(b)
    for _ in range(60):
        t=(a+b)/2
        if score(t)<0:
            a=t
        else:
            b=t
    assert score(a)<0<score(b)
    return a,b


def check(n):
    a,b=root(n)
    def weights(p,q):
        return {s:p**(-s.count('1'))*q**(-s.count('0')) for s in words[:2**(n+1)-2]}
    low,high=weights(b,1-a),weights(a,1-b)
    win=loss=0
    target=('1'*(n-2)+'00','0'*(n-1))
    for v in low:
        for w in words[:2**len(v)-2]:
            if w in v or (v,w)==target:
                continue
            plus=terms(w,w)+terms(v,w)
            minus=terms(v,v)+terms(w,v)
            if sum(low[z] for z in plus)>sum(high[z] for z in minus):
                win+=1
            else:
                assert sum(high[z] for z in plus)<sum(low[z] for z in minus),(v,w)
                loss+=1
    print(n,win,win+1,loss,a,b)


if __name__=='__main__':
    assert __debug__
    x=S.Symbol('x')
    r=(1+x)/(1-x)
    R=-2/(1-x)+2/(1+x)+4/(1+x)**2
    assert S.cancel(r*R-4/(1+x)+8*x**2/((1+x)*(1-x)**2))==0
    assert S.cancel(r*R-4/(1-x**2)+4*x/(1-x)**2)==0
    for n in range(5,9):
        check(n)
