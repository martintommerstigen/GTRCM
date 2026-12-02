from itertools import product
from fractions import Fraction as F
from collections import Counter
n=eq=interval=0
for p in product(range(4),repeat=3):
 if not any(p):continue
 for r in product(map(F,[.25,.5,1,2,4]),repeat=3):
  M=[sum(F(w)*x**k for w,x in zip(p,r)) for k in range(9)]
  for k in range(7):
   A,B,C=M[k:k+3];m=B/A;gap=A*C-B*B
   assert gap>=0 and gap==A*sum(w*x**k*(x-m)**2 for w,x in zip(p,r))
   assert (gap==0)==(len({x for w,x in zip(p,r) if w})==1)
   eq+=gap==0;n+=1
   for e in [F(0),F(1,10)]:
    U=A+e;V=C+e;L=max(0,B-e)
    assert L*L<=U*V
    interval+=1
stiff=0
for q,x,eps in product(map(F,[0,.01,.1,1,10]),map(F,[.1,.5,1,2,10]),map(F,[0,.01,.1,1])):
 # exact decimal rather than binary fractions
 q,x,eps=map(lambda y:F(str(float(y))),(q,x,eps))
 r=q*x*x
 if r<=eps:assert q<=eps/(x*x)
 assert (r<=eps)==(q<=eps/(x*x))
 stiff+=1
extra=0
for p,s in product(product(range(5),repeat=3),map(F,[1,2,3,4])):
 if 1+sum(p)<=s*s:
  assert all(x<=s*s-1 for x in p)
 extra+=1
def lin(m,v):
 return ((m&3) if v&1 else 0)^((m>>2) if v&2 else 0)
maps=0
for a,b in product(range(16),repeat=2):
 assert lin(b,lin(a,0))==0
 for source in range(1,4):assert lin(a,0)^source!=0
 maps+=1
print('MOMENT_CHECKS',n,'EQUALITY',eq,'INTERVAL',interval,'STIFF',stiff,'EXTRA',extra,'LINEAR_MAP_PAIRS',maps)
print('PASS')
