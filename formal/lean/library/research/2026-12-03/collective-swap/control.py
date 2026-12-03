import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import pi,log
# Collective rate normalized: t = sqrt(N)*g_single*t_phys.
def transfer(N,n,t):
 K=min(N,n)
 if K==0:return np.ones(1)
 k=np.arange(K,dtype=float)
 a=np.sqrt((1-k/N)*(k+1)*(n-k))
 w,V=eigh_tridiagonal(np.zeros(K+1),a)
 return abs(V@(np.exp(-1j*w*t)*V[0,:]))**2

def thermal(N,m,t,cut=80):
 p=np.zeros(N+1); dp=p.copy(); residual=0.; entropy=0.; retained=0.
 for n in range(cut):
  w=m**n/(1+m)**(n+1)
  dw=w*(n-m)/(m*(1+m))
  q=transfer(N,n,t)
  k=np.arange(len(q))
  p[:len(q)]+=w*q;dp[:len(q)]+=dw*q
  residual+=w*np.dot(n-k,q)
  retained+=w*np.dot(k,q)
 assert abs(residual+retained-m)<1e-10
 f=np.sum(np.divide(dp**2,p,out=np.zeros_like(p),where=p>0))
 return residual,f*m*(1+m)
print('N | exact n=2 optimum residual | thermal mean 1 residual nominal | N^2 residual | Fisher fraction')
for N in (2,4,10,19,47,91,182):
 t=pi/np.sqrt(4-2/N)
 q=transfer(N,2,t)
 ex=2/(2*N-1)**2
 assert abs(np.dot(2-np.arange(3),q)-ex)<1e-13
 assert abs(q[1])<1e-13
 r,f=thermal(N,1,pi/2)
 print(N,format(ex,'.10g'),format(r,'.10g'),format(N*N*r,'.8f'),format(f,'.10f'))
 assert 0<=f<=1+1e-10
 r2,f2=thermal(N,1,pi/2,100)
 assert abs(r-r2)<1e-12 and abs(f-f2)<1e-12
 # unreset second interval with opposite Hamiltonian is identity by spectral representation
 # same direction full two-pulse case is direct propagation, not fresh register.
 for n in (0,1,2,3,5):
  q=transfer(N,n,pi)
  assert abs(sum(q)-1)<1e-12
print('REUSE VS RESET: one excitation exact single transfer at pi/2; same direction second pulse returns it.')
for N in (1,4,19,91):
 assert transfer(N,1,pi/2)[1]>1-1e-12
 assert transfer(N,1,pi)[0]>1-1e-12
print('PASS')
