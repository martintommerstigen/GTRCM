from itertools import product
rect=obs=0
for m in range(512):
 R={(x,y) for x,y in product(range(3),repeat=2) if m>>(3*x+y)&1}
 L={x for x,y in R};T={y for x,y in R}
 full=R==set(product(L,T))
 rows=all({y for a,y in R if a==x}=={y for a,y in R if a==z} for x,z in product(L,repeat=2))
 cols=all({x for x,a in R if a==y}=={x for x,a in R if a==z} for y,z in product(T,repeat=2))
 W=[(x,u,y,v) for (x,y),(u,v) in product(R,repeat=2) if (x,v) not in R]
 assert full==rows==cols== (not W)
 Rt={(y,x) for x,y in R}
 assert bool(W)==any((v,x) not in Rt for (x,y),(u,v) in product(R,repeat=2))
 for x,u,y,v in W:
  assert (u,v) in R and (x,v) not in R and (x,y) in R
 rect+=full;obs+=len(W)
triple=fullpair=incomplete=context=exclusions=0
V=list(product(range(2),repeat=3));all2=set(product(range(2),repeat=2))
for m in range(256):
 C={t for i,t in enumerate(V) if m>>i&1}
 p=[{(t[i],t[j]) for t in C} for i,j in [(0,1),(0,2),(1,2)]]
 if all(t==all2 for t in p):
  fullpair+=1
  if len(C)<8:incomplete+=1
 rows=[{(x,y) for h,x,y in C if h==k} for k in range(2)]
 if all({x for x,y in R}=={0,1} and {y for x,y in R}=={0,1} for R in rows) and rows[0]!=rows[1]:
  context+=1
  for h in range(2):
   for x,y in rows[1-h]-rows[h]:
    assert x in {a for a,b in rows[h]} and y in {b for a,b in rows[h]}
    exclusions+=1
 triple+=1
print('BINARY_RELATIONS',512,'RECTANGULAR',rect,'OBSTRUCTION_WITNESSES',obs)
print('TRIPLE_RELATIONS',triple,'ALL_PAIRWISE_FULL',fullpair,'INCOMPLETE_TRIPLES',incomplete,'CONTEXT_DIFFERENT_FULL_MARGINS',context,'CONTEXT_EXCLUSIONS',exclusions)
print('PASS')
