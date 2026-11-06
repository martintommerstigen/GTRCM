#!/usr/bin/env python3
"""Riss R7b: sourced dynamics cannot be identified without a probe/backaction model.

Chosen exact models only. Coupled source/instrument pairs are indistinguishable
under the ONE calibrated? no: the UNCALIBRATED reported data. Do not treat as
claims about a physical probe or as a fundamental GTRCM event-law generator.
"""
from fractions import Fraction as F
from itertools import product


def source(a,b):
    a,b=F(a),F(b)
    assert a>0 and b>0
    return a,b


def observed(src, instrument):
    a,b=src
    s,t=instrument
    assert s>0 and t>0
    return a*s,b*t


def event_report(rates):
    a,b=rates
    return (2*a+b, b/(2*a+b))


def recover_given_calibration(reported,instrument):
    x,y=reported
    s,t=instrument
    return x/s,y/t


def main():
    checks=[]
    def ck(name,expr):
        assert expr,name
        checks.append(name)

    physical_A=source(1,1)
    physical_B=source(F(3,4),F(3,2))
    ck("two different uninstrumented laws",physical_A!=physical_B)
    ck("different uninstrumented event types",event_report(physical_A)!=event_report(physical_B))
    instrument_A=(F(1),F(1))
    instrument_B=(F(4,3),F(2,3))
    measured_A=observed(physical_A,instrument_A)
    measured_B=observed(physical_B,instrument_B)
    ck("same complete observed rate pair",measured_A==measured_B==(F(1),F(1)))
    ck("same observed waiting and type probability",event_report(measured_A)==event_report(measured_B))
    ck("calibration distinguishes the sources",recover_given_calibration(measured_A,instrument_A)!=recover_given_calibration(measured_B,instrument_B))
    ck("reconstruct A with known calibration",recover_given_calibration(measured_A,instrument_A)==physical_A)
    ck("reconstruct B with known calibration",recover_given_calibration(measured_B,instrument_B)==physical_B)
    ck("probe alters B not A",observed(physical_B,instrument_B)!=physical_B)

    # Continuum of source/instrument pairs all map to the same readout.
    for a in (F(1,4),F(1,2),F(3,4),F(1),F(3,2),F(2),F(4)):
        for b in (F(1,4),F(1),F(3,2),F(3)):
            src=(a,b)
            ins=(F(1)/a,F(1)/b)
            ck(f"alias_{a}_{b}",observed(src,ins)==(F(1),F(1)))

    # A sensor that only reports the total event count cannot even distinguish
    # 1+1+1 from 3/4+3/4+3/2. It must distinguish the event types as well.
    ck("count-identifiability fails for two physical sources",event_report(physical_A)[0]==event_report(physical_B)[0])
    ck("type probe separates when source unperturbed",event_report(physical_A)[1]!=event_report(physical_B)[1])

    # With a known common calibration (not unknown, not source-dependent),
    # the measured rates can be corrected. This is a conditional positive path.
    calibrations=((F(1),F(1)),(F(2),F(1)),(F(1),F(3)),(F(4,3),F(2,3)))
    for i, ins in enumerate(calibrations):
        for name,src in (("A",physical_A),("B",physical_B)):
            ck(f"known_calibration_{i}_{name}",recover_given_calibration(observed(src,ins),ins)==src)

    print("RISS R7b: PASS",len(checks),"exact source/probe alias checks")
    print("unperturbed source A",physical_A,"source B",physical_B)
    print("instrumented observed law A",measured_A,"B",measured_B)
    print("NEG: identical complete instrumented traces do not identify unperturbed source if instrument coupling is unknown")
    print("POS: verified source-instrument calibration can recover in this multiplicative two-parameter REP")
    print("OPEN: physical source/instrument disentanglement and actual GTRCM continuation law")

if __name__=='__main__':
    main()
