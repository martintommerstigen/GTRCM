#!/usr/bin/env python3
"""GTRCM comparison: one load -> exponential metric vs exact Schwarzschild vacuum.
Conditional GR calibration, NOT a generative GTRCM derivation. Standard library.
"""
from math import exp, log, pi, isclose
G=6.67430e-11
C=299792458.0
M_SUN=1.98847e30
R_SUN=6.957e8
A=G*M_SUN/C**2

def old_metric(r):
    x=A/r
    return exp(-x), exp(x)

def vacuum_metric(r):
    s=A/(2*r)
    assert s<1, "isotropic exterior requires r>A/2"
    return (1-s)/(1+s), (1+s)**2

def wave_coefficients(N,B):
    # Scalar Klein-Gordon wave on ds²=-N²c²dt²+B²d x².
    T=B**3/N
    X=N*B
    M=N*B**3
    return T,X,M

for r in (R_SUN,10*A,3*A,2*A):
    Ne,Be=old_metric(r)
    Ns,Bs=vacuum_metric(r)
    Te,Xe,Me=wave_coefficients(Ne,Be)
    Ts,Xs,Ms=wave_coefficients(Ns,Bs)
    assert isclose(Xe,1.0,rel_tol=1e-13)
    assert isclose(Xs,1-(A/(2*r))**2,rel_tol=1e-13)
    for N,B,T,X,M in ((Ne,Be,Te,Xe,Me),(Ns,Bs,Ts,Xs,Ms)):
        assert isclose((M/T)**.5,N,rel_tol=1e-13)
        assert isclose((X/T)**.5,N/B,rel_tol=1e-13)
    print("r/A",r/A,"exp(N,B)",Ne,Be,"vacuum(N,B)",Ns,Bs,
          "spatial relative error",Be/Bs-1)
# Spatial 3-curvature of exp metric with q=A/r, harmonic away from source:
R3=-2*exp(-2*A/R_SUN)*(A/R_SUN**2)**2
energy_density=C**4*R3/(16*pi*G)
assert R3<0 and energy_density<0
print("solar R^(3) for exp ansatz [1/m²]:",R3)
print("Einstein-constraint equivalent energy density [J/m³]:",energy_density)
# Conformally flat spatial Schwarzschild metric h=psi^4 δ, psi=1+A/(2r).
# R3=-8 psi^-5 Laplacian psi, and Laplacian(1+A/(2r))=0 outside origin.
# For lapse N=(1-s)/(1+s), N*psi=1-s is harmonic too.
# Spatial vacuum Einstein residual for psi=1+a/r, N=(1+b/r)/psi:
# R_rr=-2(a+b)/[r(r+a)(r+b)], R_tan=(a+b)/[r(r+a)(r+b)].
a=A/2
for radius in (R_SUN,10*A,3*A):
    for b in (-a,0,a):
        rr=-2*(a+b)/(radius*(radius+a)*(radius+b))
        tang=(a+b)/(radius*(radius+a)*(radius+b))
        assert isclose(rr,-2*tang,rel_tol=1e-13,abs_tol=1e-60)
        if b==-a: assert rr==0 and tang==0
        else: assert rr!=0
print("All vacuum and wave-constitutive checks passed.")