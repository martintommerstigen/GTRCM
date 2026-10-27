#!/usr/bin/env python3
"""Inger Lise, 2026-10-27. Conditional classical U(1)-like lattice model.
Reproduces compact gauge, exact Gauss identity, photonic/matter cone mismatch,
finite-modulus Higgs gap, and stable local higher-gradient countermodels.
No GTRCM GEN, quantum Born rule or GR is claimed. Requires numpy, scipy.
"""
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp

L=3
verts=list(product(range(L),repeat=3))
vid={r:i for i,r in enumerate(verts)}
V=len(verts); N=3*V
eid={(r,a):3*vid[r]+a for r in verts for a in range(3)}
def shift(r,a):
    q=list(r); q[a]=(q[a]+1)%L; return tuple(q)
B=np.zeros((V,N),int); C=np.zeros((N,N),int)
src=np.zeros(N,int); dst=np.zeros(N,int)
for r in verts:
    for a in range(3):
        e=eid[(r,a)]
        src[e]=vid[r];dst[e]=vid[shift(r,a)]
        B[src[e],e]-=1;B[dst[e],e]+=1
    for j,(a,b) in enumerate(((0,1),(1,2),(2,0))):
        f=3*vid[r]+j
        for k,s in ((eid[(r,a)],1),(eid[(shift(r,a),b)],1),
                    (eid[(shift(r,b),a)],-1),(eid[(r,b)],-1)):
            C[k,f]+=s
assert np.array_equal(B@C,np.zeros((V,N),int))
assert (np.linalg.matrix_rank(B),np.linalg.matrix_rank(C))==(26,52)

eps,mu,eta,m2,lam4=1.7,2.3,.8,1.25,.4
Omega,g=1.1,.08
d=np.zeros(V);d[vid[(0,0,0)]]=1;d[vid[(1,0,0)]]=-1
rng=np.random.default_rng(2427)
a0=.05*rng.normal(size=N)
e0=.03*C@rng.normal(size=N)
z0=.06*(rng.normal(size=V)+1j*rng.normal(size=V))
p0=.13*z0
def pack(a,e,z,p,x,P):
    return np.r_[a,e,z.real,z.imag,p.real,p.imag,x,P]
def unpack(y):
    a,e=y[:N],y[N:2*N]
    z=y[2*N:2*N+V]+1j*y[2*N+V:2*N+2*V]
    p=y[2*N+2*V:2*N+3*V]+1j*y[2*N+3*V:2*N+4*V]
    return a,e,z,p,y[-2],y[-1]
y0=pack(a0,e0,z0,p0,.12,.07)
def energy(y):
    a,e,z,p,x,P=unpack(y)
    D=z[dst]-np.exp(1j*a)*z[src]
    return (e@e/(2*eps)+np.sum(1-np.cos(C.T@a))/mu+
            np.vdot(p,p).real/2+m2*np.vdot(z,z).real/2+
            lam4*np.sum(abs(z)**4)/4+eta*np.vdot(D,D).real/2+
            (P**2+Omega**2*x*x)/2+g*x*(d@abs(z)**2)/2)
def rhs(t,y):
    a,e,z,p,x,P=unpack(y)
    U=np.exp(1j*a);D=z[dst]-U*z[src]
    J=-eta*np.imag(np.conj(z[dst])*U*z[src])
    grad=np.zeros(V,complex)
    np.add.at(grad,dst,eta*D)
    np.add.at(grad,src,-eta*np.conj(U)*D)
    pd=-m2*z-lam4*abs(z)**2*z-grad-g*x*d*z
    return pack(e/eps,J-C@np.sin(C.T@a)/mu,p,pd,
                P,-Omega**2*x-g*(d@abs(z)**2)/2)
def charge(y):
    _,_,z,p,_,_=unpack(y)
    return np.imag(np.conj(z)*p)

alpha=.3*rng.normal(size=V);ph=np.exp(1j*alpha)
yg=pack(a0+B.T@alpha,e0,z0*ph,p0*ph,.12,.07)
assert abs(energy(yg)-energy(y0))<1e-11
small=np.zeros(N);small[0]=2*np.pi
assert abs(energy(pack(a0+small,e0,z0,p0,.12,.07))-energy(y0))<1e-11
v0=rhs(0,y0);vg=rhs(0,yg)
aa,ee,zz,pp,xx,PP=unpack(v0)
ab,eb,zb,pb,xb,Pb=unpack(vg)
assert np.max(abs(zb-zz*ph))<1e-11
assert np.max(abs(pb-pp*ph))<1e-11
assert np.max(abs(eb-ee))<1e-11
qdot=np.imag(np.conj(zz)*p0+np.conj(z0)*pp)
assert np.max(abs(qdot+B@ee))<1e-12
sol=solve_ivp(rhs,(0,10),y0,method="DOP853",rtol=2e-11,
              atol=1e-12,dense_output=True)
assert sol.success
G0=charge(y0)+B@e0
e_err=max(abs(energy(sol.sol(t))-energy(y0))
          for t in np.linspace(0,10,51))
g_err=max(np.max(abs(charge(sol.sol(t))+B@unpack(sol.sol(t))[1]-G0))
          for t in np.linspace(0,10,51))
assert e_err<2e-8 and g_err<2e-8
print("compact nonlinear H, Noether and observer PASS",e_err,g_err)

Lap=B@B.T
nodepos=np.linalg.eigvalsh(Lap)
nodepos=nodepos[nodepos>1e-8]
lams=np.unique(np.round(nodepos,9))
trans=np.linalg.eigvalsh(C@C.T)
positive=np.sort(trans[trans>1e-8]/(eps*mu))
assert np.max(abs(positive-np.sort(np.repeat(nodepos,2)/(eps*mu))))<1e-8
print("photon omega^2",np.unique(np.round(positive,8)),
      "matter omega^2",m2+eta*np.r_[0.,lams])
print("IR squared speeds",1/(eps*mu),eta)
print("phase-only fixed modulus Higgs omega_gap^2",eta*.5**2/eps)
# Compact, strictly local gauge-preserving higher-gradient energies.
# Hgamma=(gamma/2)||C sin(C^T A)||² yields omega²=ell/(eps*mu)+
# gamma*ell²/eps, without changing any Ward/Gauss identity or IR speed.
def extra(a,gamma):
    return gamma*np.linalg.norm(C@np.sin(C.T@a))**2/2
for gamma in (0,.08,.16):
    val=lams/(eps*mu)+gamma*lams*lams/eps
    print("gamma",gamma,"omega2",val)
    assert abs(extra(a0+B.T@alpha,gamma)-extra(a0,gamma))<1e-11
    assert abs(extra(a0+small,gamma)-extra(a0,gamma))<1e-11
# Same Gauss charge and electric field; different full matter energies.
qfix=np.zeros(V); ia=vid[(0,0,0)];ib=vid[(1,0,0)]
qfix[ia]=1;qfix[ib]=-1
efix=-B.T@np.linalg.pinv(Lap)@qfix
assert np.max(abs(qfix+B@efix))<1e-12
energies=[]
for radius in (1,2):
    zs=np.zeros(V,complex);ps=np.zeros(V,complex)
    zs[ia]=radius;zs[ib]=1
    ps[ia]=1j/radius;ps[ib]=-1j
    trial=pack(np.zeros(N),efix,zs,ps,0.,0.)
    assert np.max(abs(charge(trial)-qfix))<1e-12
    energies.append(energy(trial))
assert abs(energies[0]-6.54440813362382)<1e-10
assert abs(energies[1]-15.94440813362382)<1e-10
print("NEG same Gauss source but distinct full energy",energies)
print("NEG: local gauge, shared IR cone and Gauss do NOT select unique law")
print("OPEN: emergent geometry/time, Lorentz beyond IR, spin2 GR, Hilbert/Born")
