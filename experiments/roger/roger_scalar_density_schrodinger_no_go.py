#!/usr/bin/env python3
"""Roger R2: Density C=|psi|^2 alone cannot generate all free Schrodinger
density evolutions via an autonomous scalar equation dC/dt=F[C].

Counterexample on periodic circle in units hbar=m=1:
rho(x)=1+0.5*cos(x)>0,
psi_s(x)=sqrt(rho(x))*exp(i*s*x), s in {0,1,-1}.
All three have identical density but probability current j_s=s*rho.
Continuity gives d(rho)/dt=-d j/dx = 0.5*s*sin(x).
At x=pi/2, changes are 0,+1/2,-1/2.
This is standard quantum hydrodynamics, not new physics.

Exact analytic witness and independent finite-difference current test.
"""
from math import pi,cos,sin,sqrt
from cmath import exp
from fractions import Fraction as F

def rho(x):
    return 1+0.5*cos(x)

def wave(x,s):
    return sqrt(rho(x))*exp(1j*s*x)

def deriv_wave(x,s,h):
    return (wave(x-2*h,s)-8*wave(x-h,s)+8*wave(x+h,s)-wave(x+2*h,s))/(12*h)

def current(x,s,h):
    psi=wave(x,s)
    dp=deriv_wave(x,s,h)
    return (psi.conjugate()*dp).imag

def deriv_current(x,s,h):
    return (current(x-2*h,s,h)-8*current(x-h,s,h)+8*current(x+h,s,h)-current(x+2*h,s,h))/(12*h)

def run():
    x=pi/2
    exact={s: F(s,2) for s in (0,1,-1)}
    assert exact=={0:F(0),1:F(1,2),-1:F(-1,2)}
    assert rho(x)>0
    for y in [0,pi/8,pi/4,pi/2,pi,3*pi/2,2*pi]:
        v=[abs(wave(y,s))**2 for s in (0,1,-1)]
        assert max(v)-min(v)<1e-12
        assert abs(v[0]-rho(y))<1e-12

    for n in (256,512,1024):
        h=2*pi/n
        for s in (0,1,-1):
            # Independent numerical derivative, not coding in the answer
            observed=-deriv_current(x,s,h)
            assert abs(observed-float(exact[s]))<1e-5, (n,s,observed)
    # Even the local time derivatives are different at the SAME density.
    # Therefore no single-valued autonomous function F[rho] can match all.
    print("PASS: three preparations have equal |psi|^2 at all sampled x")
    print("PASS: exact Schrodinger derivatives at x=pi/2: 0, +1/2, -1/2")
    print("PASS: independent 4th-order finite differences at 256/512/1024 sites")
    print("NEG: scalar autonomous C-only law cannot reproduce all free QM.")
    print("OPEN: physically generate phase/current and the quantum composition law.")

if __name__=="__main__":
    run()
