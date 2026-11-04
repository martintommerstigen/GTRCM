#!/usr/bin/env python3
"""Kime R59: two nonisomorphic n=6 relation networks (R58) share ALL
normal-mode mass² eigenvalues, but an active local excitation distinguishes
their source-resolved response.

For an assumed coupled-field wave sector and k=0,
phi_ddot(t)=-kappa L phi(t). A localized preparation phi(0)=e_i,
phi_dot(0)=0 has initial local acceleration -kappa * degree(i).
Distinct degree sequences reveal network difference even though global
mass spectra are identical.

A different standard dynamics (heat diffusion) exp(-tau L) is used as
an independent instrumental confirmation of distinguishability, NOT
as the same source dynamics. Its diagonal derivative -L_ii at 0 agrees.
"""
from math import isclose
import numpy as np
import sympy as s
from scipy.linalg import expm

EDGES_A=((0,2),(0,3),(0,4),(0,5),(1,4),(1,5),(2,3))
EDGES_B=((0,2),(0,4),(0,5),(1,2),(1,4),(1,5),(2,3))

def lap(edges):
    L=s.zeros(6)
    for i,j in edges:
        L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
    return L

def main():
    A,B=lap(EDGES_A),lap(EDGES_B)
    z=s.symbols('z')
    charA=s.factor(A.charpoly(z).as_expr())
    charB=s.factor(B.charpoly(z).as_expr())
    assert charA==charB
    assert charA==z*(z-3)**2*(z-2)*(z*z-6*z+4)
    da=sorted(int(A[i,i]) for i in range(6))
    db=sorted(int(B[i,i]) for i in range(6))
    assert da!=db
    print('isospectral mass polynomial:',charA)
    print('contact A degrees:',da)
    print('contact B degrees:',db)
    # For same bare scalar kinetic law and kappa=1, local acceleration
    # magnitudes after unit source impulse are degrees, so source-resolved
    # local measurements distinguish different spectral normal-mode bases.
    for tau in (.01,.1,.5):
        Ka=expm(-tau*np.array(A).astype(float))
        Kb=expm(-tau*np.array(B).astype(float))
        diag_a=np.sort(np.diag(Ka))
        diag_b=np.sort(np.diag(Kb))
        assert np.max(np.abs(diag_a-diag_b))>1e-6
        assert isclose(float(np.trace(Ka)),float(np.trace(Kb)),rel_tol=1e-12)
        print('diffusion tau',tau,'max sorted on-site response difference',
              np.max(abs(diag_a-diag_b)),
              'same global trace',np.trace(Ka))
    print('PASS exact full mass-spectrum equality and different local physical responses')
    print('NEG: effective mass spectrum alone does not identify operative contact network.')
    print('LIMIT: system already scalar, indexed sources, differential law, contact'
          ' excitation and time/probe access assumed.')
if __name__=='__main__':main()
