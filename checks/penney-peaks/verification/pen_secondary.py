"""Recompute the signed spectrum via the longest retained nonpure border.
No imports from the original implementation. Use Python with assertions enabled.
"""
from collections import defaultdict

def masses(K):
    out=defaultdict(int)
    def base(s,t):
        return 2*((1<<t)-(1<<s)-(1<<min(s,t)))
    for s in range(K):
        for t in range(K):
            out[base(s,t)]+=4**K>> (s+t+2)
    supersets=defaultdict(int)
    for j in range(K,0,-1):
        for word in range(1,1<<j):
            s=j-word.bit_length()
            t=(word&-word).bit_length()-1
            r=base(s,t)
            # P(this block matches) minus disjoint events that a longer block is maximal.
            amount=4**(K-j)-supersets.get((1<<j)|word,0)
            assert amount>0
            border_sum=1<<j
            for i in range(1,j):
                prefix=word>>(j-i)
                if prefix and prefix==word% (1<<i):
                    supersets[(1<<i)|prefix]+=amount
                    border_sum+=1<<i
            out[r]-=amount
            out[r-border_sum]+=amount
    assert min(out.values())>=0
    assert sum(out.values())==((1<<K)-1)**2
    assert all(d%4==0 or not c for d,c in out.items())
    return out


def check(K):
    scale=8**K
    mu=masses(K)
    positive=2*sum(c for r,c in mu.items() if r>0)
    print('alpha numerator and denominator',positive,4**K)
    J=defaultdict(int)
    for r in {abs(t) for t in mu if t}:
        for i in range(K):
            J[r*2**i]+=2**(K-i)*(mu[r]-mu[-r])
    ordered=sorted(r for r in J if J[r])
    assert [52,56,60,64]==[r for r in ordered if 52<=r<=64]
    totals=[0]
    for r in ordered:
        totals.append(totals[-1]+J[r])
    # At every possible right endpoint the two smallest earlier cumulative
    # sums yield the two largest interval weights ending there.
    low=[]
    best=[]
    for i,r in enumerate(ordered):
        low=sorted(low+[(totals[i],i)])[:2]
        best=sorted(best+[(totals[i+1]-v,ordered[j],r) for v,j in low],reverse=True)[:2]
    print('top two signed blocks',best,'scale',scale)
    target=J[56]+J[60]
    err=10*4**K
    assert best[0]==(target,56,60)
    assert best[1][0]<target-2*err
    assert 163726*scale<(target-err)*10**7<(target+err)*10**7<164109*scale
    assert 2677809*4**K<(positive-6*2**K)*10**7<(positive+6*2**K)*10**7<2678039*4**K

if __name__=='__main__':
    assert __debug__
    check(19)
