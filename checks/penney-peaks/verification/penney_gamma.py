"""Rigorous limiting optimum from exact enumeration of short edge types.
A border of length at least 8 forces the existing or final small gap
out of the targeted set. Remove such events via the first long border.
"""
from collections import Counter
from fractions import Fraction as Q


def signature(left,right):
    s=left.index('1')
    t=right[::-1].index('1')
    mask=sum(1<<j for j in range(1,8) if left[:j]==right[-j:])
    d=(2<<t)-2-(2<<s)-mask
    return d,mask


def eligible(d):
    return abs(d) in (28,56,60)


def estimate(cut):
    edges=[f'{w:07b}' for w in range(1,128)]
    ends=Counter(signature(a,b) for a in edges for b in edges)
    total=Counter()
    for (d,b),c in ends.items():
        if eligible(d): total[d]+=Q(c,4**7)
    layers={}
    for l in range(8,cut+1):
        layer=Counter()
        if l<14:
            for w in range(1,1<<l):
                bits=f'{w:0{l}b}'
                a,b=bits[:7],bits[-7:]
                if '1' not in a or '1' not in b: continue
                d,m=signature(a,b)
                if eligible(d) and all(bits[:j]!=bits[-j:] for j in range(8,l)):
                    layer[d,m]+=1
        else:
            for (d,m),c in ends.items():
                if not eligible(d): continue
                count=c<<(l-14)
                for j in range(8,l):
                    if 2*j<=l:
                        count-=layers[j][d,m]<<(l-2*j)
                    elif m&(1<<(2*j-l)):
                        count-=layers[j][d,m]
                assert count>=0
                layer[d,m]=count
        layers[l]=layer
        for (d,m),c in layer.items(): total[d]-=Q(c,4**l)
    value=total[56]-total[-56]+(total[28]-total[-28])/2+total[60]-total[-60]
    return value


if __name__=='__main__':
    assert __debug__
    for l in (15,19,80):
        q=estimate(l)
        if l==15: assert q==Q(576750551040,2**45)
        if l==19: assert q==Q(2362302361763840,2**57)
        print(l,q)
    e=Q(1,2**80)
    print(int(10**22*(q-e)), -((-10**22*(q+e))//1),'times 10^-22')
