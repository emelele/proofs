"""Finite constants in the largest-rise proof and direct cutoff checks."""
from fractions import Fraction as Q
from math import comb
from penney_pie import process


def term(q):
    L=max(61,2*q+5)
    f=Q(L,L-4-2*q)
    return (1+Q(2*q,3))*Q(5,9)**q*f*(1+f)/20


if __name__=='__main__':
    assert __debug__
    assert Q(63,61)*Q(65,63)*Q(66,64)*Q(5,9)<Q(2,3)
    bound=sum(term(q) for q in range(29))+3*term(29)
    assert bound<Q(531,1000)
    assert Q(531,1000)+Q(61,59)*Q(5,3)*Q(1,4)<1
    assert Q(73,110)**4<Q(1,2)
    print('finite constants passed')
    for n in (64,65):
        _,U,V=process(n,True)
        K=n//2-1
        for k in range(5,K+1):
            A=comb(n-4,k-2)
            assert A<=2*U[k]<=2*A<=2*V[k]
            if 3*k>=n+3:
                assert U[k]>U[k-1]
        assert max(U[:K])<U[K] and sum(U[:5])<U[K]
        print(n,K,U[K],V[K])
