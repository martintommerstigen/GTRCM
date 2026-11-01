#!/usr/bin/env python3
"""R26: same allowed six response operations, SAME constrained CFS action minimum,
but CONTINUUM of different physically preparable participation measures.

Fixed rank-one projector sector C^2, spin n=1. Directions theta_j=j*pi/6.
w_j(t)=(1+(-1)^j*t)/6, -1<t<1, all six weights positive.
S(t)=3/16, trace=1, volume=1, boundedness T=3/8 independent of t.
Yet an explicitly reversible source+source+witness XOR interaction can record
P(equal two sampled projector responses) = (1+t*t)/6.

The source sampling preparations and reversible equality gate are ASSUMED
physical access (REP) and not fundamental P6 law GEN; the selector remains
underdetermined, even before any space, time or particle is modelled.
"""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as s

z=s.symbols("z",real=True)
OVERLAP_SQUARED=[s.S.One,s.Rational(3,4),s.Rational(1,4),
                 s.S.Zero,s.Rational(1,4),s.Rational(3,4)]
def kernel(i,j):
    c=OVERLAP_SQUARED[(i-j)%6]
    return c*c/2
def weights(t):
    t=s.S(t)
    return [(1+(-1)**j*t)/6 for j in range(6)]
def pair_action(t):
    w=weights(t)
    return s.factor(sum(w[i]*w[j]*kernel(i,j) for i in range(6) for j in range(6)))
def same_probability(t):
    return s.factor(sum(x*x for x in weights(t)))
def witness_event(i,j,w):
    # Actually changes a physical bit. No overwritten or passive readout.
    return (i,j,w^(i==j))
def inverse_event(i,j,w):
    return witness_event(i,j,w)

def run(out="r26_cfs_same_support_continuous_degeneracy.json"):
    S=pair_action(z)
    P=same_probability(z)
    assert S==s.Rational(3,16)
    assert s.simplify(P-(1+z*z)/6)==0
    assert s.diff(S,z)==0 and s.diff(S,z,2)==0
    assert s.diff(P,z)!=0
    assert all(witness_event(*witness_event(i,j,w))==(i,j,w)
       for i,j,w in product(range(6),range(6),(0,1)))
    rows=[]
    for t in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
        S0=pair_action(t);P0=same_probability(t)
        positive_all=all(w>0 for w in weights(t))
        assert S0==s.Rational(3,16)
        assert sum(weights(t))==1
        assert P0==(1+s.Rational(t)**2)/6
        rows.append({"preparation_asymmetry":str(t),
           "positive_six_supports":positive_all,
           "causal_action":str(S0),
           "volume":"1","mean_trace":"1",
           "CFS_boundedness_T":str(2*S0),
           "reversible_witness_flip_probability":str(P0)})
    assert rows[0]["reversible_witness_flip_probability"]=="1/6"
    assert rows[2]["reversible_witness_flip_probability"]=="5/24"
    assert rows[-1]["reversible_witness_flip_probability"]=="1/3"
    assert all(r["positive_six_supports"] for r in rows[:-1])
    # The particular t=1 boundary has only 3 occupied operator supports;
    # for all interior t the EXACT SAME SIX possible and occupied operations.
    return_data={"status":"R26 exact DER/NEG for restricted normalized rank-one projector CFS sector; all real arithmetic",
      "fixed_physical_response_repertoire":"the same 6 distinct rank-one projectors theta_j=j*pi/6; no new possibilities as t varies in (-1,1)",
      "family":"w_j(t)=[1+(-1)^j t]/6, -1<t<1",
      "causal_action_identically":"3/16",
      "first_and_second_action_derivative_wrt_t":["0","0"],
      "constant_measure_constraints":{"total_volume":"1","mean_trace":"1","boundedness_T":"3/8"},
      "physically_reversible_joint_event":"(source_i,source_j,witness_w)->(i,j,w XOR [i=j]), permutation of 72 full states",
      "physical_witness_expected_reaction_probability":"(1+t²)/6, assuming independently physically prepared pair draws",
      "constant_action_different_probe_consequences":True,
      "exact_examples":rows,
      "stronger_no_go":"Even fixed operator candidate set, same action minimum, same CFS constraints and all six positive supports do not fix the actual participation measure. Some present consequences differ under explicitly modelled reversible witness event.",
      "limitations":["The equality-controlled witness and independent pair preparation are selected physical interactions.",
           "The proof is for a constrained rank-one operator subset, not an unrestricted global CFS uniqueness theorem.",
           "The general nonuniqueness of causal action minimizers was already known and discussed by CFS authors.",
           "The CFS action formula is published prior work. No unique quantum/GR/Standard Model constants derived.",
           "Sampling probabilities are part of the chosen measure/preparation; not derived measurement Born statistics."]}
    Path(out).write_text(json.dumps(return_data,indent=2,ensure_ascii=False)+"\n")
    print("PASS R26: continuous degeneracy S(t)=3/16, dS/dt=d²S/dt²=0.")
    print("PASS R26: fixed 6-support physical response repertoire for all |t|<1.")
    print("PASS R26: reversible 72-state witness distinguishes t=0 (1/6) from t=1/2 (5/24).")
    return return_data
if __name__=="__main__":run()
