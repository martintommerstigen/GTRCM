#!/usr/bin/env python3
"""Kime R55: an apparently asymmetric response is not selected uniquely
by a time-reversal-symmetric local dynamical equation.

For a sourced oscillator (d²/dt²+omega²)x=delta(t), both
 G_ret(t)=H(t)*sin(omega t)/omega and
 G_adv(t)=-H(-t)*sin(omega t)/omega
solve the same distributional equation. Their derivative jumps are +1
at t=0, and homogeneous equation holds elsewhere. Future-only and
past-only support follow from DIFFERENT boundary prescriptions.

A chosen coordinate time, source delta and local operator were imported;
this does not imply time symmetric global cosmos.
"""
import math
from fractions import Fraction as F

def g(t,omega,kind):
    if kind=="ret":return math.sin(omega*t)/omega if t>0 else 0.
    if kind=="adv":return -math.sin(omega*t)/omega if t<0 else 0.
    raise ValueError

def analytic_derivatives(t,omega,kind):
    if kind=="ret":
        return (math.cos(omega*t) if t>0 else 0,
                -omega*math.sin(omega*t) if t>0 else 0)
    if kind=="adv":
        return (-math.cos(omega*t) if t<0 else 0,
                omega*math.sin(omega*t) if t<0 else 0)

def main():
    checks=0
    for omega in (.5,1,2,3.7):
        for kind in ("ret","adv"):
            for t in (-2,-.5,-.1,.1,.5,2):
                deriv,second=analytic_derivatives(t,omega,kind)
                residual=second+omega*omega*g(t,omega,kind)
                assert abs(residual)<1e-12
                checks+=1
            # one sided derivative jump = 1 for both Green functions
            dminus,_=analytic_derivatives(-1e-7,omega,kind)
            dplus,_=analytic_derivatives(1e-7,omega,kind)
            assert abs((dplus-dminus)-1)<1e-11
            assert abs(g(-.2,omega,"ret"))==0
            assert abs(g(.2,omega,"adv"))==0
        assert abs(g(.25,omega,"ret"))>0
        assert abs(g(-.25,omega,"adv"))>0
    print('PASS',checks,'off-source oscillator equation evaluations')
    print('both retarded and advanced response satisfy source jump +1')
    print('retarded: t<0 response 0; advanced t>0 response 0')
    print('NEG: local time-symmetric operator does not decide boundary temporal arrow.')
    print('LIMIT: time coordinate, impulse and ODE already given.')
if __name__=='__main__':main()
