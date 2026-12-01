import sys,contextlib,io
from pathlib import Path
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
sys.path.insert(0,str(Path('../local-contact-transport').resolve()))
with contextlib.redirect_stdout(io.StringIO()):
 from control import wedge,swap,comp,has,H,run,A,B,m,f
ops=[(wedge,(u,v,w)) for u,w in combinations(range(4),2) for v in range(4) if v not in (u,w)]
ops += [(swap,(u,v)) for u,v in combinations(range(4),2)]
ops += [(comp,(u,v,w)) for u,v in combinations(range(4),2) for w in range(4) if w not in (u,v)]
assert len(ops)==30
s=(m,f,(0,1,0,0,0,0))
x,y=run(s,A),run(s,B)
assert x[:2]==y[:2] and x!=y
N=24;D=180
from functools import lru_cache
@lru_cache(None)
def nexts(st):
 t=Counter();v=0;o=0
 for fn,args in ops:
  u=fn(st,*args);assert H(u)==H(st)
  if has(u[0],2,3):
   assert fn is wedge
   if args[1]==1:v+=1
   else:o+=1
  else:t[u]+=1
 return t,v,o
def calc(s,scale,co):
 d={s:1};v=o=clock=0
 for n in range(1,N+1):
  nxt=Counter();v*=D;o*=D;clock*=D
  for st,k in d.items():
   c=scale(st)
   kstep=3 if co or c==1 else 4
   mark=D-30*kstep
   t,vi,oi=nexts(st)
   v+=k*kstep*vi;o+=k*kstep*oi;clock+=k*mark
   for u,mul in t.items():nxt[u]+=k*kstep*mul
  d=nxt
  assert v+o+clock+sum(d.values())==D**n
 den=D**N
 return F(v,den),F(o,den),F(clock,den),F(sum(d.values()),den)
for name,st in [('A',x),('B',y)]:
 base=calc(st,lambda _:1,False)
 local=calc(st,lambda s:1+int(s[1][0]>0),False)
 fast=calc(st,lambda _:2,False)
 co=calc(st,lambda s:1+int(s[1][0]>0),True)
 assert base==co
 assert base[0]<=local[0]<=fast[0] and base[1]<=local[1]<=fast[1]
 assert base[0]+base[1]+base[3]<local[0]+local[1]
 assert local[0]+local[1]+local[3]<fast[0]+fast[1]
 for label,r in [('base',base),('local scale',local),('uniform double',fast),('co-scale',co)]:
  assert r[3]<=F(2,3)**N
  print(name,label,'total interval',float(r[0]+r[1]),float(r[0]+r[1]+r[3]),'via1',float(r[0]),'tail',float(r[3]))
  print('exact',*[str(z) for z in r])
print('cached states',nexts.cache_info(),'PASS')
