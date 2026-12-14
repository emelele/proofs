"""Independent integer interval check. All operations round upper bounds up."""
from math import isqrt
M=10**10
def ceil(a,b=M):
    return -(-a//b)
def sqrt(n):
    assert n>=0
    return 0 if n==0 else 1+isqrt(n-1)
def cap(x):
    a=M-x
    return min(ceil(a*M,M+3*x),ceil(sqrt(a**5),M*isqrt(M)))
def variance(u,s):
    # Four times concave quadratic x(1-x), using twice x.
    dist=max(0,2*u[0]-s[1]-M,M-2*u[1]+s[0])
    return ceil(M*M-dist**2-s[0]*M,4*M)
def contribution(u,v,s):
    z=cap(max(0,u[0]-s[1]))-v[0]
    assert z>=0
    var=min(M*M//4,s[1]*(M-s[0]))
    return min(s[1],z,ceil(2*s[1]*z+sqrt(var*min(z*M,M*M//4)),2*M))
def audit():
    stack=[[(0,99*M//100)]+[(0,M)]*3]
    leaves=0
    while stack:
        box=stack.pop()
        u,v,s,t=box
        v=v[0],min(v[1],u[1],cap(u[0]))
        s=s[0],min(s[1],u[1])
        t=t[0],min(t[1],v[1])
        box=[u,v,s,t]
        if any(a>b for a,b in box):continue
        if v[0]>=31*M//100 and u[1]<=36*M//100 and max(s[1],t[1])<=M//50:continue
        if 9*sqrt(variance(u,s)*variance(v,t))+2*(contribution(u,v,s)+contribution(v,u,t))<2*M:
            leaves+=1
            continue
        i=max(range(4),key=lambda j:(box[j][1]-box[j][0])*(4 if j<2 else 3))
        a,b=box[i]
        mid=(a+b)//2
        assert a<mid<b
        for part in [(a,mid),(mid,b)]:stack.append(box[:i]+[part]+box[i+1:])
    print(leaves,'strict boxes')
if __name__=='__main__':audit()
