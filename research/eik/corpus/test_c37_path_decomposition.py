"""Independent exact path-count check for C37 (REP/DER, not physics)."""
from fractions import Fraction as F
from itertools import product

I=((F(0),F(53,100),F(45,100)),(F(53,100),F(0),F(37,100)),(F(45,100),F(37,100),F(0)))
B=((F(1,50),F(0),F(0)),(F(0),F(1,10),F(0)),(F(0),F(0),F(9,50)))
C=((F(0),F(1,100),F(1,100)),(F(1,100),F(7,100),F(2,100)),(F(1,100),F(2,100),F(15,100)))

def matrix(K):
    return [[I[i%3][j%3] if i//3==j//3 else K[i%3][j%3] for j in range(6)] for i in range(6)]

def contributions(P,n):
    out={}
    for path in product(range(6),repeat=n+1):
        if path[0]//3 != path[-1]//3: continue
        k=sum(path[t]//3!=path[t+1]//3 for t in range(n))
        v=F(1,6)
        for t in range(n): v*=P[path[t]][path[t+1]]
        out[k]=out.get(k,F(0))+v
    return out

p,q=matrix(B),matrix(C)
for n in (0,1,2):
    assert sum(contributions(p,n).values())==sum(contributions(q,n).values())
a,b=contributions(p,3),contributions(q,3)
assert a[0]==b[0]==F(18369,25000)
assert a[2]==F(151,5000)
assert b[2]==F(11437,375000)
assert b[2]-a[2]==F(14,46875)
print("C37 exact path decomposition: PASS")
