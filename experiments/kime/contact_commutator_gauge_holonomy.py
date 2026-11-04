#!/usr/bin/env python3
"""Kime R74: same measured contact-order asymmetry as gauge-invariant
loop curvature, if an operational connection is ASSUMED.

Connection 1-form A=(-k*y/2)dx + (k*x/2)dy; curvature dA = k dx∧dy.
For axis rectangle with oriented lengths a,b: ∮A=k*a*b.
Gauge change A->A+dχ for arbitrary quadratic polynomial χ leaves
the closed integral unchanged by telescoping physical endpoint terms.
This matches R71 Heisenberg operation commutator Δz=k*a*b.
Phase exp(i q∮A) would be observable only with separately justified
coherent phase, charge q, source preparation and interferometer.
Standard Stokes/gauge holonomy, NOT derived Yang–Mills laws.
"""
from fractions import Fraction as F
from itertools import product

def chi(x,y,coef):
    u,v,w,z=coef
    return u*x*x+v*x*y+w*y*y+z*x

def segment(p,q,k,coef):
    x,y=p; X,Y=q
    if y==Y:
        base=-k*y*(X-x)/2
    elif x==X:
        base=k*x*(Y-y)/2
    else:raise ValueError('only axis segments')
    return base+chi(X,Y,coef)-chi(x,y,coef)

def loop(x,y,a,b,k,coef):
    points=((x,y),(x+a,y),(x+a,y+b),(x,y+b),(x,y))
    return sum((segment(p,q,k,coef) for p,q in zip(points,points[1:])),F(0))

def main():
    checks=0
    gauges=[(F(0),)*4, (F(1),F(2),F(3),F(-1)),
            (F(1,3),F(-2,7),F(5,4),F(1,6))]
    for x,y,a,b,k,coef in product((F(0),F(1,3)),
                                  (F(0),F(-1,4)),
                                  (F(1,5),F(-3,10)),
                                  (F(1,2),F(-1,6)),
                                  (F(0),F(1),F(-2)),
                                  gauges):
        target=k*a*b
        assert loop(x,y,a,b,k,coef)==target
        assert loop(x,y,b,a,k,coef)==target
        checks+=1
    print('PASS',checks,'exact rational gauge-invariant loop-integral controls')
    print('Curvature F_xy=k; loop flux k*a*b agrees R71 noncommutative contact commutator.')
    print('Pure gauge dchi changes open path endpoint phase, but not closed loop flux.')
    print('LIMIT: connection one-form, base R2, actual phase-sensitive comparison and q all assumed.')
    print('NEG: nonzero contact holonomy alone does not choose Maxwell or Yang-Mills Lagrangian.')
if __name__=='__main__':main()
