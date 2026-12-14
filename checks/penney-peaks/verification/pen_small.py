"""Small caps via exact rational evaluations and isolation of polynomial roots."""
from itertools import product
from fractions import Fraction as Q
import sympy as S

words=[''.join(t) for i in range(1,9) for t in product('01',repeat=i)]
def terms(u,v):
    return [v[:j] for j in range(1,min(len(u),len(v))+1) if u.endswith(v[:j])]

def races(n):
    for v in words[:2**(n+1)-2]:
        for w in words[:2**len(v)-2]:
            if w not in v:
                yield terms(w,w)+terms(v,w), terms(v,v)+terms(w,v)

def count(n,p):
    a,d=p.numerator,p.denominator
    weights={s:d**len(s)*a**(n-s.count('1'))*(d-a)**(n-s.count('0')) for s in words[:2**(n+1)-2]}
    score=lambda A: sum(weights[t] for t in A)
    total=0
    for A,B in races(n):
        dif=score(A)-score(B)
        assert dif!=0
        total+=int(dif>0)
    return total

def cells(n):
    x=S.Symbol('x')
    factors=set()
    for A,B in races(n):
        score=lambda L: sum(x**(n-s.count('1'))*(1-x)**(n-s.count('0')) for s in L)
        p=S.Poly(score(A)-score(B),x)
        assert not p.is_zero
        for f,e in p.factor_list()[1]:
            if f.eval(0)!=0 and f.eval(S.Rational(1,2))!=0:
                factors.add(f)
    roots=sorted((Q(int(l.p),int(l.q)),Q(int(r.p),int(r.q))) for f in factors
                 for (l,r),e in f.intervals(eps=S.Rational(1,10**7),inf=0,sup=S.Rational(1,2)))
    vals=[]
    for (_,a),(b,_) in zip([(0,0)]+roots,roots+[(Q(1,2),Q(1,2))]):
        assert a<b
        vals.append(count(n,(a+b)/2))
    assert vals==sorted(vals,reverse=True)
    print(n,len(roots),'roots',vals)

if __name__=='__main__':
    assert __debug__
    for n in range(2,5):
        cells(n)
    for n in range(5,8):
        A,B,C=[count(n,p) for p in (Q(4709,10000),Q(471,1000),Q(48,100))]
        print(n,A,B,C)
        assert A<B>C
