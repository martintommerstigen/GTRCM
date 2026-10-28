#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
def witness(n,k):
 a=[0]
 for i in range(n-1): a.append(a[-1]^int(i!=k))
 assert (a[-1]^a[0])==int(n-1!=k)
 return tuple(a)
def gluing(n):
 if n%2==0:
  a=tuple(i%2 for i in range(n))
  return {a:Q(1,2),tuple(1-v for v in a):Q(1,2)}
 d={}
 for k in range(n):
  a=witness(n,k)
  for z in (a,tuple(1-v for v in a)):
   d[z]=d.get(z,Q(0))+Q(1,2*n)
 return d
def gate(n,i,state):
 r=state[0];m=list(state[1:]);j=(i+1)%n
 v=m[i];w=m[j];m[i]=v^r;m[j]=w^1^r
 return (v,)+tuple(m)
def inverse(n,i,state):
 nr=state[0];m=list(state[1:]);j=(i+1)%n
 r=m[i]^nr;m[i]=nr;m[j]=m[j]^1^r
 return (r,)+tuple(m)
out=[]
for n in range(3,23):
 d=gluing(n)
 assert sum(d.values())==1
 eq=[]
 for i in range(n):
  e=sum(p for x,p in d.items() if x[i]==x[(i+1)%n])
  eq.append(e)
  assert sum(p for x,p in d.items() if x[i]==0)==Q(1,2)
 if n%2:
  assert eq==[Q(1,n)]*n
  assert sum(eq)==1
 else: assert eq==[0]*n
 out.append(dict(n=n,odd=bool(n%2),total_TV=str(sum(eq)),max_TV=str(max(eq))))
 print('PASS',n,'minimum total correction',sum(eq),flush=True)
checked=0
for n in (3,4,5,6,7,8):
 for i in range(n):
  for z in product(range(2),repeat=n+1):
   assert inverse(n,i,gate(n,i,z))==z
   checked+=1
  for r in (0,1):
   z=gate(n,i,(r,)+(0,)*n)
   assert z[0]==0 and z[i+1]==r and z[1+(i+1)%n]==1^r
for r in (0,1):
 assert gate(3,0,(r,0,0,0))[1]!=gate(3,2,(r,0,0,0))[1]
d={'n_regimes':len(out),'regimes':out,'full_inverse_checks':checked,'quantum_derived':False}
f=Path(__file__).with_suffix('.json')
f.write_text(json.dumps(d,indent=2)+'\n')
print('PASS',len(out),'regimes',checked,'physical local joint reversible gate inverses',flush=True)
