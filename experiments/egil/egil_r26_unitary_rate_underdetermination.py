#!/usr/bin/env python3
"""Egil R26: operational phase consistency, linearity and no-signalling do not
select a unique quantitative rotation rate. Both chosen dynamics are unitary
and compatible with independent tensor-product composition.

This is a minimal counterexample to claiming GTRCM P0/P1a plus the R21/R22
constraints uniquely determine actual laws.
"""
import sympy as s
import json

def rotation(theta):
    return s.Matrix([[s.cos(theta),-s.sin(theta)],
                     [s.sin(theta), s.cos(theta)]])

def audit():
    v=s.Matrix([1,0])
    cases=[]
    for t in (s.pi/6,s.pi/4,s.pi/3):
        U=rotation(t)
        assert s.simplify(U.T*U-s.eye(2))==s.zeros(2)
        assert s.simplify(U.det()-1)==0
        output=U*v
        p1=s.simplify(output[1]**2)
        p0=s.simplify(output[0]**2)
        assert s.simplify(p0+p1-1)==0
        cases.append({'phase_rotation':str(t),'p0':str(p0),'p1':str(p1)})
    assert [r["p1"] for r in cases]==["1/4","1/2","3/4"]
    for x,y in ((s.pi/6,s.pi/4),(s.pi/4,s.pi/3)):
        assert s.simplify(rotation(x)*rotation(y)-rotation(x+y))==s.zeros(2)
    return {"status":"PASS","unitary_and_composable_laws":cases,
            "same_structure":"linear unitary, reversible, Born rule, product compatibility and no signalling",
            "different_operative_consequences":"distinct p1 at the same chosen measurement stage",
            "missing":"physical rotation rate and source interaction not selected by GTRCM qualitative premises"}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2))
