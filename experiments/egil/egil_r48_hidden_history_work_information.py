#!/usr/bin/env python3
"""Egil R48 — hidden physical history can become available as a work resource.

Continuing the fully reversible GF(2) law from R46:
    (x,m) -> (m,x XOR m).
For uniform fine preparations, define visible Y=x_(t+1), earlier H=x_t
and later target Z=x_(t+2)=H XOR Y.

Without the historical comparator H, Z given Y is fair. With H, Z is
fully predictable, so conditional mutual information I(Z;H|Y)=1 bit.
If H is measured through a binary-symmetric imperfect contact with
error epsilon, available information is 1-h2(epsilon) bits.

An IDEAL, physically implemented isothermal binary information engine
would have informational extra-work bound k_B T ln(2) I_bits. It is not
automatically accessible work; feedback costs, implementation and
erasure must be included. This is standard Szilard/Landauer physics
under assumed thermodynamic infrastructure, not a new GTRCM law.

External empirical relevance:
Lokesh Muruga et al., 'The extraction of work from hidden degrees of
freedom', Nature Physics, published 16 October 2026,
doi:10.1038/s41567-026-03442-w.
They actually demonstrate work extraction from bath memory under a
double-measurement protocol; this program is NOT their fitted model.

33 epsilon conditions including both extremes, all exact joint counts
and analytical entropy formulas.
"""
from fractions import Fraction as F
from itertools import product
import math
import json

def Fmap(x,m):
    return m,x^m

def h2(p):
    if p in (0,1): return 0.
    return -p*math.log2(p)-(1-p)*math.log2(1-p)

def entropy_distribution(probs):
    return -sum(float(p)*math.log2(float(p)) for p in probs if p)

def distributions():
    rows=[]
    for H,M in product((0,1), repeat=2):
        Y,_=Fmap(H,M)
        after=Fmap(*Fmap(H,M))
        Z=after[0]
        assert Z==(H^Y)
        rows.append((H,Y,Z))
    assert len(set(rows))==4
    assert set((H,Y) for H,Y,Z in rows)==set(product((0,1),repeat=2))
    assert set((Y,Z) for H,Y,Z in rows)==set(product((0,1),repeat=2))
    return rows

def available_information(eps):
    assert F(0)<=eps<=F(1,2)
    # Probability of error E independent of true hidden history H.
    # Hist H and current Y independently uniform.
    joint={}
    for H,Y in product((0,1),repeat=2):
        Z=H^Y
        for E in (0,1):
            p=F(1,4)*(eps if E else F(1)-eps)
            marker=H^E
            joint[(H,Y,Z,marker)]=p
    assert sum(joint.values())==1
    # Conditional H(Z|Y) = 1 exactly and H(Z|Y,marker) = h2(eps)
    # since target is Z=(Y XOR marker XOR E).
    p=float(eps)
    I=1-h2(p)
    assert -1e-12<=I<=1+1e-12
    return {"sensor_error_epsilon":str(eps),
            "extra_info_bits":I,
            "ideal_additional_work_in_kBT_units":I*math.log(2),
            "minimum_symmetric_memory_erasure_cost_kBT_for_full_bit":math.log(2),
            "joint_distribution_terms":len(joint)}

def run():
    rows=distributions()
    test=[available_information(F(k,64)) for k in range(33)]
    assert test[0]["extra_info_bits"]==1
    assert abs(test[-1]["extra_info_bits"])<1e-14
    assert all(test[i+1]["extra_info_bits"]<=test[i]["extra_info_bits"]+1e-14
               for i in range(len(test)-1))
    # Unread hidden history is a poor apparent 'law', measured history
    # predicts target perfectly; no fundamental randomness created.
    return {"status":"PASS",
      "fine_state_histories":rows,
      "I_future_hidden_history_given_present_bits":1,
      "number_noisy_contact_probes":len(test),
      "probe_quality_sweep":test,
      "central_result":"Physically accessible past distinction can alter effective predictive law and (subject to thermodynamic constraints) information-to-work capacity, without changing fine reversible dynamics.",
      "thermodynamic_warning":"Work upper bound requires an actual engine and energy bookkeeping; bit reset can compensate the gain. No free energy from equilibrium is created.",
      "not_derived":"why the reversible update or the contact channel/thermal bath exists, why its physical temperature, or any general fundamental stochastic law."}
if __name__=="__main__":
    print(json.dumps(run(),indent=2,ensure_ascii=False))
