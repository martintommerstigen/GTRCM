#!/usr/bin/env python3
"""Egil R15b: finite phase probes cannot certify absence of change.

Tests a precise class of rationally scheduled observations. It is a
mathematical identifiability result, not a new ontology or universal
theorem about all clocks.
"""
from fractions import Fraction as F
from math import lcm
import json

def invisible_frequency(stamps):
    n=1
    for t in stamps:
        n=lcm(n,t.denominator)
    assert n>=1
    assert all((n*t).denominator==1 for t in stamps)
    return n

def audit():
    tested_schedules=[
        [F(0),F(1),F(2),F(3)],
        [F(0),F(1,2),F(1),F(3,2)],
        [F(0),F(1,2),F(1,3),F(2,5),F(7,12),F(3,7)],
        [F(1,17),F(5,19),F(8,23)]
    ]
    rows=[]
    for times in tested_schedules:
        k=invisible_frequency(times)
        assert all((k*t)%1==0 for t in times)
        # Fast phase source rho(t)=base + amp*cos(2*pi*k*t)
        # is observationally identical to static rho=base+amp at all times.
        # At t=1/(2*k), source is base-amp, unlike static base+amp.
        hidden=F(1,2*k)
        assert (k*hidden)%1==F(1,2)
        assert all(hidden!=t for t in times)
        rows.append({"sample_times":[str(t) for t in times],
                     "winding_cycles_per_observer_unit":k,
                     "hidden_opposite_phase_time":str(hidden),
                     "sample_all_same_as_constant":True})
    # Two instances indistinguishable on integer reads, distinct at half read
    integer_times=[F(j) for j in range(6)]
    k=invisible_frequency(integer_times)
    assert k==1
    assert (k*F(1,2))%1==F(1,2)
    return {"status":"PASS", "schedules":rows,
            "proof":"lcm denominators gives k with k*t_j integers. Sine/cosine agree at all samples; unsampled phases differ.",
            "not_proved":"general physical dynamics, existence of unlimited high-frequency modes, real instrument bandwidth"}

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
