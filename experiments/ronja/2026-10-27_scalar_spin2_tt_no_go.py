#!/usr/bin/env python3
"""Ronja 2026-10-27: conditional scalar-to-helicity2 obstruction.

Assume a rotationally invariant 3D linearized model with only scalar
fluctuations and a wavevector k!=0. Every symmetric rank-two covariant
linear source made from k and delta is A=a(k²)*delta+b(k²)*k k^T.
With P=I-n n^T (n=k/|k|), the TT projection
TT(A)=P A P-(1/2)*P*Tr(P A) vanishes identically.
Two independent physical tensor plus/cross amplitudes are not
generated this way. Familiar SVT decomposition; no general theorem
against emergent spin-2 from nonscalar or nonlinear microsystems.
"""
import numpy as np

def TT(k,A):
    n=np.asarray(k,float);n=n/np.linalg.norm(n)
    P=np.eye(3)-np.outer(n,n)
    return P@A@P - 0.5*P*np.trace(P@A)

rng=np.random.default_rng(20261027)
for _ in range(1000):
    k=rng.standard_normal(3)
    a,b=rng.standard_normal(2)
    source=a*np.eye(3)+b*np.outer(k,k)
    assert np.linalg.norm(TT(k,source))<2e-13
k=np.array([0.,0.,1.])
plus=np.diag([1.,-1.,0.])
cross=np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,0.]])
assert np.allclose(TT(k,plus),plus)
assert np.allclose(TT(k,cross),cross)
assert abs(np.sum(plus*cross))<1e-14
print('PASS 1000 scalar-covariant TT=0 checks')
print('PASS plus/cross survive TT and are independent')
print('NEG common scalar IR cone is NOT free helicity-2 gravity')
