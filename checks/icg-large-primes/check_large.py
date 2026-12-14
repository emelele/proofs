from itertools import product
from pathlib import Path
from enumerate_graphs import prediction, phi
f={100003:4,100019:1,100043:1}
n=2*100003**4*100019*100043
orders=[100003**i*100019**j*100043**k for i,j,k in product(range(5),range(2),range(2))]
rows=Path('large.txt').read_text().splitlines()
score=int(rows[-1].split()[-1])
win=set()
for line in rows[:-1]:
    _,value,word=line.split()
    assert int(value)+n//2==score and len(word)==len(orders)
    for rot in range(4):
        v={}
        for d,z in zip(orders,word):
            c=(int(z)+rot)%4
            v[d]=1 if c<2 else -1
            v[2*d]=v[d]*(-1)**c
        if v[1]==-1 and sum(phi(d,[2,*f])*w for d,w in v.items())>=0:
            win.add(tuple(sorted(n//d for d,w in v.items() if w==1)))
assert (score,win)==prediction(f)
print(score,len(win),'winning divisor set')
