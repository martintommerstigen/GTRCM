import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from control import transfer,thermal
import numpy as np
from math import pi
# Re-preparing spins means replacing the spin subsystem, not merely hiding it.
# Diagonal phonon population after tracing spins, for thermal inputs.
def evolve_reset(p,N,t):
 out=np.zeros_like(p)
 for n,w in enumerate(p):
  if w==0:continue
  q=transfer(N,n,t)
  for k,v in enumerate(q):out[n-k]+=w*v
 return out
p=2.**(-np.arange(80,dtype=float)-1)
n=np.arange(len(p))
for N in (2,4,19,91):
 r1=evolve_reset(p,N,pi/2)
 r2=evolve_reset(r1,N,pi/2)
 r3=evolve_reset(r2,N,pi/2)
 reuse=sum(w*np.dot(j-np.arange(len(q)),q) for j,w in enumerate(p) for q in [transfer(N,j,pi)])
 for a in (r1,r2,r3):assert abs(sum(a)-1)<1e-12
 assert np.dot(n,r3)<=np.dot(n,r2)<=np.dot(n,r1)<=1
 print(N,'one',np.dot(n,r1),'two reset',np.dot(n,r2),'three reset',np.dot(n,r3),'two no reset',reuse)
# Distinct histories with same expectation: mean 1 but different occupation distribution.
for N in (4,19,91):
 for name,p2 in [('n=1',[0,1,0]),('0/2',[.5,0,.5]),('0/4',[.75,0,0,0,.25])]:
  r=evolve_reset(np.array(p2),N,pi/2)
  print(N,name,'initial mean',np.dot(np.arange(len(p2)),p2),'residual',np.dot(np.arange(len(p2)),r))
print('PASS')
