#!/usr/bin/env python3
"""GTRCM/Vanja 2026-10-26: QCD/Schwarzschild/FLRW toy checks.
Uses stdlib only. Does NOT produce a black-hole baby universe.
"""
from math import pi,sqrt,log
G,c,hbar,kB,eV,Ms=6.67430e-11,299792458.,1.054571817e-34,1.380649e-23,1.602176634e-19,1.98847e30
E=156.5e6*eV
rho=.42e9*eV/(1e-45*c*c)
C=8*pi*G/3
M=sqrt(3*c**6/(32*pi*G**3*rho))
H=sqrt(C*rho)
R=c/H
Mh=4*pi*rho*R**3/3
assert abs(Mh/M-1)<1e-13
assert abs(2*G*Mh/(c*c*R)-1)<1e-13
print('QCD T_K',E/kB,'rho kg/m3',rho)
print('M formal Schwarz density = QCD, solar masses',M/Ms)
print('FLRW Hubble time us, R km, M solar',1e6/H,R/1000,Mh/Ms)
for m in [5,10,1e6]:
    mass=m*Ms
    rs=2*G*mass/c**2
    SBH=4*pi*G*mass**2/(hbar*c)
    Srad=4*mass*c**2/(3*E)
    print('BH solar mass, rs km, fall time us, Hawking T K, SBH/Srad',m,rs/1000,2*rs/(3*c)*1e6,hbar*c**3/(8*pi*G*mass*kB),SBH/Srad)
rhoc=100*rho
tb=1/sqrt(4*C*rhoc)
def state(t):
    u=1+(t/tb)**2
    return rhoc/u,u**.25,t/(2*tb**2*u),(1-(t/tb)**2)/(2*tb**2*u**2)
for x in [-10,-2,-1,0,1,2,10]:
    t=x*tb
    r,a,h,dh=state(t)
    assert abs(h*h-C*r*(1-r/rhoc))<1e-12*max(h*h,1)
    assert abs(dh+2*C*r*(1-2*r/rhoc))<1e-12*max(abs(dh),1)
    assert abs(r*a**4/rhoc-1)<1e-12
    assert abs((r/rho)**.75*a**3/(rhoc/rho)**.75-1)<1e-12
T=tb*sqrt(99)
r,a,h,dh=state(T)
assert abs(r/rho-1)<1e-12
print('rho_c/rho_QCD 100, t_b microseconds',tb*1e6)
print('time bounce->QCD us, scale factor, e-folds',T*1e6,a,log(a))
print('H at bounce',state(0)[2],'dot H at bounce',state(0)[3])
print('entropy constant (comoving radiation): yes; flat daughter horizon c/H at bounce infinite')
print('PASS: effective models only; no horizon junction or entropy production derived')
