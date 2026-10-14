#!/usr/bin/env python3
"""GTRCM 2026-10-14: conditional p=d scale invariance, MOND analogy, limits.
Python standard library only. Not a new physical law or GTRCM GEN.
"""
from math import exp, pi, sqrt, isclose, log
G=6.67430e-11; C=299792458.; MS=1.98847e30
PC=3.085677581491367e16; A0=1.2e-10

for d in (2,3,4):
    for omega in (-0.7,0.,0.384):
        assert isclose(exp((d-d)*omega),1.,abs_tol=1e-14)
    print("spatial dimension",d,"p=d; radial g exponent",(d-1)/(d-1))

def v_flat(m): return (G*m*A0)**.25
def g_deep(m,r): return sqrt(G*m*A0)/r
def g_interp(gN):
    z=A0/gN
    return gN*sqrt((1+sqrt(1+4*z*z))/2)

for mass in (1e8,1e9,1e10,6e10,1e11,1e12):
    m=mass*MS; v=v_flat(m)
    for r_kpc in (10,20,50,100):
        r=r_kpc*1000*PC
        assert isclose(g_deep(m,r)*r,v*v,rel_tol=1e-14)
        assert isclose(g_deep(m,r)**2*r*r,G*m*A0,rel_tol=1e-14)
    print("Mbar",mass,"Msun; asymptotic v",v/1000,"km/s")

m=6e10*MS
for rad in (5,10,20,50,100):
    r=rad*1000*PC; gN=G*m/r**2; g=g_interp(gN)
    mu=(g/A0)/sqrt(1+(g/A0)**2)
    assert isclose(g*mu,gN,rel_tol=1e-13)
    print("r(kpc)",rad,"v(km/s)",sqrt(g*r)/1000,"g/gN",g/gN)
rAU=1.495978707e11; gNS=G*MS/rAU**2
print("solar system high field fractional correction ~",.5*(A0/gNS)**2)
assert .5*(A0/gNS)**2<3e-16
for speed in (100,176,200,250):
    lens=2*pi*(speed*1000/C)**2*180/pi*3600
    print("v(km/s)",speed,"conditional light deflection arcsec",lens)
H0=70000/(1e6*PC)
print("coincidence a0/[cH0/(2pi)]",A0/(C*H0/(2*pi)))
# For a homogeneous, 4D Weyl-invariant kinetic P(X)=K X^2,
# ρ=2X P_X-P=3KX^2, hence w=P/ρ=1/3; no acceleration
# under standard Friedmann equations with K>0.
print("4D P(X)=K X^2 => rho/P=3, w=1/3 (NEG for dark energy)")
print("PASS: math checks are conditional, not observational fits")
