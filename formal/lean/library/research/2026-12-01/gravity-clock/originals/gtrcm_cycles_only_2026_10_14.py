#!/usr/bin/env python3
"""Clocks are cycles: continuous phase REP, exact DER, numerical DEM.

Chosen phases and s are mathematical representation only, not ontology or a
physical universal time. Count cycles relative to a second physically defined
process. No gravity, internal relation-count or physical particle is derived.
Requires only Python 3 standard library.
"""
import math


def simpson(f, a, b, n=100000):
    assert n % 2 == 0 and n > 0
    h = (b-a)/n
    total = f(a) + f(b)
    for j in range(1, n):
        total += (4 if j % 2 else 2)*f(a+j*h)
    return total*h/3


def phase_probe(g):
    assert 0 <= g < 1
    speed = lambda theta: 1-g*math.sin(theta)
    period = simpson(lambda theta: 1/speed(theta),0,2*math.pi)
    analytic_period = 2*math.pi/math.sqrt(1-g*g)
    assert abs(period/analytic_period - 1)<2e-10
    lo,hi=math.pi/2-.1,math.pi/2+.1
    window = simpson(lambda theta:1/speed(theta),lo,hi)/period
    return math.sqrt(1-g*g),period/(2*math.pi),window


def main():
    print("g   cycles(A)/cycles(B)   period(A)/period(B)   phase sector fraction(A)   C")
    for g in (0,.25,.5,.75,.9,.99):
        ratio,period_ratio,window=phase_probe(g)
        C_sector=.2/(2*math.pi)
        print(f"{g:.2f}   {ratio:.9f}   {period_ratio:.9f}   {window:.9f}   {C_sector:.9f}")
    g=.9
    ratio,_,A_sector=phase_probe(g)
    C_sector=.2/(2*math.pi)
    print("At g=.9 two clocks A and C can have the same cycle count ratio to B",ratio)
    print("but the marked phase-window probability differs by factor",A_sector/C_sector)
    print("occupancy near pi/2 relative to 3pi/2 for A:",(1+g)/(1-g))
    print("Cannot infer internal transition count or gravity from cycle ratio alone.")


if __name__ == "__main__":
    main()
