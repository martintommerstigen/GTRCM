#!/usr/bin/env python3
"""Conditional graph-source / coupled-field / optics / PR-box checks.
Independent small Python/NumPy implementation. No quantum/GR/GTRCM GEN claim.
"""
import json, math
from fractions import Fraction
import numpy as np

n=16
B=np.zeros((n,n))
for e in range(n):
    B[e,e]=1; B[(e+1)%n,e]=-1
L=B@B.T
assert np.linalg.norm(L@np.ones(n))<1e-12
rho=.6*B@np.arange(n,dtype=float)
assert abs(rho.sum())<1e-12

unit=np.eye(n)[0]
proj=L@np.linalg.pinv(L)
bad_res=float(np.linalg.norm(proj@unit-unit))
assert abs(bad_res-.25)<1e-11
bal=np.eye(n)[0]-np.eye(n)[1]
assert np.linalg.norm(proj@bal-bal)<1e-11

kappa,K,m,g=1.,1.,1.,.6
k_eff=kappa-g*g/K
assert k_eff>0
branches=[]
for lam in [1e-5,.001,.01,.1,1.,4.]:
    discr=(kappa*lam-K/m)**2+4*g*g*lam/m
    xm=(kappa*lam+K/m-math.sqrt(discr))/2
    xp=(kappa*lam+K/m+math.sqrt(discr))/2
    assert xm>0 and xp>0
    assert abs((kappa*lam-xm)*(K-m*xm)-g*g*lam)<1e-10
    branches.append({"lambda":lam,"omega_low":math.sqrt(xm),
                     "omega_high":math.sqrt(xp),"speed_ratio":math.sqrt(xm/lam)})
assert abs(branches[0]["speed_ratio"]-.8)<1e-5

def PR(x,y,a,b):
    return Fraction(1,2) if (a^b)==x*y else Fraction(0)
Es={}
for x in (0,1):
    for y in (0,1):
        assert sum(PR(x,y,a,b) for a in (0,1) for b in (0,1))==1
        assert all(sum(PR(x,y,a,b) for b in (0,1))==Fraction(1,2) for a in (0,1))
        assert all(sum(PR(x,y,a,b) for a in (0,1))==Fraction(1,2) for b in (0,1))
        Es[(x,y)]=sum(((-1)**(a+b))*PR(x,y,a,b) for a in (0,1) for b in (0,1))
CHSH=Es[(0,0)]+Es[(0,1)]+Es[(1,0)]-Es[(1,1)]
assert CHSH==4

optics=[{"gamma":gamma,"deflection_over_A_by_b":2*(1+gamma)}
        for gamma in [-1.,0.,1.]]
assert [x["deflection_over_A_by_b"] for x in optics]==[0.,2.,4.]
report={
    "status":"PASS",
    "assumptions":"closed 16 ring, specified source/field Hamiltonian; weak static isotropic metric; PR probability box",
    "unbalanced_source_residual_l2":bad_res,
    "balanced_source_residual_l2":float(np.linalg.norm(proj@bal-bal)),
    "coupled_stability_coefficient":k_eff,
    "wave_branches":branches,"optics":optics,
    "PR_CHSH":int(CHSH),"quantum_Tsirelson_only_if_Hilbert":2*math.sqrt(2),
    "classification":"REP/DER/DEM/NEG. Not GTRCM GEN or empirical evidence."
}
print(json.dumps(report,indent=2))
