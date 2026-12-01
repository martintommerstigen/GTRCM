from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import sqrt
# (lambda, coupling squared)
models=[[(F(4),F(4))],[(F(2),F(1,3)),(F(8),F(32,3))],[(F(1),F(1,2)),(F(4),F(3)),(F(9),F(2))]]
exact=0
for modes in models:
 for s in (F(0),F(1,8),F(1,4),F(1,2)):
  M=1+sum(c2/(l*(l-s)) for l,c2 in modes)
  Schur=F(1,2)+sum(c2/l for l,c2 in modes)-s-sum(c2/(l-s) for l,c2 in modes)
  assert Schur==F(1,2)-s*M
  for z in (F(1,4),F(1,2),F(1),F(2)):
   transform=sum((c2/l)*z/(z*z+l) for l,c2 in modes)
   assert transform/z==sum(c2/(l*(l+z*z)) for l,c2 in modes)
   assert transform/z<=sum(c2/l**2 for l,c2 in modes)
   exact+=1
print('exact harmonic/Laplace checks',exact)
for i,modes in enumerate(models):
 print('model',i,'M(0)',1+sum(c2/l**2 for l,c2 in modes),'derivative',sum(c2/l**3 for l,c2 in modes))
n=0;worst_r=worst_force=worst_E=0.
for i,modes in enumerate(models):
 lam=np.array([float(l) for l,_ in modes]);w=np.sqrt(lam);c=np.sqrt([float(a) for _,a in modes])
 k=len(lam);tau=.5
 def rhs(t,a):
  X,v=a[:2];r=a[2:2+k];u=a[2+k:]
  return np.r_[v,-tau*X+c@r,u-c/lam*v,-lam*r]
 def energy(a):
  X,v=a[:2];r=a[2:2+k];u=a[2+k:]
  return .5*(v*v+tau*X*X+u@u+(lam*r)@r)
 for relaxed in (True,False):
  r0=np.zeros(k) if relaxed else np.arange(1,k+1)*.13
  u0=np.zeros(k) if relaxed else -np.arange(1,k+1)*.07
  initial=np.r_[.4,.8,r0,u0]
  sol=solve_ivp(rhs,[0,8],initial,method='DOP853',rtol=2e-13,atol=2e-14,dense_output=True)
  assert sol.success
  er=ef=ee=0.
  for T in np.linspace(0,8,41):
   a=sol.sol(T);X,v=a[:2];r=a[2:2+k]
   free=r0*np.cos(w*T)+u0/w*np.sin(w*T)
   integ=np.array([quad(lambda t:sol.sol(t)[1]*np.cos(wj*(T-t)),0,T,epsabs=1e-11,epsrel=1e-11)[0] for wj in w])
   pred=free-c/lam*integ
   memforce=c@free-quad(lambda t:sol.sol(t)[1]*np.sum(c*c/lam*np.cos(w*(T-t))),0,T,epsabs=1e-11,epsrel=1e-11)[0]
   er=max(er,np.max(np.abs(r-pred)));ef=max(ef,abs(c@r-memforce));ee=max(ee,abs(energy(a)-energy(initial)));n+=1
  assert max(er,ef,ee)<1e-9
  worst_r=max(er,worst_r);worst_force=max(ef,worst_force);worst_E=max(ee,worst_E)
  print('model',i,'relaxed',relaxed,'max r residual',er,'force residual',ef,'energy residual',ee)
print('full-system checkpoints',n,'max',worst_r,worst_force,worst_E)
print('PASS')
