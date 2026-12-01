import sys,contextlib,io
from pathlib import Path
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
sys.path.insert(0,str(Path('../local-contact-transport').resolve()))
with contextlib.redirect_stdout(io.StringIO()):
 from control import wedge,swap,comp,has,H,run,A,B,m,f
ops=[(wedge,(u,v,w),1) for u,w in combinations(range(4),2) for v in range(4) if v not in (u,w)]
ops += [(swap,(u,v),1) for u,v in combinations(range(4),2)]
comps=[(comp,(u,v,w)) for u,v in combinations(range(4),2) for w in range(4) if w not in (u,v)]
s=(m,f,(0,1,0,0,0,0))
x,y=run(s,A),run(s,B)
assert x[:2]==y[:2] and x!=y
def calc(s,c):
 events=ops+[(fn,args,c) for fn,args in comps if c]
 total=sum(w for _,_,w in events)
 d={s:1};via1=other=0;rows=[]
 for n in range(1,7):
  nxt=Counter();via1*=total;other*=total
  for st,k in d.items():
   for fn,args,w in events:
    u=fn(st,*args);assert H(u)==H(s)
    if has(u[0],2,3):
     assert fn is wedge and args[0]==2 and args[2]==3
     if args[1]==1:via1+=w*k
     else:other+=w*k
    else:nxt[u]+=w*k
  d=nxt;den=total**n
  assert sum(d.values())+via1+other==den
  rows.append((F(via1,den),F(other,den),len(d)))
 return rows
for c in (0,1,2):
 a,b=calc(x,c),calc(y,c)
 print('comparator rate',c)
 for k,(p,q) in enumerate(zip(a,b),1):
  print(k,'A',p,'B',q,'delta_any',q[0]+q[1]-p[0]-p[1],'delta_via1',q[0]-p[0])
 if c==0:assert a==b
print('PASS')
