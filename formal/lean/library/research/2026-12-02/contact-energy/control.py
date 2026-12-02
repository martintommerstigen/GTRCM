from fractions import Fraction as F
from itertools import product
import numpy as np
D=list(product(map(F,[-1,0,1]),repeat=3))
dot=lambda b,x:sum(a*c for a,c in zip(b,x))
n=lambda x:dot(x,x)
count=0;dark=0;sharp=0
for b in D:
 S=n(b)
 if not S:continue
 for x in D:
  for y in D:
   A=dot(b,x);B=dot(b,y)
   xx=tuple(a-A/S*c for a,c in zip(x,b))
   yy=tuple(a-B/S*c for a,c in zip(y,b))
   assert dot(b,xx)==dot(b,yy)==0
   assert n(x)+n(y)==(A*A+B*B)/S+n(xx)+n(yy)
   assert A*A+B*B<=S*(n(x)+n(y))
   dx=tuple(2*a-3*c for a,c in zip(y,b));dy=tuple(-2*a for a in x)
   assert dot(b,dx)==2*B-3*S and dot(b,dy)==-2*A
   assert all(a-dot(b,dx)/S*c==2*z for a,c,z in zip(dx,b,yy))
   assert all(a-dot(b,dy)/S*c==-2*z for a,c,z in zip(dy,b,xx))
   dark+=A==B==0
   sharp+=n(xx)+n(yy)==0
   count+=1
print('EXACT',count,'DARK',dark,'FULL_BRIGHT',sharp)
for eps in [0,.1,.01,.001]:
 w=np.array([1.,1.+eps]); b=np.ones(2); c=w*b
 K=np.diag(np.r_[sum(b*b),w*w]); K[0,1:]=K[1:,0]=-c
 lam,U=np.linalg.eigh(K); om=np.sqrt(np.maximum(lam,0));om[lam<1e-12]=0
 z0=np.r_[0.,np.array([1.,-1.])/w]; coeff=U.T@z0
 t=np.linspace(0,20,2001)
 z=U@(coeff[:,None]*np.cos(om[:,None]*t))
 vel=U@(-coeff[:,None]*om[:,None]*np.sin(om[:,None]*t))
 E=(np.sum(vel**2,axis=0)+np.sum(z*(K@z),axis=0))/2
 peak=np.max(abs(vel[0]));err=np.max(abs(E-1))
 assert err<1e-12
 if eps==0:assert peak<1e-12
 else:assert peak>1e-5
 print('DETUNING',eps,'MAX_COLLECTIVE_SPEED',peak,'MAX_COLLECTIVE_ENERGY',peak**2/2,'ENERGY_ERROR',err)
print('PASS')
