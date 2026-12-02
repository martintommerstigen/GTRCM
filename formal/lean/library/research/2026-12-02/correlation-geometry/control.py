from fractions import Fraction as F
from itertools import product
D=[(F(1),F(0)),(F(-1),F(0)),(F(0),F(1)),(F(0),F(-1))]
D += [(s*F(a,5),t*F(b,5)) for a,b in [(3,4),(4,3)] for s,t in product([-1,1],repeat=2)]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert all(dot(a,a)==1 for a in D)
t=F(7,5);n=0;above=0;mx=F(0)
for a,b,c,d in product(D,repeat=4):
 S=dot(a,c)+dot(a,d)+dot(b,c)-dot(b,d)
 M=sum((t*x-y-z)**2 for x,y,z in zip(a,c,d))+sum((t*x-y+z)**2 for x,y,z in zip(b,c,d))
 assert S*S<=8 and M==2*t*t+4-2*t*S
 above+=abs(S)>2;mx=max(mx,abs(S));n+=1
# Exact a+b*sqrt(2) arithmetic
mul=lambda x,y:(x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
h=(F(0),F(1,2))
assert mul(h,h)==(F(1,2),F(0))
assert tuple(4*x for x in h)==(F(0),F(2))
print('EXACT',n,'ABOVE_CLASSICAL',above,'MAX',mx,'SURD_WITNESS_PASS')
