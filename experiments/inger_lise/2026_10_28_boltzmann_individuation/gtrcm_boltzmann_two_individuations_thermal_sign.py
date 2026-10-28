#!/usr/bin/env python3
"""Exact conditional result: same bounded thermal source, TWO physically
different individuating channels (single-site occupancy X versus
parity X XOR Y). Shared Boltzmann calibration, different available
operational relations. Physical A/B comparator bits are actual parts
of SAME reversible source+apparatus microprocess; not external oracles.

SOURCE REP: X,Y independent, with E=eps(X+Y), 2-level each.
At beta eps=+ln2, p=P(X=1)=1/3.
At beta eps=-ln2, p=2/3 (bounded-spectrum inversion).
Physical prepared registers a=b=0:
 a'=a XOR X; b'=b XOR X XOR Y.
A records X; B records parity. Both actual physical reversible
contact gates, 16/16 global microstates, energy unchanged (degenerate
register energy is a modeled assumption).
A output distinguishes beta signs, B outcome is IDENTICAL distribution
for +beta and -beta. Both acquire source information under equal-sign
preparations; the amount need not rank ability to distinguish beta sign.
All precise rational probabilities tested across all 4 microstates.
"""
from fractions import Fraction as Q
from itertools import product
from math import log2,log
import json
from pathlib import Path

def push(x,y,a,b):
    a^=x
    b^=x
    b^=y
    return x,y,a,b
def pull(x,y,aa,bb):
    bb^=y
    bb^=x
    aa^=x
    return x,y,aa,bb

allout=set()
for state in product(range(2),repeat=4):
    out=push(*state)
    assert pull(*out)==state
    assert out[:2]==state[:2]
    assert out[0]+out[1]==state[0]+state[1]
    allout.add(out)
assert len(allout)==16
print("PASS full 16/16 reversible physical source and two differentiated instrument state mapping")

def binary_entropy(q):
    q=float(q)
    return -sum(v*log2(v) for v in (q,1-q) if v>0)
def measure(r):
    # r=exp(-beta*epsilon), p=r/(1+r) in canonical world.
    p=r/(1+r)
    whole={}
    A={0:Q(0),1:Q(0)}
    B={0:Q(0),1:Q(0)}
    joint={}
    for x,y in product(range(2),repeat=2):
        probability=(p if x else 1-p)*(p if y else 1-p)
        outcome=push(x,y,0,0)
        assert outcome==(x,y,x,x^y)
        whole[(x,y)]=probability
        A[outcome[2]]+=probability
        B[outcome[3]]+=probability
        joint[(outcome[2],outcome[3])]=joint.get((outcome[2],outcome[3]),Q(0))+probability
    assert sum(whole.values())==sum(A.values())==sum(B.values())==Q(1)
    assert B[1]==2*p*(1-p)
    assert len(joint)==4
    return {"r":str(r),"p_x1":str(p),"A_x1":str(A[1]),"B_parity1":str(B[1]),
            "source_microstates":{f"{x}{y}":str(q) for (x,y),q in whole.items()},
            "A_outcome_entropy_bits":binary_entropy(A[1]),
            "B_outcome_entropy_bits":binary_entropy(B[1]),
            "joint_A_B_entropy_bits":sum([binary_entropy(p)]*2),
            "A":A,"B":B,"p":p}

positive=measure(Q(1,2))  # beta eps=+ln2
negative=measure(Q(2,1))  # beta eps=-ln2
assert positive["A"][1]==Q(1,3)
assert negative["A"][1]==Q(2,3)
assert positive["B"]==negative["B"]=={0:Q(5,9),1:Q(4,9)}
assert positive["B_outcome_entropy_bits"]>positive["A_outcome_entropy_bits"]
assert abs(positive["joint_A_B_entropy_bits"]-2*positive["A_outcome_entropy_bits"])<1e-12
# Equal priors for two canonical regimes; one physically prepared
# A-outcome yields optimal Bayes success 2/3, B only 1/2.
tv_A=abs(positive["A"][1]-negative["A"][1])
tv_B=abs(positive["B"][1]-negative["B"][1])
assert tv_A==Q(1,3) and tv_B==0
optA=(1+tv_A)/2
optB=(1+tv_B)/2
assert optA==Q(2,3) and optB==Q(1,2)
# For a single *canonical* source state, A&B combined can reconstruct x,y.
assert all((a,a^b)==(x,y) for x,y in product(range(2),repeat=2) for a,b in [(x,x^y)])
print("CANONICAL_SIGN beta_epsilon=+ln(2):",positive["source_microstates"])
print("CANONICAL_SIGN beta_epsilon=-ln(2):",negative["source_microstates"])
print("PHYSICAL_A_P_x1",positive["A_x1"],negative["A_x1"])
print("PHYSICAL_B_P_parity1",positive["B_parity1"],negative["B_parity1"])
print("SAME_B_DISTRIBUTION_BUT_DISTINCT_A=PASS")
print("OPERATIONAL_SIGN_CLASSIFICATION_SINGLE_PROBE A",optA,"B",optB)
print("H_A_bits",positive["A_outcome_entropy_bits"],
      "H_B_bits",positive["B_outcome_entropy_bits"],
      "H_A_B_joint_bits",positive["joint_A_B_entropy_bits"])
print("NOTE: B gives HIGHER Shannon outcome uncertainty but ZERO distinguishing power for temperature inversion sign; more entropy not universal better observer")
print("NOTE: k_B exact J/K is an SI convention, physical thermal behavior depends on dimensionless beta*epsilon. Both regimes experience same microphysics, different quotient.")
data={str(label):{k:v for k,v in obj.items() if k not in ("A","B","p")}
      for label,obj in (("positive_beta",positive),("negative_beta",negative))}
data.update({"model":"source XY two energy levels, physical detector A reads X, B reads X XOR Y",
             "all_world_16_microstate_gate_bijective":True,
             "same_joint_physical_law":True,
             "equal_prior_temperature_sign_success_A":str(optA),
             "equal_prior_temperature_sign_success_B":str(optB),
             "kB_role":"energy-temperature entropy unit conversion, not an independently dimensionless prediction",
             "limitations":"Source energy levels, canonical preparations, detector couplings, bounded negative temperature and blank registers are all REP; cannot infer natural temperature or conscious agency from this model",
             "status":"REP/DER/DEM/NEG; not GEN"})
Path(__file__).with_name("gtrcm_boltzmann_two_individuations_thermal_sign_results.json").write_text(json.dumps(data,ensure_ascii=False,indent=2))
