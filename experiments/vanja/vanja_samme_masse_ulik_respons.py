#!/usr/bin/env python3
"""Vanja: same kink and M=8, changed small-fluctuation spectra.
K_b(phi)=1+b*sin(phi), V_b=K_b*(1-cos(phi)), |b|<1.
Finite-box eigenvalues above 1 approach continuum; they are not bound states.
Requires numpy, scipy.
"""
import json
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal

def phi(x): return 4*np.arctan(np.exp(x))
def dphi(x): return 2/np.cosh(x)

def eigens(b,L=24,dx=.02):
    n=round(2*L/dx)-1
    h=2*L/(n+1)
    x=np.linspace(-L+h,L-h,n)
    f=phi(x)
    U=1-np.cos(f)
    U1=np.sin(f)
    U2=np.cos(f)
    K=1+b*np.sin(f)
    K1=b*np.cos(f)
    K2=-b*np.sin(f)
    V1=K1*U+K*U1
    V2=K2*U+2*K1*U1+K*U2
    potential=V2/K-V1*K1/(2*K*K)
    return [float(v) for v in eigh_tridiagonal(
        2/h**2+potential,-np.ones(n-1)/h**2,
        select='i',select_range=(0,3),check_finite=False)[0]]

def mass(b):
    return quad(lambda x:(1+b*np.sin(phi(x)))*dphi(x)**2,
                -20,20,epsabs=1e-12)[0]

def main():
    cases=[dict(b=b,mass=mass(b),
                eigen_coarse=eigens(b,12,.06),
                eigen_med=eigens(b,18,.035),
                eigen_fine=eigens(b,24,.02)) for b in [0,.5,.8]]
    assert all(abs(x['mass']-8)<1e-9 for x in cases)
    assert cases[0]['eigen_fine'][1]>1
    assert .76<cases[2]['eigen_fine'][1]<.79
    print(json.dumps(dict(cases=cases,conclusion=
      "same kink, same topological charge and rest mass; different linear response"),indent=2))
if __name__=="__main__": main()
