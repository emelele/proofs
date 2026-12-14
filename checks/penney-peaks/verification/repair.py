"""Sharp asymptotic removal cost by the independent border-partition method."""
from fractions import Fraction as Q
from penney_pie import layers


def positive(l):
    total=0
    for s,layer in layers(l):
        if 2*s+3>l:
            continue
        for a,w in layer.items():
            zeros=set(a[:s]+a[l-s-2:])
            if a[s] not in zeros:
                total+=w*2**(len(set(a))-len(zeros)-1)
    return total


if __name__=='__main__':
    assert __debug__
    K=64
    alpha=Q(1,3)
    for l in range(2,K+1):
        a=positive(l)
        assert 0<=a<=2**l
        alpha-=2*Q(a,4**l)
    lo=alpha-Q(2,2**K)
    assert Q(2677809,10**7)<lo<alpha<Q(2678039,10**7)
    print('alpha lower and upper x10^-17:',int(10**17*lo),-((-10**17*alpha)//1))
