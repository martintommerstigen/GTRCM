#!/usr/bin/env python3
"""Kime R95. Two physical time-reference comparison grids can remove
EXACT cyclic alias without requiring ontological microtime.

ASSUMED dynamics R92 on circle: dtheta=v dt+sqrt(2D)dW,
and conditional Fourier-1 record C_v(t)=exp((-D+i v)t).
At clock A intervals ΔA=1, drift differences 2πm are EXACTLY
indistinguishable from v=0 for every integer observation time.

Add clock B with reference calibrated to ΔB=alpha. If alpha is
irrational, exact equality at both clocks requires:
 m*alpha ∈ Z, hence m=0 (for integers m).
So all phase drift aliases are removed at exact mathematical level.
For any FINITE accuracy, infinitely many large m yield arbitrarily
near aliases (Dirichlet rational approximation); exact uniqueness
does not imply practical identification. For rational alpha=3/2,
even m aliases survive both clocks.

This needs actual physical cross-clock provenance and calibration.
Neither timescale is privileged or a microscopic constituent. Clock
access changes what can be individuated, not necessarily the world.

No universal relativity or actual GTRCM law is derived.
"""
from math import pi,sqrt,exp,sin
from cmath import exp as cexp

D=.5
A=1.
IRR=sqrt(2.)
RAT=1.5

def c(v,t):
    return cexp((-D+1j*v)*t)

def gap(m,t):
    return abs(c(0,t)-c(2*pi*m,t))

def main():
    for m in range(-50,51):
        assert gap(m,A)<5e-13
    rational_aliases=[]
    for m in range(-20,21):
        if gap(m,RAT)<1e-12:rational_aliases.append(m)
    assert rational_aliases==list(range(-20,21,2))
    for m in range(-50,51):
        g=gap(m,IRR)
        if m==0:assert g==0
        else:assert g>1e-6,(m,g)
    print('clock A integer period: ALL drift windings m indistinguishable.')
    print('clock B rational 3/2: exact surviving alias m=',rational_aliases)
    print('clock B irrational sqrt2: none among m=-50..50 except m=0')
    print('m=1 gap at clock B',f'{gap(1,IRR):.12f}',
          'gap at clock A',f'{gap(1,A):.12f}')
    # Irrational timestamps do not guarantee robust finite-sample
    # discrimination against UNBOUNDED winding numbers.
    residuals=sorted([(gap(m,IRR),m) for m in range(1,2001)])
    print('best approximate aliases among 1..2000:',residuals[:8])
    assert residuals[0][0]<.002
    # A second valid reference clock can remove one alias without
    # adding any new primitive event unit.
    print('PASS exact two-clock phase covariance and irrational-ratio analysis')
    print('LIMIT: this assumes the observer knows cross-calibrated clock ratio.'
          ' Two named clocks are not independent sources merely by label.')
if __name__=='__main__':main()
