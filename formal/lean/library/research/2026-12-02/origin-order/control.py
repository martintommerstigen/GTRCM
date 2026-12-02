from itertools import product
from fractions import Fraction as F
V=list(product([False,True],repeat=2))
edges=list(product(range(4),repeat=2))
def entry(i,j,k):return not V[i][k] and V[j][k]
strict=joint=bothstrict=bothtarget=coentry=reachchecks=0
for m in range(1<<16):
 E=[(i,j) for k,(i,j) in enumerate(edges) if m>>k&1]
 b=[all(not entry(i,j,k) or V[i][1-k] for i,j in E) for k in (0,1)]
 t=[all(not entry(i,j,k) or V[j][1-k] for i,j in E) for k in (0,1)]
 for k in (0,1):
  assert b[k]==all(not (not V[i][k] and not V[i][1-k] and V[j][k]) for i,j in E)
  strict+=1
 if all(b):
  bothstrict+=1
  reachable={0}
  while True:
   nxt=reachable|{j for i,j in E if i in reachable}
   if nxt==reachable:break
   reachable=nxt
  assert reachable=={0}
  reachchecks+=1
 if all(t):
  bothtarget+=1
  assert all(entry(i,j,0)==entry(i,j,1) for i,j in E if i==0)
  coentry+=((0,3) in E)
 joint+=sum(entry(i,j,0) and entry(i,j,1) for i,j in E)
wall=scaled=positive=0
for n,s,d,r in product(range(9),map(F,[1,2,3]),map(F,[-2,-1,0,1,2,3]),[F(1,10),F(1,2),F(1),F(2),F(10)]):
 D=r**n*((n+1)*s-d*r)
 assert (D<0)==(d*r/((n+1)*s)>1)
 if D<0:assert d>0;positive+=1
 if d>0:assert (D<0)==((n+1)*s/d<r)
 wall+=1
 for c in [F(1,7),F(1),F(7),F(1000)]:
  D2=(c*r)**n*((n+1)*(c*s)-d*(c*r))
  assert D2==c**(n+1)*D and (D2<0)==(D<0)
  scaled+=1
print('RELATIONS',1<<16,'STRICT_EQ_CHECKS',strict,'BOTH_STRICT',bothstrict,'REACHABILITY_CHECKS',reachchecks,'BOTH_TARGET',bothtarget,'WITH_COENTRY',coentry,'COENTRY_EDGE_INSTANCES',joint)
print('WALL_CASES',wall,'NEGATIVE_DERIVATIVE',positive,'RESCALINGS',scaled)
print('PASS')
