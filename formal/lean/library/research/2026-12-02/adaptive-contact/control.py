from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
def rhs(t,s,clamp=False):
 X,q,z1,z2,v,p,u1,u2=s
 r1=z1-X;r2=z2-q*X
 return np.array([v,0 if clamp else p,u1,u2,r1+q*r2,0 if clamp else -q+X*r2,-r1,-r2])
def E(s):
 X,q,z1,z2,v,p,u1,u2=s
 return (v*v+p*p+u1*u1+u2*u2+q*q+(z1-X)**2+(z2-q*X)**2)/2
def initial(z2,u2):
 return np.array([0,0,0,z2,1,0,0,u2],float)
def integrate(s,clamp=False,tol=1e-11):
 return solve_ivp(lambda t,s:rhs(t,s,clamp),(0,10),s,t_eval=np.linspace(0,10,1001),rtol=tol,atol=tol/100,method='DOP853')
D=list(map(F,[-2,-1,0,1,2]));n=0
for X,q,z1,z2,v,p,u1,u2 in product(D,repeat=8):
 r1=z1-X;r2=z2-q*X
 fx=r1+q*r2;fq=-q+X*r2
 assert v*fx+p*fq+q*p+u1*(-r1)+r1*(u1-v)+u2*(-r2)+r2*(u2-q*v-X*p)==0
 h=F(1,3)
 assert (z1-X-h)+q*(z2-q*(X+h))-fx==-(1+q*q)*h
 n+=1
print('EXACT',n)
sol={}
for name,s in [('A',initial(1,0)),('B',initial(0,1)),('empty',initial(0,0))]:
 for clamp in ([False,True] if name!='empty' else [False]):
  a=integrate(s,clamp);b=integrate(s,clamp,1e-13)
  err=max(abs(E(a.y)-E(s))); delta=np.max(abs(a.y-b.y));assert err<1e-8 and delta<1e-8
  end=a.y[:,-1].copy();end[4:]*=-1;rev=integrate(end,clamp,1e-13).y[:,-1];target=s.copy();target[4:]*=-1
  re=np.max(abs(rev-target));assert re<1e-7
  sol[name,clamp]=a.y
  print(name,'clamp',clamp,'energy error',err,'refinement',delta,'reversal',re)
  for i in [50,100,200,500,1000]:
   X,q,z1,z2,v,p,u1,u2=a.y[:,i]
   print('t',i/100,'q',q,'S',1+q*q,'X',X,'F',z1-X+q*(z2-q*X))
assert np.max(abs(sol['A',True][0]-sol['B',True][0]))<1e-8
assert np.max(abs(sol['empty',False][1]))<1e-10
assert abs(sol['A',False][1,100]-sol['B',False][1,100])>0.01
print('PASS')
