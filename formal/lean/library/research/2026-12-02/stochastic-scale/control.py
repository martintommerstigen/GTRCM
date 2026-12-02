from fractions import Fraction as F
from itertools import product
D=[tuple(F(x,2) for x in a) for a in product(range(3),repeat=3) if sum(a)==2]
E=[tuple(F(x,2) for x in a) for a in product(range(3),repeat=2) if sum(a)==2]
P=((F(1),F(0)),(F(1),F(0)),(F(0),F(1)))
def push(p,K):return tuple(sum(p[i]*K[i][j] for i in range(len(p))) for j in range(len(K[0])))
def tv(a,b):return sum(abs(x-y) for x,y in zip(a,b))/2
count=0;exact=0;nonclose=0;sharp=0
for K in product(D,repeat=3):
 KP=tuple(push(row,P) for row in K)
 nonclose+=KP[0]!=KP[1]
 for G in product(E,repeat=2):
  PG=tuple(push(row,G) for row in P)
  errs=[tv(x,y) for x,y in zip(KP,PG)];eps=max(errs)
  exact+=eps==0
  i=errs.index(eps);p=tuple(F(j==i) for j in range(3))
  assert tv(push(push(p,K),P),push(push(p,P),G))==eps;sharp+=1
  for p0 in D:
   p=p0;q=push(p,P)
   for n in range(1,6):
    p=push(p,K);q=push(q,G)
    assert tv(push(p,P),q)<=n*eps
    count+=1
print('EXACT_STEPS',count,'EXACT_CLOSURES',exact,'ROW_ATTAINMENT',sharp,'FINE_KERNELS_WITH_FIBER_CONFLICT',nonclose)
K=((F(1),F(0),F(0)),(F(0),F(0),F(1)),(F(0),F(0),F(1)))
assert P[0]==P[1] and push(K[0],P)!=push(K[1],P)
print('SAME_RECORD_OBSTRUCTION',P[0],push(K[0],P),push(K[1],P))
