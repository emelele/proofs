"""Standard library exact spot checks at the theorem cutoff, with no overlap formula."""
from fractions import Fraction as Q
from itertools import product


def distribution(n):
    # Mark the number of zeros by x. For length l append a free bit in the middle.
    # In the shortest-border decomposition every term doubles this way except
    # a new full square at even length, contributing U_{l/2}(x^2).
    hist={}
    for l in range(3,n+1):
        a=[0]*(l+1)
        if l<=6:
            for bits in product('01',repeat=l):
                w=''.join(bits)
                if w[0]=='1' and w.endswith('100') and all(w[:i]!=w[-i:] for i in range(1,l)):
                    a[w.count('0')]+=1
        else:
            for j,c in enumerate(hist[l-1]):
                a[j]+=c
                a[j+1]+=c
            if l%2==0:
                for j,c in enumerate(hist[l//2]):
                    a[2*j]-=c
        assert min(a)>=0
        hist[l]=a
    return hist[n]


def win(v,w,p):
    # Independent state equations. Eliminate the longest prefixes first so
    # that the transition to the next depth has already been substituted.
    assert w not in v and v not in w
    states=sorted({u[:i] for u in (v,w) for i in range(len(u))},key=lambda s:(-len(s),s))
    matrix={}
    for s in states:
        row={s:Q(1)}
        for bit,weight in [('0',1-p),('1',p)]:
            nxt=s+bit
            if nxt.endswith(w):
                continue
            if nxt.endswith(v):
                t=None
            else:
                t=next(t for t in states if nxt.endswith(t))
            row[t]=row.get(t,0)-weight
        matrix[s]=row
    for s in states:
        row=matrix.pop(s)
        d=row.pop(s)
        if not s:
            return -row.get(None,0)/d
        for other in matrix.values():
            if s in other:
                q=other.pop(s)/d
                for t,value in row.items():
                    other[t]=other.get(t,0)-q*value


if __name__=='__main__':
    assert __debug__
    n,k=64,31
    center=Q(1,2)-Q(1,2**69)
    delta=Q(1,2**131)
    biases=[center-delta,center,center+delta]
    print('jump',distribution(n)[k])
    assert distribution(n)[k]==74434433291948972
    for v,w,signs in [('1'*32+'0'*29+'100','0'*63,[-1,1,1]),
                      ('1'+'0'*32+'1'*29+'01','1'*63,[1,1,-1]),
                      ('0'+'1'*31+'0'*32,'1'*63,[1,1,-1])]:
        assert len(v)==n
        diffs=[2*win(v,w,p)-1 for p in biases]
        results=[(x>0)-(x<0) for x in diffs]
        print(v,w,results)
        assert results==signs
