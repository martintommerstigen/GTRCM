from itertools import product
from collections import Counter
F=(1,3,0,4,6,2,7,5)
G=(1,3,0,4,6,7,5,2)
S=list(product(range(8),(0,1),(0,1)))
def go(t,mode=1):
 x,a,m=t
 y=(G if mode and a else F)[x]
 z=m^(y&1)
 return (y,a^z,z)
def back(t,mode=1):
 y,b,z=t
 a=b^z
 law=G if mode and a else F
 return (law.index(y),a,z^(y&1))
for mode in (0,1):
 assert len({go(q,mode) for q in S})==32
 assert all(back(go(q,mode),mode)==q for q in S)
print("FULL REVERSE 32 PASS")
assert all(go((s,0,0),0)==go((s,0,0),1) for s in range(8))
print("SAME PREPARED ONE-CONTACT RESPONSES PASS")
for k in range(1,9):
 dist=[]
 for mode in (0,1):
  count=0
  for s in range(8):
   q=(s,0,0)
   for _ in range(k):q=go(q,mode)
   count+=q[0]&1
  dist.append(str(count)+"/8")
 print("event",k,"no-feedback",dist[0],"feedback",dist[1])
print("PASS")
def partkey(vec):
 d={};res=[]
 for x in vec:
  if x not in d:d[x]=len(d)
  res.append(d[x])
 return tuple(res)
def closedsize(mode):
 idx={s:i for i,s in enumerate(S)}
 p=partkey([s[0]&1 for s in S])
 for k in range(33):
  nxt=partkey([(p[i],p[idx[go(s,mode)]]) for i,s in enumerate(S)])
  if nxt==p:return len(set(p)),k
  p=nxt
 raise AssertionError("no closure")
for mode in (0,1):print("MODEL CLOSURE mode",mode,closedsize(mode))
