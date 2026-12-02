from fractions import Fraction as F
from itertools import product
checks=aliases=budgetchecks=excluded=0
for d in range(2,6):
 pairs=[]
 for i,j,si,sj in product(range(d),range(d),[-1,1],[-1,1]):
  if i!=j:pairs.append(([F(si*(k==i)) for k in range(d)],[F(sj*(k==j)) for k in range(d)]))
 pairs.append(([F(3,5),F(4,5)]+[F(0)]*(d-2),[F(-4,5),F(3,5)]+[F(0)]*(d-2)))
 for (n,t),p,q,g,z in product(pairs,[-2,0,2],[-2,0,2],[0,1,3],map(F,[-1,-.5,0,.5,1])):
  v=sum(n[i]*p*(i==j)*t[j] for i in range(d) for j in range(d))
  e=sum(n[i]*(q*(i==j)+g*z*(n[i]*t[j]+t[i]*n[j]))*t[j] for i in range(d) for j in range(d))
  assert v==0 and e==g*z and ((v==e)==(g*z==0))
  checks+=1;aliases+=v==e
  for E in [F(0),F(1,8),F(1,2),F(2)]:
   u=g*z*z/2
   if u<=E:
    assert (g*z)**2<=2*g*E
    if E==0 and g>0:assert z==0
    budgetchecks+=1
   elif z!=0:excluded+=1
print('CONTRACTIONS',checks,'ALIASES',aliases,'ADMITTED_BUDGET_CHECKS',budgetchecks,'EXCLUDED_NONZERO',excluded)
print('PASS')
