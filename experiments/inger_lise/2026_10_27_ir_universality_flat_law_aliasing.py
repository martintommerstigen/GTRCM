#!/usr/bin/env python3
"""IR universality / flat-gauge law aliasing, conditional GTRCM model.
Known mathematics in one explicit 3D compact U(1)-like lattice REP.
This is NOT a unique natural law or full physical GEN.
Requires numpy, sympy. Full separately executed suite linked in report.
"""
import math
from itertools import product
import numpy as np
import sympy as s

eps,mu=1.7,2.3
c2=1/(eps*mu)
lam=lambda ks:4*sum(math.sin(x/2)**2 for x in ks)
omega2=lambda ks,g:c2*lam(ks)+g/eps*lam(ks)**2
k,c,g=s.symbols("k c g",real=True)
axis=4*s.sin(k/2)**2
diag=12*s.sin(k/(2*s.sqrt(3)))**2
delta=s.series(c*(diag-axis)+g*(diag**2-axis**2),k,0,8).removeO()
assert s.simplify(delta-c*k**4/18-
    k**6*(-c/s.Integer(405)+g/s.Integer(9)))==0
for gamma in (0,.08,.16,1):
    for t in (.8,.4,.2,.1,.05):
        d=(omega2((t/math.sqrt(3),)*3,gamma)-
           omega2((t,0,0),gamma))/t**4
        prediction=c2/18+t*t*(-c2/405+gamma/(9*eps))
        assert abs(d-prediction)<.02*t**4+1e-8
print("PASS O(k4) angular coefficient c²/18 independent of gamma",
      c2/18)

L=3
sites=list(product(range(L),repeat=3)); pos={r:i for i,r in enumerate(sites)}
V=len(sites);N=3*V
B=np.zeros((V,N),int); C=np.zeros((N,N),int)
edge={(r,a):3*pos[r]+a for r in sites for a in range(3)}
def sh(r,a):
    q=list(r);q[a]=(q[a]+1)%L;return tuple(q)
for r in sites:
    for a in range(3):
        e=edge[(r,a)]
        B[pos[r],e]-=1;B[pos[sh(r,a)],e]+=1
    for j,(a,b) in enumerate(((0,1),(1,2),(2,0))):
        f=3*pos[r]+j
        for e,v in ((edge[(r,a)],1),(edge[(sh(r,a),b)],1),
                    (edge[(sh(r,b),a)],-1),(edge[(r,b)],-1)):
            C[e,f]+=v
assert np.array_equal(B@C,np.zeros((V,N),int))
assert (np.linalg.matrix_rank(B),np.linalg.matrix_rank(C))==(26,52)
def flat(t):
    u=1-np.cos(t); y=np.zeros_like(u,float);mask=u>1e-13
    y[mask]=np.exp(-1/u[mask])
    return y
def flatprime(t):
    u=1-np.cos(t);y=np.zeros_like(u,float);mask=u>1e-13
    y[mask]=np.exp(-1/u[mask])*np.sin(t[mask])/u[mask]**2
    return y
A=np.zeros(N);A[0]=math.pi/2
zeta=.12
da=zeta*sum(flat(C.T@A))
force=zeta*C@flatprime(C.T@A)
assert abs(da-4*zeta/math.e)<1e-13
assert abs(force[0]-4*zeta/math.e)<1e-13
assert np.max(abs(B@force))<1e-12
rng=np.random.default_rng(27);alpha=rng.normal(size=V)
assert abs(sum(flat(C.T@(A+B.T@alpha)))*zeta-da)<1e-12
periodic=A.copy();periodic[0]+=2*math.pi
assert abs(sum(flat(C.T@periodic))*zeta-da)<1e-12
x=s.symbols('x')
for n in (2,3,5,8):
    q=s.series((1-s.cos(x))**n,x,0,2*n+2).removeO()
    assert s.simplify(q-x**(2*n)/2**n)==0
print("PASS compact gauge, B C=0, and flat/smooth law ambiguity",
      "deltaH=",da,"force=",force[0])
# Classical charged-matter covariant Laplacian sees flat global holonomy
# even when the plaquette response is strictly zero (AB-like probe).
def spectrum(phi):
    A0=np.zeros(N)
    for r in sites:A0[edge[(r,0)]]=phi/L
    assert np.max(abs(C.T@A0))<1e-13
    D=np.zeros((V,V),complex)
    for r in sites:
        for a in range(3):
            i=pos[r];j=pos[sh(r,a)];theta=A0[edge[(r,a)]]
            D[i,i]+=1;D[j,j]+=1
            D[i,j]-=np.exp(-1j*theta)
            D[j,i]-=np.exp(1j*theta)
    return np.linalg.eigvalsh(D)
z0=spectrum(0);zp=spectrum(math.pi);z2=spectrum(2*math.pi)
assert abs(z0[0])<1e-12 and abs(zp[0]-1)<1e-12
assert np.max(abs(z2-z0))<1e-12
print("PASS flat Wilson holonomy 0 vs pi: matter omega² min",
      1.25+.8*z0[0],1.25+.8*zp[0])
print("OPEN actual micro-law, emergent Lorentz for coupled species,",
      "quantum Born, spin2 GR and empirical constraints")
