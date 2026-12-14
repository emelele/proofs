"""Finite signed interval sums for the near-fair limiting measure."""
from collections import Counter


def base(s,t):
    return (2<<t)-(2<<s)-(2<<min(s,t))


def distribution(K):
    weights=Counter()
    for s in range(K):
        for t in range(K):
            weights[base(s,t)]+=1<<(2*K-s-t-2)
    for j in range(1,K+1):
        for bits in range(1,1<<j):
            w=f'{bits:0{j}b}'
            s,t=w.index('1'),w[::-1].index('1')
            d=base(s,t)-sum(1<<i for i in range(1,j)
                             if i>min(s,t) and w[:i]==w[-i:])
            weights[d]-=1<<(2*(K-j))
            weights[d-(1<<j)]+=1<<(2*(K-j))
    return weights


def spectrum(K):
    w=distribution(K)
    jumps=Counter()
    for d,c in w.items():
        if not d or not c:
            continue
        for a in range(K):
            jumps[abs(d)<<a]+=(c if d>0 else -c)<<(K-a)
    return jumps


def certify(K):
    # All limiting nonzero |d| are multiples of 4. Track the best contiguous
    # block different from [56,60], including the possibility of empty ends.
    jumps=spectrum(K)
    assert all(r%4==0 for r,v in jumps.items() if v)
    assert jumps[52]<0 and jumps[56]>0 and jumps[60]>0 and jumps[64]<0
    scale=1<<(3*K)
    winner=jumps[56]+jumps[60]
    # Competitors omit 56, omit 60, extend to 52, or extend to 64.
    def kadane(seq):
        best=run=0
        for d in seq:
            run=max(0,run+jumps[d])
            best=max(run,best)
        return best
    keys=sorted(jumps)
    omit=max(kadane([r for r in keys if r<=56]),kadane([r for r in keys if r>=60]))
    left=right=None
    for d in reversed([r for r in keys if r<=52]):
        if d==52:
            run=0
        run+=jumps[d]
        left=run if left is None else max(left,run)
    for d in [r for r in keys if r>=64]:
        if d==64:
            run=0
        run+=jumps[d]
        right=run if right is None else max(right,run)
    assert max(left,right)<0
    other=max(omit,winner+max(left,right))
    error=10<<(2*K)
    assert winner-other>2*error
    print('K, denominator, winner, runner-up, error:',K,scale,winner,other,error)
    print('scaled 56 and 60:',jumps[56],jumps[60])
    print('global maximum bounds x10^-7:',(winner-error)*10**7//scale,
          -(-(winner+error)*10**7//scale))
    # Positive fair scores count the all-zero up families per length.
    # Run tail probability <=2*2^-K, probability of any longer border <=2^-K.
    alpha=2*sum(v for d,v in distribution(K).items() if d>0)
    print('repair bounds x10^-7:',(alpha-6*(1<<K))*10**7//(1<<(2*K)),
          -(-(alpha+6*(1<<K))*10**7//(1<<(2*K))))


if __name__=='__main__':
    assert __debug__
    certify(19)
