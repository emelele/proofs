"""Outward rational bounds for the upper bounds and phase constant. Standard library only."""
from fractions import Fraction as F
from math import factorial, isqrt

def need(ok):
    if not ok:
        raise ArithmeticError("failed strict comparison")

def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(60))

def exp_upper(x):
    need(0 <= x < 60)
    return exp_lower(x) + x**60/factorial(60)/(1-x/61)

def atan_bounds(x):
    lo=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(12))
    return lo,lo+x**25/25

def root(x):
    scale=10**14
    m=isqrt(x.numerator*scale**2//x.denominator)
    return F(m,scale),F(m+1,scale)

def trig(x,offset):
    # cos(x) or sin(x) at a rational argument up to 3, with error < 10^-20.
    need(0<=x<=3)
    v=sum((-1)**i*x**(2*i+offset)/factorial(2*i+offset) for i in range(18))
    e=x**(36+offset)/factorial(36+offset)
    return v, v+e

l,h=atan_bounds(F(1,5))
p,q=atan_bounds(F(1,239))
pi0,pi=16*l-4*q,16*h-4*p
def dist(x,y):
    return max(abs(x[1]-y[0]),abs(x[0]-y[1]))

def arc(mu):
    """Composite midpoint rule, |integrand''| < 200. Outward square roots."""
    need(F('.8')<=mu<=F('.84'))
    n,scale=65536,10**14
    a,b=mu.numerator,mu.denominator
    lo=hi=0
    for i in range(n):
        X,Y=2*i+1,2*n
        p,q=2*a*X*Y,b*(X*X+Y*Y)
        inner=isqrt(scale**2*(q*q-p*p)//(q*q))
        left=isqrt(2*scale**3//(scale+inner+1))
        right=1+isqrt(2*scale**3//(scale+inner))
        lo+=a*Y*Y*left//q
        hi+=1+a*Y*Y*right//q
    err=F(200,24*n*n)
    return F(lo,n*scale)-err,F(hi,n*scale)+err

# Machin identity for pi above. Enclose log 2 by exponential series.
LOG0,LOG=F('.69314718055'),F('.69314718057')
MU0,MU=F('.83311864'),F('.8331188')
T_WITNESS=F('2.62148')
NODES=[2,6,13,23,36,52,70,92,116,144,174,207,243,282,323,368,
       415,465,519,575,633,695,760,827,898,971,1047,1126,1208,1293,
       1380,1471,1564,1660,1759,1861,1966,2074,2185,2298,2414,2534,
       2656,2781,2908,3039,3173,3309,3448,3591,3736,3884,4034,4188,
       4345,4504,4666,4831,4999,5170,5344,5521,5700,5883,6068,6256,
       6447,6641,6838,7037,7240,7445]
# c, D, mu, h, M, sqrt(M) bound, coth(h) bound, log(N) bound, nodes.
ROWS=[
    ('.49',310,'.84','.699','3.27','1.81','1.66','10.77',5),
    ('.486',3000,'.834','.693','3.47','1.87','1.68','16',5),
    ('.485',25000,'.83322','.693','3.47','1.87','1.68','21',16),
    ('.48492499',10**8,'.8331188','.693','3.47','1.87','1.68','37',72),
]

def up(x):
    return F(-((-x*10**14)//1),10**14)

def check(row, nodes=NODES):
    c,D,mu,h,M,rootM,kernel,logN,m=row
    C,mu,h,M,rootM,kernel,logN=map(F,(c,mu,h,M,rootM,kernel,logN))
    N=C*D**2
    T2=4*mu/C
    T=root(T2)[1]
    a0,a=pi0**2/T2,pi**2/T2
    H=h*D/T
    need(N.denominator==1 and D>=310 and C>=F('.484') and F('.833')<mu<=F('.84'))
    need(M*(1-1/(6*C*C))>1 and M<rootM**2 and 0<h<=F('.699'))
    need(1-mu**2>F('.54')**2 and (mu*pi/4)**2*2/F('1.54')<F('.76')**2)
    need(exp_upper(F('1.52'))+1/exp_lower(F('1.52'))<2+4*mu)
    lo,_=arc(mu)
    need(lo>h and D*(lo-LOG)>1/C+F('.001') and exp_lower(F('.001'))>1+F(1,2**310))
    need((exp_lower(2*h)-1)*kernel>exp_lower(2*h)+1 and exp_lower(logN)>N)
    P=kernel*D*rootM*(10+2*logN)/(2*pi0*(N-1))
    need(H>82 and P<F('.101'))
    ks=nodes[:m]
    need(all(type(k) is int and k>=2 for k in ks))
    need(5<=m==len(ks) and ks[-1]/N<F('.001'))
    need((1-mu+F('.01')/(4*mu))/(2*mu)<F('.11'))
    def sample(k):
        return k*(1-1/N), k*(1+k/(2*N))
    u0,u=sample(1)
    S=[sample(k) for k in ks]
    A=[(a0*j*j,a*j*j) for j in range(1,m+1)]
    first=(m+1)**2
    need(u<min(a0,S[0][0]) and S[-1][1]<first*a0)
    v0,v=root(T2*u0)[0],root(T2*u)[1]
    need(pi/2<v0<v<pi0)
    f=u*trig(v0,1)[1]/v0
    R=F(1)
    for (s0,s),(aa,ab) in zip(S,A):
        f*=(1-u0/s)/(1-u/aa)
        R*=s/aa
    f,R=up(f),up(R)
    gap=1+trig(v,0)[0]
    for j,((s0,s),(aa,ab)) in enumerate(zip(S,A),1):
        y0,y=root(T2*s0)[0],root(T2*s)[1]
        delta=up(max(y-j*pi0,j*pi-y0))
        need(0<delta<1)
        # sinc(delta) is decreasing. Use its series at the largest distance.
        deriv=trig(delta,1)[0]/delta*(j*pi0)**2/(y*(j*pi+y))
        for k,((r0,r),(b0,b)) in enumerate(zip(S,A),1):
            if k<j:
                need(s0>max(r,b))
                deriv*=(s0/r-1)/(s/b0-1)
            elif k>j:
                need(s<min(r0,b0))
                deriv*=(1-s/r0)/(1-s0/b)
        need(deriv>0)
        gap-=up(f/(s0-u)/deriv*(1-trig(delta,0)[0]))
    L=2*f*R/(a0-u/first)
    B=u/(H**2-u)
    for s,b in zip(S,A):
        L*=1+dist(s,b)/(first*a0-s[1])
        B=(1+B)*(1+dist(s,b)/(H**2-s[1]))-1
    need(0<L<1 and B<F('.001') and pi**2*u/(4*H**2)<F('.0004'))
    need((1-F(".0004")/6)**2>F(".9998") and exp_lower(F(15))>10**6 and 2*h*D>15)
    eps=F(1,10**6)
    E=T*f*R*((1+B)*(exp_upper(P)+3*eps)/(1-eps)-1+B)/(H*F('.9998'))
    need(1-(T/(5*mu))**2/6>F('.93') and F('.93')**2-1/(first*a0)>F('.84'))
    need(2/mu < pi0 and trig(2/mu,1)[0]>F('.28')*(2/mu))
    need(F('.28')**2-25/F(D**2)>F('.078'))
    need(M/(8*C*F('.84'))<F('1.07') and M/(8*C*F('.078'))<12)
    need(pi0/F(".699")>F("4.49"))
    r=exp_lower(F("4.49"))
    need((F(9)/(r-1/r))**2<F(".011"))
    j2=int(D/(5*root(a)[1]))+1
    j3=int(2*D/pi)+1
    loss=up(L)*(F('1.07')/(3*a0*(m+F(1,2))**3)+12/(3*a0*(j2-F(1,2))**3)
                   +(M-1)*F('.011')/((j3-F(1,2))*F('.9998')))
    need(gap-E-loss>0)
    print(c,D,m,*(x*10**9//1 for x in (gap,-E,-loss,gap-E-loss)))

if __name__=="__main__":
    need(exp_upper(LOG0)<2<exp_lower(LOG))
    need(arc(MU0)[1]<LOG0<LOG<arc(MU)[0])
    need(4*MU0/T_WITNESS**2>F('.484924'))
    print("PASS phase root in (.83311864, .8331188)")
    print("c D m gap -edge -real net (floors in billionths)")
    for row in ROWS:
        check(row)
