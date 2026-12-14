"""Run with python and SymPy. No overlap formula used in the solver."""
import sympy as s
p=s.Symbol("p")
q=1-p

def race(v,w):
    states=sorted({x[:i] for x in (v,w) for i in range(len(x))})
    assert v not in w and w not in v
    A=s.eye(len(states))
    b=s.zeros(len(states),1)
    for i,x in enumerate(states):
        for bit,prob in [('1',p),('0',q)]:
            y=x+bit
            if y.endswith(v):
                b[i]+=prob
            elif not y.endswith(w):
                z=max((u for u in states if y.endswith(u)),key=len)
                A[i,states.index(z)]-=prob
    return s.factor(A.inv(method="DM").row(0).dot(b))

if __name__ == '__main__':
    for m in range(1,13):
        v,w='11'+'0'*m,'0'*(m+1)
        f=race(v,w)
        assert s.cancel(f+race(w,v)-1)==0
        a=p**2*sum(q**j for j in range(m+1))
        b=q-p**2*sum(q**j for j in range(1,m+1))
        assert s.cancel(f-a/(a+b))==0
        g=s.cancel(2*f-1)
        assert g.subs(p,s.Rational(1,3))<0
        assert (g.subs(p,s.Rational(1,2))>0)==(m>=2)
        if m==2:
            print('P =',f)
            for t in (s.Rational(2,5),s.Rational(9,20),s.Rational(1,2)):
                print(t,f.subs(p,t))
            print(s.nroots(s.fraction(g)[0]))
    print('passed for m=1..12 and reversed races')
