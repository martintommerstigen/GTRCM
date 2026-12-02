from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
def rhs(t,s,N,k):
 X,q,z=s[:3];v,p,u=s[3:6];Q=s[6:6+N];P=s[6+N:]
 r=z-(2+q)*X
 acc=-q*(q*q-1)+X*r
 if N:
  R=k*np.diff(np.r_[q,Q])
  acc+=R[0]
  A=np.r_[R[1:],0.]-R
 else:A=np.array([])
 return np.r_[v,p,u,-X+(2+q)*r,acc,-r,P,A]
def energies(s,N,k):
 X,q,z=s[:3];v,p,u=s[3:6];Q=s[6:6+N];P=s[6+N:]
 core=(v*v+p*p+u*u+X*X+(z-(2+q)*X)**2)/2+(q*q-1)**2/4
 chain=(np.sum(P*P,axis=0)+k*np.sum(np.diff(np.concatenate([q[None,...],Q],axis=0),axis=0)**2,axis=0))/2
 return core,chain
def run(N,k,sgn=-1,p=.9,v=.1,T=100,dt=.025,tol=2e-10):
 s=np.r_[0.,sgn,0.,v,p,0.,np.full(N,sgn),np.zeros(N)]
 ts=np.linspace(0,T,round(T/dt)+1)
 a=solve_ivp(lambda t,s:rhs(t,s,N,k),(0,T),s,t_eval=ts,rtol=tol,atol=tol/100,method='DOP853')
 assert a.success
 c,b=energies(a.y,N,k);E=sum(energies(s,N,k));err=max(abs(c+b-E));assert err<1e-7
 return ts,a.y,c,b,E,err
D=list(map(F,[-2,-1,0,1,2]));n=0
for X,q,z,v,p,u in product(D,repeat=6):
 r=z-(2+q)*X
 H=(v*v+p*p+u*u+X*X+r*r)/2+(q*q-1)**2/4
 assert v*(-X+(2+q)*r)+p*(-q*(q*q-1)+X*r)+u*(-r)+X*v+q*(q*q-1)*p+r*(u-(2+q)*v-X*p)==0
 if H<F(1,4):assert q!=0
 n+=1
print('EXACT',n,flush=True)
for N,k in [(0,0)]+[(N,k) for N in [8,32,128] for k in [.1,.4,1.]]:
 t,y,c,b,E,e=run(N,k)
 q=y[1];pos=np.flatnonzero(q>0);first=t[pos[0]] if len(pos) else None
 back=np.flatnonzero((np.arange(len(t))>pos[0])&(q<=0)) if len(pos) else []
 ret=t[back[0]] if len(back) else None
 good=(q>0)&(b>E-.25)
 runs=np.split(np.flatnonzero(good),np.where(np.diff(np.flatnonzero(good))>1)[0]+1)
 longest=max(map(len,runs))*.025
 print('WRITE',N,k,'first',first,'return',ret,'protected_samples',int(sum(good)),'longest_sample_span',max(0,longest-.025),'max_bath',max(b),'err',e,flush=True)
 if (N,k)==(32,.4):
  t2,y2,*_=run(N,k,tol=2e-12);print('REFINE',np.max(abs(y2[:6]-y[:6])),flush=True)
  end=y[:,-1].copy();end[3:6]*=-1;end[6+N:]*=-1
  rev=solve_ivp(lambda t,s:rhs(t,s,N,k),(0,100),end,rtol=2e-12,atol=2e-14,method='DOP853')
  target=y[:,0].copy();target[3:6]*=-1;target[6+N:]*=-1
  print('REVERSE',np.max(abs(rev.y[:,-1]-target)),flush=True)
for sgn in [-1,1]:
 t,y,c,b,E,e=run(32,.4,sgn=sgn,p=0,v=.001,T=2,dt=.01,tol=2e-12)
 assert np.all(sgn*y[1]>0)
 print('PROBE',sgn,'E',E,'v/v0',y[3,[50,100,200]]/.001,'max_q_delta',max(abs(y[1]-sgn)),'energyerr',e,flush=True)
print('PASS',flush=True)
