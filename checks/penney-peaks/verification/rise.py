"""Exact controls for results/rise.md. Run from this directory or the dossier."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb
from check import race, p


def endpoints(n,k):
    x=F(2,(n-1-k)*2**n)
    return tuple((1-x*(1+F(j,2**n)))/2 for j in (4,0,-4))


def family(v,k):
    return (v.count('0')==k and v.endswith('100') and
            all(v[:i]!=v[-i:] for i in range(1,len(v))))


def exhaustive(n,k):
    # For each endpoint scale every overlap by the same (ab)^n.
    a,b,c=endpoints(n,k)
    def table(x):
        u,d=x.numerator,x.denominator
        return {(i,j):d**(i+j)*u**(n-i)*(d-u)**(n-j)
                for i in range(n+1) for j in range(n+1-i)}
    L,R,S=table(a),table(b),table(c)
    words=[''.join(t) for i in range(1,n+1) for t in product('01',repeat=i)]
    pre={w:{w[:j] for j in range(1,len(w)+1)} for w in words}
    suf={w:{w[j:] for j in range(len(w))} for w in words}
    val={w:(L[w.count('1'),w.count('0')],R[w.count('1'),w.count('0')],S[w.count('1'),w.count('0')]) for w in words}
    def overlaps(v,w):
        l=r=s=0
        for z in suf[v]&pre[w]:
            i,j,k0=val[z]
            l+=i
            r+=j
            s+=k0
        return l,r,s
    auto={w:overlaps(w,w) for w in words}
    hits=set()
    left=right=last=total=0
    for v in words:
        e,f,f1=auto[v]
        for w in words[:2**len(v)-2]:
            total+=1
            if w in v:
                continue
            g,h,h1=auto[w]
            i,j,j1=overlaps(v,w)
            u,t,t1=overlaps(w,v)
            l,r=g+i-e-u,h+j-f-t
            s=h1+j1-f1-t1
            assert l and r and s,(v,w,l,r,s)
            last+=s>0
            if (r>0)!=(s>0):
                assert r>0,(v,w)
            left+=l>0
            right+=r>0
            if (l>0)!=(r>0):
                assert l<0,(v,w)
                hits.add((v,w))
    predicted={(v,'0'*(n-1)) for v in words if len(v)==n and family(v,k)}
    assert hits==predicted,(hits^predicted)
    assert right>last and len(hits)==count(n,k)
    print(n,k,total,left,right,last,len(hits),a,b,c,flush=True)


def C(n,k):
    return comb(n,k) if 0<=k<=n else 0


@cache
def count(n,k):
    # All words starting 1 and ending 100 minus those with a shortest border.
    if n==3:
        return int(k==2)
    if n<3 or k<2 or k>=n:
        return 0
    value=C(n-4,k-2)
    for j in range(3,n//2+1):
        for z in range(2,min(j,k//2+1)):
            value-=count(j,z)*C(n-2*j,k-2*z)
    return value


def automata():
    # Independent state equations, no correlations. Two opposite nearby races.
    for n,k in [(12,5),(16,6)]:
        v='1'*(n-k-1)+'0'*(k-2)+'100'
        assert family(v,k)
        w='0'*(n-1)
        down='1'+'0'*(n-k-1)+'1'*(k-2)+'01'
        assert len(down)==n
        for s,t,expected in [(v,w,[False,True,True]),(down,'1'*(n-1),[True,True,False])]:
            prob=race(s,t)
            signs=[int((prob.subs(p,x)*2-1).is_positive) for x in endpoints(n,k)]
            assert signs==expected,(n,s,signs)
            print('automaton',s,t,signs)


if __name__=='__main__':
    assert __debug__
    for n in range(3,17):
        totals=[0]*(n+1)
        for t in product('01',repeat=n):
            v=''.join(t)
            k=v.count('0')
            totals[k]+=family(v,k)
        assert [count(n,k) for k in range(n+1)]==totals
    for n,k in [(64,31),(100,49),(128,63)]:
        print(n,k,count(n,k),*endpoints(n,k),flush=True)
    automata()
    exhaustive(10,5)
    exhaustive(11,5)
