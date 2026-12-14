"""Rigorous bounds by position-partition inclusion-exclusion. Uses penney_pie.py."""
from fractions import Fraction as Q
from penney_pie import process


def enclosure(n):
    u,v,beta = Q(1,16),Q(25,48),Q(1)
    for l in range(2,n+1):
        base,U,V = process(l,True)
        u -= Q(sum(U),4**l)
        v -= Q(sum(V),4**l)
        beta -= 2*Q(base+1+int(l>=3),4**l)
    tail=Q(1,2**n)
    assert u>tail and v>tail
    return {'u':(u-tail,u), 'v':(v-tail,v), 'beta':(beta-4*tail,beta),
            'v/u':((v-tail)/u,v/(u-tail)),
            'half transition': (beta-4*tail+(v-tail-u)/2,beta+(v-u+tail)/2)}


if __name__=='__main__':
    for name,(lo,hi) in enclosure(64).items():
        scale=10**16
        print(name, int(scale*lo),'to',-((-scale*hi)//1),'times 10^-16')
