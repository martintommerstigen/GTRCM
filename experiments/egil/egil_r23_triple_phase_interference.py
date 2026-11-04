#!/usr/bin/env python3
"""Egil R23: third-order interference as falsification of a *specified*
phase-intensity response, not a derivation of a Born violation.

Assumes fixed path amplitudes for each shutter setting and same detector
response; these are experimental constraints. A higher-order response may
also arise from ordinary quantum dynamics + changing physical apparatus.
"""
from fractions import Fraction as F
from itertools import combinations
import sympy as s
import json

a,b,c,eta=s.symbols("a b c eta",real=True)
amps=(a,b,c)

def intensity(open_mask,power=2):
    amplitude=sum((amps[i] for i in range(3) if open_mask&(1<<i)),s.Integer(0))
    return s.expand(amplitude**power)

def inclusion_exclusion(power):
    return s.factor(sum(((-1)**(3-open_mask.bit_count()) * intensity(open_mask,power)
                        for open_mask in range(8)),s.Integer(0)))

def numeric(eta_value):
    def I(open_mask):
        n=open_mask.bit_count()
        return F(n*n)+eta_value*F(n**4)
    return sum((F((-1)**(3-mask.bit_count()))*I(mask) for mask in range(8)),F(0))

def run():
    i2=inclusion_exclusion(2)
    i4=inclusion_exclusion(4)
    assert i2==0
    assert s.simplify(i4-12*a*b*c*(a+b+c))==0
    values=[]
    for e in (F(0),F(1,10000),F(1,1000),F(-1,10000)):
        measurement=numeric(e)
        assert measurement==36*e
        values.append({"eta":str(e),"I3_equal_amplitudes":str(measurement)})
    assert values[1]["I3_equal_amplitudes"]=="9/2500"
    return {"status":"PASS",
            "three_path_quadratic_interference":str(i2),
            "three_path_quartic_interference":str(i4),
            "equal_path_amplitude_examples":values,
            "physical_predictions":"An otherwise identical three-path response with a nonzero quartic intensity coefficient yields nonzero third-order Sorkin residual.",
            "not_claimed":"That nature has quartic detector response, that I3 is necessarily Born violation, or that GTRCM fixes eta.",
            "controls_needed":"Equal path amplitudes, consistent shutter operation, genuine multi-path corrections, detector nonlinearity, source drift and background."}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
