from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
def C(m,n,u,v):return (((m-n)*u+2*n*v)/(m+n),(2*m*u+(n-m)*v)/(m+n))
def transfer(m,n):return 4*m*n/(m+n)**2
M=list(map(F,range(1,6)));V=list(map(F,range(-2,3)))
A=[(u,v) for u,v in product(V,repeat=2) if u>v]
ncheck=cancel=matched=two=0
for m,n in product(M,repeat=2):
 T=transfer(m,n)
 assert 0<T<=1 and (T==1)==(m==n)
 for (u,v),(a,b) in product(A,repeat=2):
  x,y=C(m,n,u,v);z,w=C(m,n,a,b)
  assert m*x+n*y==m*u+n*v
  assert m*x*x+n*y*y==m*u*u+n*v*v
  assert m*(x-z)**2+n*(y-w)**2==m*(u-a)**2+n*(v-b)**2
  assert (y==w)==(2*m*(u-a)+(n-m)*(v-b)==0)
  assert C(m,n,u+1,v+1)==(x+1,y+1)
  cancel+=u!=a and y==w
  ncheck+=1
  if v==b:
   assert n*(y-w)**2==T*m*(u-a)**2
   matched+=1
   for l,s in product(M,V):
    if min(y,w)<=s:continue
    out=C(n,l,y,s)[1];out2=C(n,l,w,s)[1]
    assert l*(out-out2)**2==transfer(n,l)*T*m*(u-a)**2
    two+=1
print('PAIR_CONTRAST',ncheck,'CANCELLATIONS',cancel,'MATCHED_RECEIVER',matched,'TWO_CONTACTS',two)
print('CANCEL',C(F(1),F(2),F(4),F(0)),C(F(1),F(2),F(3),F(2)))
print('EQUAL_ENERGY',C(F(1),F(1),F(1),F(-2)),C(F(1),F(1),F(-1),F(-2)))
maxerr=0;maxenergy=0
for m,n,k in product(range(1,4),range(1,4),[1,2]):
 w=np.sqrt(k*(1/m+1/n));t=np.linspace(0,np.pi/w,101);u=2.;v=-1.;cm=(m*u+n*v)/(m+n)
 a=solve_ivp(lambda t,z:[z[1]-z[2],-k*z[0]/m,k*z[0]/n],(0,t[-1]),[0,u,v],t_eval=t,rtol=1e-12,atol=1e-14,method='DOP853')
 q,U,W=a.y
 exact=np.array([(u-v)/w*np.sin(w*t),cm+n/(m+n)*(u-v)*np.cos(w*t),cm-m/(m+n)*(u-v)*np.cos(w*t)])
 err=np.max(abs(a.y-exact));en=np.max(abs((m*U**2+n*W**2+k*q**2)/2-(m*u*u+n*v*v)/2))
 assert np.min(q[1:-1])>0 and err<1e-9 and en<1e-9
 assert np.max(abs(np.array([U[-1],W[-1]])-C(m,n,u,v)))<1e-9
 maxerr=max(maxerr,err);maxenergy=max(maxenergy,en)
print('CONTINUOUS',18,'MAX_STATE_ERROR',maxerr,'MAX_ENERGY_ERROR',maxenergy)
print('PASS')
