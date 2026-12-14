"""Independent counts, via inclusion-exclusion on position equalities.

No shortest-border decomposition. Python 3 standard library.
"""
from collections import Counter
import sys


def add_border(a,j):
    """The partition labels in a are minimum position indices."""
    n=len(a)
    h=list(range(n))
    for k in range(j):
        q=a[k]
        r=a[n-j+k]
        while q!=h[q]: q=h[q]
        while r!=h[r]: r=h[r]
        h[max(q,r)]=min(q,r)
    for k in range(n):
        h[k]=h[h[k]]
    return bytes(h[i] for i in a)


def layers(n):
    """At d this weighted sum excludes every border longer than d."""
    layer={bytes(range(n)):1}
    yield n-1,layer
    for j in range(n-1,0,-1):
        fresh=layer.copy()
        for a,w in layer.items():
            b=add_border(a,j)
            fresh[b]=fresh.get(b,0)-w
        layer={a:w for a,w in fresh.items() if w}
        yield j-1,layer


def extend(hist,a,weight,s,t):
    """Force exact runs 0^s 1 ... 1 0^t in partition a, keeping zero count."""
    n=len(a)
    zeros=set(a[:s]+a[n-t:])
    ones={a[s],a[n-1-t]}
    if zeros & ones:
        return
    classes=Counter(a)
    start=sum(classes[q] for q in zeros)
    poly=[weight]
    for q,r in classes.items():
        if q not in zeros and q not in ones:
            size=len(poly)
            poly.extend([0]*r)
            for i in range(size-1,-1,-1):
                poly[i+r]+=poly[i]
    for i,coeff in enumerate(poly):
        hist[start+i]+=coeff


def process(n,full):
    """Count near-fair wins at length n, and optionally all +/-4 classes."""
    total=0
    up,down=[0]*(n+1),[0]*(n+1)
    for d,layer in layers(n):
        for a,w in layer.items():
            if 2*d+2<=n:
                # Exact initial run d, trailing run >=d+1 (1 vote)
                # and >=d+2 (one extra). No border longer than d.
                for t in (d+1,d+2):
                    if d+t>=n:
                        continue
                    forced=set(a[:d]+a[n-t:])
                    if a[d] not in forced:
                        total+=w*2**(len(set(a))-len(forced)-1)
            if full:
                if d==0:
                    if n>=3:
                        extend(up,a,w,0,2)
                    extend(down,a,w,1,0)
                if d==1:
                    extend(down,a,w,1,1)
                if d>=1:
                    # For s=0,t=d-1 require longest proper border d.
                    extend(down,add_border(a,d),w,0,d-1)
    # Strip the only possible contained case among these baseline runs, 10^(n-1).
    total-=1+int(n>=3)
    assert total>=0 and min(up)>=0 and min(down)>=0
    return total,up,down


def levels(n,k):
    baseline=0
    for l in range(2,n+1):
        inc,up,down=process(l,l==n)
        baseline+=inc
    c=baseline+sum(down[:k])-sum(up[:k])
    b=c+down[k]
    return (b-up[k],b,c),baseline,up,down


if __name__=='__main__':
    n,k=map(int,sys.argv[1:] or [64,31])
    vals,base,U,V=levels(n,k)
    print('n k baseline',n,k,base)
    print('a b c',*vals)
    print('rise fall',U[k],V[k])
