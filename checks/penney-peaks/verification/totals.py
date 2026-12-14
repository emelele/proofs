"""Count all three levels by shortest forbidden border. See results/levels.md."""
from functools import cache
from itertools import product
from math import comb


def choose(n,k):
    if k is None:
        return 2**n
    return comb(n,k) if 0<=k<=n else 0


@cache
def good(n,s,t,k=None,allow=False):
    """Count words with exact initial and terminal zero runs s,t. Optional k zeros.
    Every proper border must be pure zeros, except that allow admits length t+1
    when s=0. At least one 1 is required.
    """
    assert not allow or s==0
    size=n-s-t
    if size<1 or (k is not None and not s+t<=k<n):
        return 0
    total=choose(max(0,size-2),None if k is None else k-s-t)
    for j in range(s+t+1+int(allow),n):
        gap=n-2*j
        if gap<0 and -gap>min(s,t) and not (allow and -gap==t+1):
            continue
        def blocks(i):
            count=good(j,s,t,i,allow)
            if gap<0 and allow:
                count-=good(j,s,t,i,False)
            return count
        if k is None:
            total-=blocks(None)*choose(max(0,gap),None)
        elif gap>=0:
            for i in range(max(s+t,(k-gap+1)//2),min(j-1,k//2)+1):
                total-=blocks(i)*choose(gap,k-2*i)
        else:
            repeated=t if allow else -gap
            if (k+repeated)%2==0:
                total-=blocks((k+repeated)//2)
    assert total>=0,(n,s,t,k,allow)
    return total


def baseline(n):
    answer=0
    for l in range(2,n+1):
        for s in range((l-2)//2+1):
            for t in range(s+1,min(l-s,l-1)):
                answer+=good(l,s,t)*(1 if t==s+1 else 2)
    return answer


def switches(n,k):
    up=good(n,0,2,k)
    down=good(n,1,0,k)+good(n,1,1,k)
    for t in range(k+1):
        down+=good(n,0,t,k,True)-good(n,0,t,k)
    return up,down


def levels(n,k):
    assert 3<=k<=n//2-1
    f=baseline(n)
    for i in range(k):
        up,down=switches(n,i)
        f+=down-up
    up,down=switches(n,k)
    return f+down-up,f+down,f


def brute(n):
    tables={}
    for bits in product('01',repeat=n):
        w=''.join(bits)
        if '1' not in w:
            continue
        s=w.index('1')
        t=w[::-1].index('1')
        k=w.count('0')
        unusual={i for i in range(1,n) if w[:i]==w[-i:] and '1' in w[:i]}
        for allow in ([False,True] if s==0 else [False]):
            if unusual-({t+1} if allow else set()):
                continue
            for z in [None,k]:
                key=s,t,z,allow
                tables[key]=tables.get(key,0)+1
    for s in range(n):
        for t in range(n-s):
            for i in [None,*range(n)]:
                for allow in ([False,True] if s==0 else [False]):
                    assert good(n,s,t,i,allow)==tables.get((s,t,i,allow),0),(n,s,t,i,allow)


if __name__=='__main__':
    assert __debug__
    for l in range(1,16):
        brute(l)
    print('All run, content and allowed-border classes passed through length 15.')
    for n,k in [(12,5),(16,6),(64,31),(100,49),(128,63)]:
        a,b,c=levels(n,k)
        print(n,k,a,b,c,'up',b-a,'down',b-c,flush=True)
