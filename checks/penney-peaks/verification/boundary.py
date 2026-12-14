"""Smallest analytic windows and two implementations of all counts through cap 64."""
from fractions import Fraction as Q
from pen_small import count
from penney_pie import process
from totals import switches, baseline, levels
from rise import endpoints


if __name__=='__main__':
    assert __debug__
    for l in range(2,65):
        extra,U,V=process(l,True)
        assert extra==baseline(l)-baseline(l-1)
        for k in range(l+1):
            assert (U[k],V[k])==switches(l,k),(l,k)
    print('All run-count and switch coefficients agree up to length 64.')
    for n,k in [(8,3),(9,3),(10,3),(10,4)]:
        a,_,c=endpoints(n,k)
        X=Q(2,(n-1-k)*2**n)
        b=(1-X/(1+3*X/2))/2
        expected=levels(n,k)
        print(n,k,expected,flush=True)
        assert a<b<c and expected[0]<expected[1]>expected[2]
        if n==8:
            assert tuple(count(n,p) for p in (a,b,c))==expected
