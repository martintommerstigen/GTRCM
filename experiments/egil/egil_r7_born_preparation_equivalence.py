#!/usr/bin/env python3
"""Egil R7 (2026-11-04): A conditional qubit Born bridge and its missing premise.

No claim of deriving Hilbert space or operational equivalence from P0/P1a.
The two preparations are identical only under an ASSUMED full-density-state
description. All arithmetic on probabilities is exact (fractions).
"""
from fractions import Fraction as F
import json

def alternative(t, exponent=2):
    a,b=t**exponent,(1-t)**exponent
    return a/(a+b)

def audit():
    rows=[]
    for k in range(49):
        t=F(k,48)
        # 1) classical mixture t |0><0| + (1-t) |1><1|
        # 2) 50/50 mixture of |psi+>, |psi-> where
        #    |psi±>=sqrt(t)|0> ± sqrt(1-t)|1>.
        # Their diagonal entries agree and their off-diagonal terms cancel.
        classical=(t,F(0),1-t)
        coherent=(t,(F(1)-F(1))*t*(1-t),1-t)
        assert classical==coherent
        born_classical=t
        nonlinear_coherent=alternative(t,2)
        assert alternative(1-t,2)==1-nonlinear_coherent
        assert F(0)<=nonlinear_coherent<=F(1)
        if t not in (F(0),F(1,2),F(1)):
            assert nonlinear_coherent!=born_classical
        rows.append((str(t),str(born_classical),str(nonlinear_coherent)))
    t=F(3,4)
    assert alternative(t,2)==F(9,10)
    assert alternative(t,2)-t==F(3,20)
    # Conditional theorem: if both preparations have the same accessible
    # consequences for all relevant continuations, affine classical mixing
    # plus phase-sign blindness in this basis forces f(t)=t.
    return {"status":"PASS","exact_preparation_values":len(rows),
            "critical_t":"3/4",
            "classical_mixture":"3/4",
            "alternative_coherent_mixture":"9/10",
            "inconsistency":"3/20",
            "assumptions":["2D Hilbert-state geometry already chosen",
                           "same operational state for both ensembles",
                           "convex mixing of accessible records",
                           "perfectly distinguished basis states",
                           "phase-sign invariance for given measurement"],
            "not_derived":["Hilbert space","physical equivalence of preparation ensembles",
                           "amplitudes","Born without assumptions","actualization"]}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
