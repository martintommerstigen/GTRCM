#!/usr/bin/env python3
"""GTRCM toy falsification: coherent cycle, gapless phase, and source obstruction.
Uses a chosen U(1) continuum action; not generated from GTRCM primitives.
"""
import math
import numpy as np
from numpy.linalg import eigvalsh, norm

chi=kappa=lam=v=1.0
Omega=.4
R=math.sqrt(v*v+chi*Omega*Omega/lam)
Q=chi*R*R*Omega
radial_curvature=4*chi*Omega**2+2*lam*R*R
phase_speed_sq=(kappa/chi)*(2*lam*R*R/chi)/(2*lam*R*R/chi+4*Omega*Omega)
print('Rotating orbit: R=',R,'Omega=',Omega,'Q=',Q)
print('Fixed-Q radial curvature=',radial_curvature)
print('Acoustic phase speed squared=',phase_speed_sq)

# dispersion of linear perturbations of a rotating solution
for p in [.001,.005,.01,.03,.1]:
    a=(kappa/chi)*p*p+2*lam*R*R/chi
    b=(kappa/chi)*p*p
    S=a+b+4*Omega*Omega
    # stable small-root expression avoids catastrophic cancellation
    rootsmall=2*a*b/(S+math.sqrt(S*S-4*a*b))
    rootlarge=S-rootsmall
    print(f'p={p:.3f}  omega_minus/p={math.sqrt(rootsmall)/p:.9f}  omega_plus={math.sqrt(rootlarge):.9f}')
    assert rootsmall>0 and rootlarge>rootsmall
assert abs(math.sqrt(rootsmall)/p-math.sqrt(phase_speed_sq)) < .02

# Cycle graph Laplacian: one exact zero eigenvalue and N^-2 first nonzero.
for n in [8,16,32,64,128]:
    L=2*np.eye(n)-np.roll(np.eye(n),1,axis=1)-np.roll(np.eye(n),-1,axis=1)
    vals=eigvalsh(L)
    exact=4*math.sin(math.pi/n)**2
    assert abs(vals[0])<1e-12
    assert abs(vals[1]-exact)<1e-12
    print(f'n={n:3d} first_nonzero={vals[1]:.12f} n^2*gap={n*n*vals[1]:.9f}')

# A closed connected graph L theta=s admits a solution only when sum(s)=0.
n=15
L=2*np.eye(n)-np.roll(np.eye(n),1,axis=1)-np.roll(np.eye(n),-1,axis=1)
s=np.zeros(n);s[0]=1
least=np.linalg.lstsq(L,s,rcond=None)[0]
residual=L@least-s
assert abs(residual.sum()+1)<1e-11
assert np.allclose(residual,-np.ones(n)/n,atol=1e-10)
print('Positive single source, closed ring: min residual norm=',norm(residual),'exact=',1/math.sqrt(n))

# Dipolar neutral source on the same ring is solvable.
s2=np.zeros(n);s2[0]=1;s2[5]=-1
sol=np.linalg.lstsq(L,s2,rcond=None)[0]
assert norm(L@sol-s2)<1e-10
print('Neutral +/- source: residual=',norm(L@sol-s2))

# If an amplitude mode has a local mass, its finite graph response is screened.
# For a 1D chain, inverse (L + m^2 I) has finite correlation length.
mass2=.25
n=151
L=2*np.eye(n)-np.roll(np.eye(n),1,axis=1)-np.roll(np.eye(n),-1,axis=1)
source=np.zeros(n);source[0]=1
response=np.linalg.solve(L+mass2*np.eye(n),source)
print('massive amplitude response at distances 0,10,20:',response[0],response[10],response[20])
assert response[20]<response[10]<response[0]

print('ALL TESTS PASSED')

# Dynamic closed-ring self-source: q_tt = -L q + s exp(-q).
# A positive source cannot yield static equilibrium because sum(L q)=0.
# The global zero mode therefore changes, while the Hamiltonian is conserved.
from scipy.integrate import solve_ivp
n=15
L=2*np.eye(n)-np.roll(np.eye(n),1,axis=1)-np.roll(np.eye(n),-1,axis=1)
s=np.zeros(n);s[0]=1.
def deriv(t,y):
    q=y[:n]; p=y[n:]
    return np.r_[p, -L@q+s*np.exp(-q)]
def energy(y):
    q=y[:n];p=y[n:]
    return .5*p@p+.5*q@L@q+np.sum(s*np.exp(-q))
sol=solve_ivp(deriv,(0,80),np.zeros(2*n),method='DOP853',rtol=1e-10,atol=1e-12,
              t_eval=[0,10,20,40,80])
assert sol.success
assert max(abs(energy(y)-1.) for y in sol.y.T)<1e-8
assert all(np.mean(y[:n])>=0 for y in sol.y.T)
for t,y in zip(sol.t,sol.y.T):
    q=y[:n];p=y[n:]
    print(f'dynamic self-source t={t:g}, mean_q={np.mean(q):.9f}, '
          f'mean_qdot={np.mean(p):.9f}, source={np.sum(s*np.exp(-q)):.9g}, '
          f'total_energy={energy(y):.12f}')
print('DYNAMIC CLOSED-SOURCE TESTS PASSED')