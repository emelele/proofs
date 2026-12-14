"""Enumerate all proper gcd divisor sets using exact frequency multiplicities.
Independent of path normalization, first variation and the lab solvers."""
from itertools import product
from math import prod, gcd, isqrt, lcm

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def divisors(f):
    return sorted(prod(p**e for p,e in zip(f,ex)) for ex in product(*(range(v+1) for v in f.values())))

def phi(d,f):
    return prod(p-1 for p in f if d%p==0)*(d//prod(p for p in f if d%p==0))

def character(d,k,f,divisors_f):
    # Mobius inversion on the order d subgroup at frequency k.
    h=gcd(d,k)
    return sum(t*(-1)**sum((d//t)%p==0 for p in f)
               for t in divisors_f if h%t==0 and all((d//t)%(p*p) for p in f))

def exhaustive(f):
    n=prod(p**e for p,e in f.items())
    divisors_f=divisors(f)
    cols=[[phi(n//k,f)*character(n//g,k,f,divisors_f) for k in divisors_f] for g in divisors_f[:-1]]
    assert all(sum(c)==0 for c in cols)
    sums=[0]*len(divisors_f)
    best=0
    winners=set()
    for i in range(1,1<<len(cols)):
        mask=i^(i>>1)
        j=(i&-i).bit_length()-1
        col=cols[j]
        if mask>>j&1:sums=[a+b for a,b in zip(sums,col)]
        else:sums=[a-b for a,b in zip(sums,col)]
        energy=sum(map(abs,sums))
        if energy>best:
            best=energy
            winners.clear()
        if energy==best:winners.add(tuple(d for j,d in enumerate(divisors_f) if mask>>j&1))
    return best,winners

def prediction(f):
    n=2*prod(p**b for p,b in f.items())
    ds=divisors(f)
    scores={}
    for p,b in f.items():
        def power_norm(sign):
            total=0
            for i in range(b+1):
                val=sum(phi(p**j,f)*sign(j) for j in range(i+1))
                if i<b:val-=p**i*sign(i+1)
                total+=phi(p**(b-i),f)*abs(val)
            return total
        scores[p]=power_norm(lambda j:(-1)**j),sum(power_norm(lambda j:(j%2==r)*(-1)**(j//2)) for r in range(2))
    vals={p:r*prod(d for q,(d,_) in scores.items() if q!=p) for p,(_,r) in scores.items()}
    win=set()
    for p in f:
        if vals[p]!=max(vals.values()):continue
        for parity,a,b in product(range(2),(-1,1),(-1,1)):
            v={}
            for d in ds:
                ex={q:sum(d%q**i==0 for i in range(1,f[q]+1)) for q in f}
                z=ex[p]%2==parity
                v[d]=(a if z else b)*(-1)**(sum(ex.values())-ex[p]+ex[p]//2)
                v[2*d]=v[d] if z else -v[d]
            if v[1]==-1 and sum(phi(d,[2,*f])*s for d,s in v.items())>=0:
                win.add(tuple(sorted(n//d for d,s in v.items() if s==1)))
    return n//2+max(vals.values()),win

if __name__=='__main__':
    for f in [{101:1},{1009:3},{10007:1,10009:1},{10007:2,10009:1},
              {10007:1,10009:2},{10007:2,10009:2},{10007:1,10009:1,10037:1},
              {20011:4,20021:1},{20011:1,20021:4}]:
        assert all(map(prime,f))
        threshold=32*len(f)**2*prod(2*x+1 for x in f.values())*lcm(*f.values())
        assert min(f)>threshold
        actual=exhaustive({2:1,**f})
        assert actual==prediction(f)
        print(f,threshold,(1<<(len(divisors({2:1,**f}))-1))-1,actual[0],len(actual[1]))
