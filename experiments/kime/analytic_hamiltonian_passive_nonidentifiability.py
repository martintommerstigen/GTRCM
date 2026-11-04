#!/usr/bin/env python3
"""Kime R66: PASSIVE all-time evidence on an invariant submanifold
cannot uniquely identify an analytic, energy-positive Hamiltonian law.

Two different entire analytic, time-independent Hamiltonians on same
classical (x,px,y,py) phase space:
H_k = (px²+py²)/2 + k*y²/2, for k=1 or 4.
Both symplectic, reversible, time-translation invariant, nonnegative
energy and have identical full 4-coordinate passive trajectories for
all preparations y=py=0, all real t, all px,x.
Prepared perturbation y0=epsilon, py0=0 reveals different oscillator
return frequencies sqrt(k). The physically admissible intervention must
have the same x/px/y0/py0 baseline in the two candidate mechanisms.
Unlike R33's smooth outside-region trick, both global laws are analytic.
This is an elementary inverse problem NEG, not a new physics discovery.
"""
from fractions import Fraction as F
from math import cos,sin,sqrt,isclose,pi
from itertools import product

def dynamics(x,px,y,py,k,t):
    w=sqrt(float(k))
    return (x+px*t,px,
            y*cos(w*t)+py/w*sin(w*t),
            -y*w*sin(w*t)+py*cos(w*t))

def energy(x,px,y,py,k):
    return (px*px+py*py+k*y*y)/2

def main():
    passive=0
    for x,px in product((-3.,0.,1.5),(0.25,1.0,2.)):
        for t in (-3,-1,-.3,0,.12,2,10,100):
            a=dynamics(x,px,0.,0.,1,t)
            b=dynamics(x,px,0.,0.,4,t)
            assert a==b
            assert isclose(energy(*a,1),energy(x,px,0.,0.,1))
            assert isclose(energy(*b,4),energy(x,px,0.,0.,4))
            passive+=1
    eps=F(1,100)
    t=pi/2
    a=dynamics(0.,1.,float(eps),0.,1,t)
    b=dynamics(0.,1.,float(eps),0.,4,t)
    assert abs(a[2])<1e-13
    assert isclose(b[2],-float(eps),abs_tol=1e-13)
    assert isclose(a[0],b[0]) and a[1]==b[1]
    assert abs(a[2]-b[2])==float(eps) or isclose(abs(a[2]-b[2]),float(eps),abs_tol=1e-13)
    for k,sol in ((1,a),(4,b)):
        assert isclose(energy(*sol,k),energy(0.,1.,float(eps),0.,k),rel_tol=1e-12)
    print("PASS passive full-state trajectories:",passive,"per Hamiltonian law, exactly equal")
    print("Same physical prepared transverse perturbation epsilon=",eps)
    print("t=pi/2 y_k=1:",round(a[2],12),"y_k=4:",round(b[2],12))
    print("Same source x,px in BOTH; differing transverse response and frequencies 1,2.")
    print("Both flows entire-analytic Hamiltonian, symplectic, reversible and energy-preserving.")
    print("NEG: any amount of passive time data on invariant submanifold cannot select k.")
    print("LIMIT: phase space, Hamiltonian, global clock, controlled prep and k introduced REP.")
if __name__=='__main__':main()
