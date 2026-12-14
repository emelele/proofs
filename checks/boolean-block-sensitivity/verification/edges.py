"""Verify a nonnegative combination of edge and spectral inequalities.
No optimizer, external data or floating point. See the proof for the tail estimates.
"""
from pathlib import Path
from fractions import Fraction as F
import json
from math import factorial
from cardinal import I, sqrt, pi, cardinal

DEFAULT=Path(__file__).resolve().parents[1]/"results"/"edges.json"
TARGET=F(".473")

def need(ok):
    if not ok:
        raise ValueError("invalid edge certificate or insufficient margin")

def combine(data, K):
    N=data['N']
    need(type(N) is int and N>=2)
    a=[I(0)]*(N+1)
    b=[I(0)]*N
    c=I(0)
    for k,t,w in data['weights']:
        need(all(type(i) is int for i in [k,t,w]) and 0<=k<N and w>0 and t>=0)
        y=I(w)/10**10
        need(t<4)
        # p ± (q_k-q_{k+1})/2 ; 1-p ± (q_k+q_{k+1})/2.
        u,v=((1,-1),(-1,1),(-1,-1),(1,1))[t]
        a[k]+=u*y/2
        a[k+1]+=v*y/2
        b[k]+=y if t<2 else -y
        if t>=2:
            c+=y
    # Apply Rayleigh to one alternating chain of sign classes.
    for k,sign,w,z in data["cuts"]:
        need(all(type(i) is int for i in [k,sign,w]) and sign in (-1,1) and w>0)
        need(type(z) is list and k>=0 and 1<=len(z)<=N+1-k)
        need(all(type(i) is int and i>=0 for i in z))
        y=I(w)/10**22
        for i,v in enumerate(z):
            j=k+i
            sg=sign*(-1)**i
            mass=y*K*v*v
            c+=mass
            a[j]+=sg*mass
            if i+1<len(z):
                edge=y*sqrt(j+1)*v*z[i+1]
                b[j]-=2*edge
                a[j]-=sg*edge
                a[j+1]+=sg*edge
    # q(1)=-1. Choose its coefficient for an efficient interpolation bound.
    c-=a[1]+1
    a[1]=I(-1)
    return c,a,b

def upper(weights,T,S,K,is_q):
    N=len(weights)-1
    tab=cardinal(T,S,N)
    m=len(S)
    a,R=tab['a'],tab['R']
    A=a*(m+1)**2
    need(A.lo>=1600)
    uk=[w*f for w,f in zip(weights,tab['F'])]
    # For q subtract the cosine function, for p interpolate directly.
    base=I(0)
    if is_q:
        base=sum(w*tab['cos'][k] for k,w in enumerate(weights))
    active=[(k,t) for k,t in enumerate(uk) if t.l or t.h]
    for j,s in enumerate([0]+S):
        v=sum((t/(k-s) for k,t in active if k!=s),I(0))/tab['deriv'][j]
        if s<=N:
            v+=weights[s]
        if is_q:
            base+=(v if j==0 else abs(v))-v*tab['cos'][s]
        elif j==0:
            base+=v
        else:
            base+=I(0,min(F(1),(K/sqrt(s+1)).hi))*v
    # For X=A_j with j>m, sum R*w_k*F(k)/(1-k/X) lies in [moment ± err].
    moment=sum(uk,I(0))*R
    err=R*sum(abs(t)*k for k,t in enumerate(uk))/(A-N)
    if is_q:
        need(moment.hi+err.hi<0)
    fac=I(1)
    for i,s in enumerate(S,1):
        fac*=1+abs(s-a*i*i)/(A-s)
    L=2*(abs(moment)+err)*fac
    start=I(m)+I(1)/2
    # sum j^-r <= integral from m+1/2, by convexity.
    if is_q:
        tail=2*L/(3*a**2*start**3)
    else:
        # Alternating tails. U(x)=xP(x) at the point of interest.
        need(moment.lo-err.hi>0)
        e=F('.003')
        need(3*F('6.27')**2/(32*1599)<e)
        tail=(K+2*e)*L/(4*a*sqrt(a)*m**2)
    return base.hi,tail.hi

def check(data,target=TARGET):
    T,K=I(data['T']),I(data['K'])
    need(0<T.lo and T.hi<=F('2.66') and T.lo**2*target>4*F('.8331188'))
    need(0<K.lo and K.hi<=F('1.46') and 2*K.lo>=T.hi)
    need(data['J']==len(data['q_nodes']) and 2*data['J']==len(data['p_nodes']))
    # q overshoot and damped p estimate.
    D=F('2.66')**2
    need(D/(1-D/8)/32*F(1600,1599)<2)
    B=F('6.27')
    need(2*T.hi+24*pi.hi/80<B)
    need((B*sqrt(2).hi)**24<factorial(24))
    need(3*(1-B**2*(sqrt(3).hi-sqrt(2).lo)**2/8)>K.hi)
    c,q,p=combine(data,K)
    q0,qt=upper(q,T,data['q_nodes'],K,True)
    p0,pt=upper(p,T*2,data['p_nodes'],K,False)
    cost=c.hi+q0+p0
    slack=-cost-qt-pt
    print("edge rows",len(data["weights"]),"cuts",len(data["cuts"]),"T",data['T'],"K",data['K'])
    print("lower margin before tails, negative q and p tail costs, net (floor billionths)")
    print(*(int(x*10**9//1) for x in (-cost,-qt,-pt,slack)))
    need(slack>0)
    print("PASS strict upper bound on limsup",target)

if __name__=="__main__":
    check(json.loads(DEFAULT.read_text()))
