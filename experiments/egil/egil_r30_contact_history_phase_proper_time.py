#!/usr/bin/env python3
"""Egil R30: physical time is path-dependent even between matching contacts.

First model: *assumed Minkowski metric* in 1+1, an idealized reunion of
physical clocks. This is the standard twin-clock effect, not a GTRCM
generation of Lorentz geometry.

Second model: a non-exact clock-comparison 1-form illustrates contact/path
holonomy; it is NOT automatically a physical GR proper-time form.
"""
from fractions import Fraction as Q
from math import sqrt
import sympy as s
import json

def main():
    speed=Q(3,5)     # v/c
    duration=Q(2)    # coordinate-time units
    stationary=duration
    travelling=duration*s.sqrt(1-s.Rational(speed.numerator,speed.denominator)**2)
    assert stationary==2
    assert s.simplify(travelling-s.Rational(8,5))==0
    assert stationary/travelling==s.Rational(5,4)
    # Every clock with a fixed proper phase generator Omega has
    # delta_phi = Omega * delta_tau. Ratios are independent of Omega.
    Omega=s.symbols("Omega",positive=True)
    assert s.simplify(Omega*stationary/(Omega*travelling)-s.Rational(5,4))==0
    # Generic contact 1-form alpha = u dv (NOT Lorentz proper time).
    u,v=s.symbols('u v',real=True)
    form_u=s.Integer(0)
    form_v=u
    # Route A: (0,0)->(1,0)->(1,1); Route B via (0,1)
    route_a=s.integrate(form_v.subs(u,1),(v,0,1))
    route_b=s.integrate(form_v.subs(u,0),(v,0,1))
    assert (route_a,route_b)==(1,0)
    curl=s.diff(form_v,u)-s.diff(form_u,v)
    assert curl==1
    return {
      "status":"PASS",
      "special_relativity_assumed":"1+1 Minkowski metric with c=1",
      "same_reunion_events":True,
      "stationary_proper_time":str(stationary),
      "idealized_out_and_back_proper_time":str(travelling),
      "stationary_over_traveller_phase_ratio":str(stationary/travelling),
      "contact_one_form":"u dv; distinct path integrals 1 and 0, curl du∧dv=1",
      "not_derived":"Lorentz metric, equivalence principle, clock Hamiltonian, actual coupling, global quantum-gravity physics"}
if __name__=="__main__":
    print(json.dumps(main(),indent=2,ensure_ascii=False))
