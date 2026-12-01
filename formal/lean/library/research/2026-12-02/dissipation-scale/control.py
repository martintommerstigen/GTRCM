from fractions import Fraction as F
from math import atan,pi,cos,sin,sqrt,isqrt
from itertools import product
def grid(n,z):
 d=F(1,n)
 return sum(d*z/(z*z+(k*d)**2) for k in range(1,n+1))
def mass(n):
 d=F(1,n)
 return sum(d/(k*d)**2 for k in range(1,n+1))
def check(n,z):
 d=F(1,n);g=grid(n,z);W=mass(n)
 assert 0<=g<=2*z/d
 assert 1/d<=W<=2/d
 err=atan(float(1/z))-float(g)
 assert -1e-12<=err<=float(d/z)+1e-12
 return g,W
ncheck=0
for n,z in product((1,2,4,8,16,32,64,128),map(F,('1/128','1/16','1/4','1','4'))):
 check(n,z);ncheck+=1
print('grid controls',ncheck)
for n in (4,16,64,256,1024,4096):
 a,W=check(n,F(1,isqrt(n)));b,V=check(n,F(1,n*n));assert W==V
 assert a>b
 print(n,'dense',float(a),'sparse',float(b),'static weight',float(W),'return period',2*pi*n)
 for t in (.5,1.,3.,8.,2*pi*n):
  K=sum(cos(k*t/n) for k in range(1,n+1))/n
  if t==2*pi*n:assert abs(K-1)<1e-12
  else:
   assert abs(K-sin(t)/t)<=abs(t)/n+1e-12
print('PASS 52 grid cases; exact finite static and sparse bounds; numeric arctan and kernel checks')
