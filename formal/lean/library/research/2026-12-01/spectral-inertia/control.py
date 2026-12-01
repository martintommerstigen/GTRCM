from fractions import Fraction as F
from itertools import product
from math import sqrt
def response(s,x):return 1/(1-s*x)
weights=[tuple(F(i,4) for i in v) for v in product(range(5),repeat=3) if sum(v)==4]
xx=[F(1,8),F(1,4),F(1,2),F(1)]
ss=[F(0),F(1,8),F(1,4),F(1,2),F(3,4)]
n=strict=equal=0
for p,x,s in product(weights,product(xx,repeat=3),ss):
 a=sum(w*v for w,v in zip(p,x))
 var=sum(w*(v-a)**2 for w,v in zip(p,x))
 assert var==sum(w*v*v for w,v in zip(p,x))-a*a
 delta=sum(w*response(s,v) for w,v in zip(p,x))-response(s,a)
 assert delta==sum(w*s*s*(v-a)**2/((1-s*a)**2*(1-s*v)) for w,v in zip(p,x))
 lo=s*s*var/(1-s*a)**2
 hi=lo/(1-s*max(x))
 assert 0<=lo<=delta<=hi
 assert (delta>0)==(s!=0 and var>0)
 n+=1;strict+=delta>0;equal+=delta==0
print('exact spectral cases',n,'strict',strict,'equal',equal)
models=[[(F(4),F(4))],[(F(2),F(1,3)),(F(8),F(32,3))]]
tau=F(1,2)
bounds=[]
for modes in models:
 W=sum(c/l**2 for l,c in modes)
 A=sum(c/l**3 for l,c in modes)
 B=sum(c/l**4 for l,c in modes)
 assert W==F(1,4) and A==F(1,16)
 def M(s):return 1+sum(c/(l*(l-s)) for l,c in modes)
 lo=F(0);hi=tau/(1+W)
 assert hi<min(l for l,c in modes) and hi*M(hi)>=tau
 for _ in range(80):
  mid=(lo+hi)/2
  if mid*M(mid)<tau:lo=mid
  else:hi=mid
 assert lo*M(lo)<=tau<=hi*M(hi)
 bounds.append((lo,hi))
 print('W,A,B',W,A,B,'root interval',float(lo),float(hi),'width',float(hi-lo),'omega',sqrt(float((lo+hi)/2)))
assert bounds[1][1]<bounds[0][0]
print('PASS exact strict soft-root separation')
