from itertools import combinations
import numpy as np
import sympy as sp
from scipy.optimize import brentq
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'originals'))
from emergent_capacity import cap,avail,C0,RHO,D,U,V
def cycle(n):return [(i,(i+1)%n) for i in range(n)]
def complete(n):return list(combinations(range(n),2))
def bipartite(n):return [(i,n+j) for i in range(n) for j in range(n)]
graphs=[(f'C{n}',n,cycle(n)) for n in range(3,13)]
graphs += [(f'K{n}',n,complete(n)) for n in range(3,9)]
graphs += [(f'K{n},{n}',2*n,bipartite(n)) for n in range(2,7)]
for name,n,edges in graphs:
 m=len(edges);B=sp.zeros(n,m)
 for j,(a,b) in enumerate(edges):B[a,j]=B[b,j]=1
 degs=list(B*sp.ones(m,1));assert len(set(degs))==1
 deg=int(degs[0]);rank=B.rank();basis=B.nullspace()
 z=brentq(lambda z:avail(deg*z)-D+U*z-V*z*z,0,2)
 w=z**.5;s=deg*z;h=avail(s);lam=2*z*(U-2*V*z)
 assert lam>0
 A=np.array(B,dtype=float);Z=np.zeros((m,n));I=np.eye(n)
 J=np.block([[lam*np.eye(m),Z,w*A.T/2],
 [2*w*RHO/(1+s)**2*A,-I,np.zeros((n,n))],
 [-2*w*h*A,I,-(1+s)*I]])
 vals=np.linalg.eigvals(J)
 for x in basis:
  assert B*x==sp.zeros(n,1)
  x=np.r_[np.array(x,dtype=float).ravel(),np.zeros(2*n)]
  assert np.max(abs(J@x-lam*x))<1e-10
 count=np.count_nonzero(abs(vals-lam)<1e-7)
 assert count==len(basis)
 print(name,'degree',deg,'rank',rank,'balanced',len(basis),'lambda',round(lam,8),'maxRe',round(max(vals.real),8))
print('PASS',len(graphs),'graph controls')
