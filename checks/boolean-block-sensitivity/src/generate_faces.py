"""Heuristic search for the §5A square certificate. Run from this directory.

OPENBLAS_NUM_THREADS=1 python -B generate_faces.py .46875 680 86 4 3 trial.json

The arguments give c, last layer, number of displaced Q nodes, final
iteration (counting from zero), mode 3, and destination. Each LP uses
truncated interpolation. Only the separate verifier proves a bound.
"""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import sys, warnings
from pathlib import Path
import json
from itertools import product
import generate_cuts473 as base
from scipy.linalg import eigh_tridiagonal
warnings.filterwarnings('ignore',message='Unrecognized options detected')
def solve(c,N,J,nit,mode):
    T=np.ceil(2*np.sqrt(.8331188/c)*10000)/10000
    K=T/2; base.T=T
    x=np.arange(N+1)
    Q,S=base.cardinal(x,T,J)
    R,Z=base.cardinal(x[:-1],2*T,2*J)
    h=(-1.)**np.arange(J+1)
    C=np.cos(T*np.sqrt(x))+Q@(h-np.cos(T*np.sqrt(S)))
    V=Q*h
    w=-V[1].copy()
    budget=-C[1]-1
    C[1]=-1;V[1]=0
    bounds=([(0,0)]+[(0,2)]*J+[(1,1)]+[(0,min(1,K/np.sqrt(t+1))) for t in Z[1:]]
             +[(-1,1)]*(N+1)+[(0,1)]*N)
    # a,b,d signs. b=0 denotes mixed middle signs.
    a,b,d=np.array(list(product([1,-1],[1,0,-1],[1,-1]))).T
    sizes=12*(N-1) if mode else 0
    begin=3*J+2
    nvar=len(bounds)+sizes+(4*J+2 if mode>=3 else 0)
    bounds += [(0,None)]*sizes
    if mode>=3:
        bounds+= [(0,min(.5,K/np.sqrt(k+1))) for k in Z]+[(0,min(1,2*K/np.sqrt(k+1))) for k in Z]
    obj=np.zeros(nvar);obj[:J+1]=w
    shape=(1,nvar)
    e=sparse.eye(nvar,format='csr')
    U=e[begin:begin+N+1];P=e[begin+N+1:begin+2*N+1]
    eq=[U+sparse.csr_matrix(V)@e[:J+1],P-sparse.csr_matrix(R)@e[J+1:begin]]
    right=[C,np.zeros(N)]
    cube=e[begin+2*N+1:begin+2*N+1+sizes]
    def moment(arr):return sparse.kron(sparse.eye(N-1),arr.reshape(1,-1),format='csr')@cube
    if mode:
        for arr,mat in [(a,U[:-2]),(b,U[1:-1]),(d,U[2:]),((1-a*b)/2,P[:-1]),((1-b*d)/2,P[1:])]:
            eq.append(moment(arr)-mat);right.append(np.zeros(N-1))
        eq.append(moment(np.ones(len(a))));right.append(np.ones(N-1))
    if mode>=3:
        # B=half probability of middle signs differing; r=probability diagonal endpoints disagree
        for obs,slots in [(0.5*(b==0),e[-4*J-2:-2*J-1]),(1.*(a!=d),e[-2*J-1:])]:
            eq.append(moment(obs)-sparse.csr_matrix(R[:-1])@slots)
            right.append(np.zeros(N-1))
    ub=[.5*(U[:-1]-U[1:])-P,.5*(U[1:]-U[:-1])-P,.5*(U[1:]+U[:-1])+P,-.5*(U[1:]+U[:-1])+P]
    rhs=[np.zeros(N),np.zeros(N),np.ones(N),np.ones(N)]
    def linear(z,mat):
        return sparse.csr_matrix(z.reshape(1,-1))@mat
    def add(mat,cons):
        ub.append(mat);rhs.append(np.array([cons]))
    if mode:
        one=moment(np.ones(len(a)))
        def stack(*rows):return sparse.vstack(rows,format='csr')
        def mul(scale,M):return sparse.diags(scale,dtype=float)@M
        stats={}
        for s in [1,-1]:
            up2=moment(((a==s)&(b==-s)).astype(float))
            down2=moment(((d==s)&(b==-s)).astype(float))
            cross=moment(((a==-s)&(d==-s))*((1+s*b)/2))
            M=stack(one[:1],one,one[:1])/2+s*U/2
            u=P/2+s*(U[:-1]-U[1:])/4
            dn=P/2+s*(U[1:]-U[:-1])/4
            # At center layer j, contributions of opposite sign from levels j-1 and j+1
            L=mul(x[1:-1],down2)+dn[1:]
            L=stack(dn[:1],L)
            H=mul(x[1:-1],up2)
            X=mul(np.sqrt(x[1:-1]*x[2:]),cross)
            stats[s]=(M,u,dn,L,H,X)
    tags=[(0,k,t,[]) for t in range(4) for k in range(N)]
    for it in range(nit+1):
        res=linprog(obj,sparse.vstack(ub),np.concatenate(rhs),sparse.vstack(eq),np.concatenate(right),bounds=bounds,method='highs-ipm',options={'primal_feasibility_tolerance':1e-8,'dual_feasibility_tolerance':1e-8,'threads':1,'run_crossover':'off'})
        if not res.success:raise RuntimeError(res.message)
        sol=res.x
        print(c,N,J,mode,it,round(res.fun-budget,8),len(ub),flush=True)
        assert len(tags)==len(res.ineqlin.marginals)
        if it==nit or (it>=4 and res.fun-budget>0):
            export(res,tags,N,J,T,K,S,Z,c,mode)
        if it==nit:break
        q,p=U@sol,P@sol
        for sign in [1,-1]:
            signs=sign*(-1)**x
            diag=-K*(1+signs*q)
            edges=np.sqrt(x[1:])*(p-signs[:-1]*np.diff(q)/2)
            _,eig=eigh_tridiagonal(diag,edges,select='v',select_range=(1e-6,500))
            for vec in eig.T:
                z=abs(vec);z[z<.0005]=0
                f=2*z[:-1]*z[1:]*np.sqrt(x[1:])
                t=-K*signs*z**2
                t[:-1]+=signs[:-1]*f/2;t[1:]-=signs[:-1]*f/2
                tags.append((1,0,sign,z))
                add(linear(t,U)+linear(f,P),K*(z@z))
        if not mode:continue
        for s in [1,-1]:
            M,u,dn,L,H,X=stats[s]
            # Test on inputs on levels 0..N-2 of sign -s
            diag=stack(e[:1]*0,H[:-1])+L[:-1]-K**2*stats[-s][0][:-2]
            for i in [0,1]:
                ds=diag[i::2];xs=X[i:-2:2]
                _,eig=eigh_tridiagonal(ds@sol,xs@sol,select='v',select_range=(1e-5,10000))
                for vec in eig.T:
                    z=abs(vec);z[z<.0005]=0
                    tags.append((2,i,s,z))
                    add(linear(z**2,ds)+linear(2*z[1:]*z[:-1],xs),0)
            if mode<2:continue
            # Gram of [1,sqrt(j) D,sqrt(j+1)U] over outputs at levels 1..N-2
            j=x[1:-2]
            down=mul(np.sqrt(j),dn[:-2])
            up=mul(np.sqrt(j+1),u[1:-1])
            mom=[M[1:-2],down,up,L[:-2],X[:-1],H[1:]]
            B=np.zeros((N-2,3,3))
            for (r,t),mat in zip(zip(*np.triu_indices(3)),mom):
                B[:,r,t]=B[:,t,r]=mat@sol
            values,vectors=np.linalg.eigh(B)
            rows,cols=np.where(values< -1e-6)
            if len(rows):
                v0,v1,v2=vectors[rows,:,cols].T
                tags.extend((3,int(k+1),s,v) for k,v in zip(rows,np.column_stack([v0,v1,v2])))
                ub.append(-sum(mul(y,mat[rows]) for y,mat in zip((v0*v0,2*v0*v1,2*v0*v2,v1*v1,2*v1*v2,v2*v2),mom)))
                rhs.append(np.zeros(len(rows)))
def export(res,tags,N,J,T,K,S,Z,c,mode):
    scale=10**14
    def rounded(x):
        return [int(round(v*scale)) for v in x]
    eq=res.eqlin.marginals[2*N+1:].reshape(-1,N-1)
    out=dict(T=str(T),K=str(K),N=N,J=J,q_nodes=list(map(int,S[1:])),p_nodes=list(map(int,Z[1:])),
             eq=[rounded(row) for row in eq[:5]]+[rounded(row) for row in eq[6:]],
             weights=[],ray=[],squared=[],gram=[],box=[])
    for (typ,k,s,z),mult in zip(tags,-res.ineqlin.marginals):
        if mult<1.e-13:continue
        if typ==0:
            out["weights"].append([k,s,int(round(mult*scale))])
        else:
            u=rounded(z*np.sqrt(mult))
            if not any(u):continue
            if typ==3:
                out["gram"].append([k,s,u]);continue
            l=next(i for i,v in enumerate(u) if v)
            r=len(u)-next(i for i,v in enumerate(reversed(u)) if v)
            if typ==1:out["ray"].append([l,int(s*(-1)**l),u[l:r]])
            else:out["squared"].append([k+2*l,s,u[l:r]])
    for i in range(2*N+1):
        col=3*J+2+i
        for sign,w in [(1,res.lower.marginals[col]),(-1,-res.upper.marginals[col])]:
            if w>1.e-13:out["box"].append([i,sign,int(round(w*scale))])
    dest=Path(sys.argv[6])
    dest.with_suffix('.tmp').write_text(json.dumps(out,separators=(',',':'))+'\n')
    dest.with_suffix('.tmp').replace(dest)

if __name__=="__main__":
    if len(sys.argv) != 7 or sys.argv[5] != '3':
        raise SystemExit(__doc__)
    solve(float(sys.argv[1]),*map(int,sys.argv[2:6]))
