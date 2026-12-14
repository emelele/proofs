"""Brute-force the weighted family lemma for every monotone family up to 5 bits.
For a fixed f, its maximal cross-intersecting partner is g(B)=1-f(complement B).
"""
from itertools import product
def monotone(k):
    if not k:return [0,1]
    sub=monotone(k-1)
    return [x|(y<<(1<<(k-1))) for x in sub for y in sub if x&~y==0]
def check(k):
    n=2**k
    formulas=[]
    for f in monotone(k):
        formulas.append((f,sum(1<<j for j in range(n) if not (f>>(n-1-j))&1)))
    # Exact event bitsets indexed by monotone family.
    rows=[sum(((f>>j)&1)<<i for i,(f,g) in enumerate(formulas)) for j in range(n)]
    cols=[sum(((g>>j)&1)<<i for i,(f,g) in enumerate(formulas)) for j in range(n)]
    # Bit-sliced counters. Add an event to every family for which it occurs.
    def add(c,mask,amount):
        while amount:
            b=amount&-amount
            shift=b.bit_length()-1
            r=mask
            while r:
                c[shift],r=c[shift]^r,c[shift]&r
                shift+=1
            amount-=b
    for laws in product(range(3),repeat=k):
        allowed=[[0,1,2] if l==0 else [0,l] for l in laws]
        total=3**laws.count(0)*2**(k-laws.count(0))
        c=[0]*(total*k).bit_length()
        for i in range(k):
            bits=allowed.copy()
            bits[i]=[3]
            for sample in product(*bits):
                x=sum((z&1)<<j for j,z in enumerate(sample))
                y=sum((z>>1)<<j for j,z in enumerate(sample))
                add(c,rows[x]&cols[y],len(allowed[i]))
        tied=(1<<len(formulas))-1
        for bit in reversed(range(len(c))):
            if total>>bit&1:tied&=c[bit]
            else:assert not tied&c[bit]
        assert tied.bit_count()>=k
        if not any(laws):assert tied.bit_count()==k
    print(k,len(formulas),3**k,'passed')
if __name__=='__main__':
    for k in range(1,6):check(k)
