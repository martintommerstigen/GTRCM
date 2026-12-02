from fractions import Fraction as F
from itertools import product
K=list(map(F,[-100,-10,-2,-1,0,1,2,10,100]))
Z=[F(j,40) for j in range(41)]
R=list(map(F,['0','1/4','1/2','1','2']))
T=list(map(F,['1/10','1','10']))
def gate(k,z):
 s=k*(z-F(1,2));return F(1,2)+s/(1+s*s)
gates=secants=dilutions=distinct=0
for k,z in product(K,Z):
 p=gate(k,z);q=1-p
 assert 0<=p<=1 and 0<=q<=1
 assert (1-q)*z+p*(1-z)==p
 gates+=1
 h=z-F(1,2)
 if h:
  assert (p-F(1,2))/h==k/(1+k*k*h*h)
  secants+=1
 for r,s,total in product(R,R,T):
  dy=total*(r*(1-p)+s*p)-total*(r/2+s/2)
  assert dy==total*(s-r)*(p-F(1,2))
  if r==s:assert dy==0
  if r!=s and p!=F(1,2):assert dy!=0;distinct+=1
  dilutions+=1
# P=a+bz+cz², Q=d+ez+fz². Exact coefficient expansion.
poly=0
for a,b,c,d,e,f in product(map(F,[-1,0,1]),repeat=6):
 for z in [F(0),F(1,3),F(1,2),F(1)]:
  P=a+b*z+c*z*z;Q=d+e*z+f*z*z
  direct=(1-d+b-a)+2*(c-b-e)*z+3*(-c-f)*z*z
  assert direct==1-P-Q+(1-z)*(b+2*c*z)-z*(e+2*f*z)
  poly+=1
print('GATE_CHECKS',gates,'SECANTS',secants,'DILUTION_CHECKS',dilutions,'DISTINCT_TOTALS',distinct,'POLYNOMIAL_DERIVATIVES',poly)
print('PASS')
