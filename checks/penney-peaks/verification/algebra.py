"""Symbolic regression checks for the sign reduction in rise.md."""
import sympy as S
z=S.Symbol('z')
r=2/(1+z)
a=S.Symbol('a')


def same(x,y):
    assert S.expand(S.together(x-y).as_numer_denom()[0])==0,(x,y)


if __name__=='__main__':
    assert __debug__
    same(2*(r*a-2*a)/(1-z),-4*z*a/(1-z**2))
    same(2*(a-2)/(1-z)-2*a/(1-z),-4/(1-z))
    up=2*(r**2-2)/(1-z)
    same(up,-2/(1-z)+r+r**2)
    same(-2*r/(1-z),-4/(1-z**2))
    for f,d,slope in [(up,4,-12),(-4/(1+z),-4,4),(-4/(1-z**2),-4,0)]:
        same(f.subs(z,0),d)
        same(f.diff(z).subs(z,0),slope)
    for l in range(2,12):
        for j in range(l):
            h=l-1-j
            A=sum(r**i for i in range(1,l))+2/(1-z)-2**l/(1+z)**j/(1-z)**(l-j)
            T=sum((1+z)**(i-l+1)/(1-z)**(i+2) for i in range(h))
            same(A,-2**(l+1)*z*T)
            if h:
                same(T.diff(z).subs(z,0),h*(1-j))
    print('Run and cancellation identities, three slopes and 65 full-term checks passed.')
