"""Direct Ramanujan-sum check of two failed extensions of the first variation."""
from itertools import product
def ram(p,j,n):
    if j==0:return 1
    return p**j*(n%p**j==0)-p**(j-1)*(n%p**(j-1)==0)
def matrix(p,b):
    def entry(i,j):
        e=p**(b-i)
        degree=e-e//p if e>1 else 1
        return (-1)**(i+j)*degree*ram(p,j,p**i)
    return [[entry(i,j) for j in range(b+1)] for i in range(b+1)]
def test(p,q,a,b,k):
    A=matrix(p,a)
    B=matrix(q,b)
    M=a*(2*b+1)
    N=b*(2*a+1)
    X=Y=P=Q=G=0
    for i,j,u,v in product(range(a+1),range(a+1),range(b+1),range(b+1)):
        weight=A[i][j]*B[u][v]
        if not weight:continue
        row=2*max(i,u+k)+1
        col=2*max(j,v+k)
        fail=(row-col)%8 in (3,5)
        if i-j in (0,-1) and u-v in (0,-1):assert not fail
        if fail:
            X+=int(i-j==1 and u-v in (0,-1))
            Y+=int(u-v==1 and i-j in (0,-1))
            G-=2*weight
        if (2*(i-j)+1)%8 in (3,5):P-=2*weight
        if (2*(u-v)+1)%8 in (3,5):Q-=2*weight
    gap=G*M*N-P*X*N-Q*Y*M
    normgap=G*(X*N+Y*M)-P*X*N-Q*Y*M
    assert 0<G<max(P,Q) and 0<X*N+Y*M<M*N
    print((p,q,a,b,k),'fractions',X,M,Y,N,'gains',G,P,Q,'violations',gap,normgap)
    return gap,normgap
if __name__=='__main__':
    assert test(11,13,1,7,-5)[0]>0
    assert test(3,101,3,2,2)[1]>0
