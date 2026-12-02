from fractions import Fraction as F
from itertools import product
from math import cos, sqrt
cs=[F(1,4),F(1),F(4)]
bs=list(map(F,range(-2,3)))
patterns=[(-1,-1,-1),(0,0,0),(2,2,2),(-1,0,2),(2,-1,0)]
ident=negative=passive=frequency=steps=0
for c,b in product(product(cs,repeat=3),product(bs,repeat=3)):
 g=[v/k for v,k in zip(b,c)]
 S=sum(v*v/k for v,k in zip(b,c))
 assert sum(k*r*r for k,r in zip(c,g))==S
 frequency+=1
 for K in [S-1,S,S+1]:
  if K<S:
   assert K/2+sum(k*r*r/2-v*r for k,v,r in zip(c,b,g))==-F(1,2)
   negative+=1
  else:passive+=1
  for x,y in product([-1,0,2],patterns):
   V=K*x*x/2+sum(k*r*r/2-v*x*r for k,v,r in zip(c,b,y))
   V2=(K-S)*x*x/2+sum(k*(r-z*x)**2/2 for k,r,z in zip(c,y,g))
   assert V==V2
   if K>=S:assert V>=0
   ident+=1
 K=S+1
 for x,t in product([.01,1.,2.],[0.,.01,.1,1.,3.,10.]):
  # m=1 in each mode; analytic oscillator step response
  Y=[float(r)*x*(1-cos(sqrt(float(k))*t)) for r,k in zip(g,c)]
  lhs=sum(v*v for v in Y);rhs=float(K)*x*x*t*t
  assert lhs<=rhs+1e-10*max(1,rhs)
  steps+=1
alias=0
for g in map(F,[-1000,-100,-10,-1,1,10,100,1000]):
 c=1/g**2;b=1/g
 assert c>0 and b/c==g and b*b/c==1
 for x,y in product(map(F,[-2,0,1]),repeat=2):
  assert x*x+c*y*y/2-b*x*y==x*x/2+(y/g-x)**2/2
  alias+=1
print('EXACT_SQUARE_COMPLETIONS',ident,'NEGATIVE_WITNESSES',negative,'PASSIVE_MODELS',passive,'FREQUENCY_BUDGETS',frequency,'ALIAS_CHECKS',alias,'NUMERICAL_STEP_CHECKS',steps)
print('PASS')
