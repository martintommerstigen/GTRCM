from fractions import Fraction as F
from itertools import product
from math import prod
rates=[F(k,4) for k in range(5)]
xs=list(map(F,range(-2,3)))
n=stationary=mix=reverse=invalid=0
for a,b,p,q,x,y in product(map(F,range(1,5)),map(F,range(1,5)),rates,rates,xs,xs):
 A=(1-p)*a+q*b;B=p*a+(1-q)*b
 assert A+B==a+b and A>=0 and B>=0
 if not A or not B:invalid+=1;continue
 X=((1-p)*a*x+q*b*y)/A
 Y=(p*a*x+(1-q)*b*y)/B
 assert (A*X+B*Y)/(A+B)==(a*x+b*y)/(a+b)
 assert Y-X==a*b/(A*B)*(1-p-q)*(y-x)
 n+=1
 if p*a==q*b:
  assert A==a and B==b and Y-X==(1-p-q)*(y-x)
  stationary+=1
 if p+q==1:assert X==Y;mix+=1
 if p+q>1 and x!=y:assert (Y-X)*(y-x)<0;reverse+=1
words=0
for l in range(7):
 for ds in product(rates,repeat=l):
  u=prod(1-d for d in ds)
  assert 0<=u<=1 and 1-sum(ds)<=u
  if sum(ds)<=F(1,2):assert u*u>=F(1,4)
  words+=1
pressure=comp=0
ws=list(map(F,['-1','0','1/3','1']))
for w,v,a,b,x,y in product(ws,ws,xs,xs,xs,xs):
 if a+b==0:continue
 P=w*x+v*y-(w*a+v*b)/(a+b)*(x+y)
 assert P==(v-w)*(a*y-b*x)/(a+b)
 if w==v:assert P==0
 pressure+=1
 if x+y==0:assert P==(v-w)*y;comp+=1
print('EXCHANGE',n,'ZERO_BACKGROUND_SKIPS',invalid,'STATIONARY',stationary,'COMPLETE_MIXING',mix,'SIGN_REVERSAL',reverse)
print('WORDS',words,'PRESSURE',pressure,'COMPENSATED',comp)
print('PASS')
