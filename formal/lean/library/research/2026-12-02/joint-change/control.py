from itertools import product
S=list(product(range(2),repeat=2))
full=rev=pres=flip=0
full_models=[]
for m in range(1<<16):
 rows=[{t for j,t in enumerate(S) if m>>(4*i+j)&1} for i in range(4)]
 if not all({t[0] for t in row}=={0,1} and {t[1] for t in row}=={0,1} for row in rows):continue
 full+=1
 E={(s,t) for s,row in zip(S,rows) for t in row}
 if all((t,s) in E for s,t in E):rev+=1
 if all(s[0]^s[1]==t[0]^t[1] for s,t in E):pres+=1
 if all(s[0]^s[1]!=t[0]^t[1] for s,t in E):flip+=1
assert (full,pres,flip)==(7**4,1,1)
E=[{(s,t) for s,t in product(S,repeat=2) if ((s[0]^s[1])^(t[0]^t[1]))==h} for h in range(2)]
assert not E[0]&E[1] and len(E[0])==len(E[1])==8
checks=joint=0
for h in range(2):
 R=E[h]
 assert all((t,s) in R for s,t in R)
 assert {s for s,t in R}=={t for s,t in R}==set(S)
 for s,t in R:
  assert ((s[0]!=t[0]) != (s[1]!=t[1]))==bool(h)
  joint+=1
 for s,i,n in product(S,range(2),range(7)):
  for w in product(range(2),repeat=n):
   reachable={s}
   for a in w:
    reachable={t for u,t in R if u in reachable and t[i]==a}
   assert reachable
   checks+=1
print('RELATIONS',65536,'FULL_MARGINAL_ACCESS',full,'REVERSIBLE_FULL',rev,'PRESERVE_ALL_EDGES',pres,'FLIP_ALL_EDGES',flip)
print('SEPARATE_TRACE_CHECKS',checks,'JOINT_EDGE_CHECKS',joint,'PASS')
