#!/usr/bin/env python3
"""R16-R17: internal witness and clock comparisons without primitive time.

All whole-response updates are reversible. Recorded direction emerges only
relative to an assumed physical preparation, not from an oriented t axis.
Relative clocks are reciprocal event-cycle comparisons; the common contact
event and cyclic register representation are imported assumptions.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,log2
from pathlib import Path
import json

def witness(x,w):
    return (x,w^x)

def H(probs):
    return -sum(p*log2(p) for p in probs if p)

def entropy(joint):
    n=sum(joint.values())
    total=H([v/n for v in joint.values()])
    def marginal(which):
        c=Counter()
        for k,v in joint.items(): c[k[which]]+=v
        return H([v/n for v in c.values()])
    hx,hw=marginal(0),marginal(1)
    return {"Hx":hx,"Hw":hw,"H_joint":total,
            "I_x_w":hx+hw-total}

def compare_clocks(m,n):
    # One ACTUAL shared physical meeting increments two local phase records.
    # No metric duration, no remote master tick.
    assert m>1 and n>1
    a=b=0
    seen={(a,b)}
    visits=0
    while True:
        a=(a+1)%m;b=(b+1)%n
        visits+=1
        if (a,b)==(0,0):break
        assert (a,b) not in seen
        seen.add((a,b))
    expected=m*n//gcd(m,n)
    assert visits==expected
    assert len(seen)==expected
    # This is relative count, not one unique physical rate.
    return {"internal_cycles":[m,n],"joint_meetings":visits,
            "revolutions":[visits//m,visits//n],
            "relative_turns_per_joint_contact":[str(F(1,m)),str(F(1,n))],
            "relative_turns_ratio":str(F(n,m))}
def main():
    allstates=[(x,w) for x in (0,1) for w in (0,1)]
    assert len({witness(*s) for s in allstates})==4
    assert all(witness(*witness(*s))==s for s in allstates)
    initial=Counter({(0,0):1,(1,0):1})
    after=Counter(witness(*s) for s in initial.elements())
    reverse=Counter(witness(*s) for s in after.elements())
    assert initial==reverse
    e0=entropy(initial);e1=entropy(after)
    assert e0=={"Hx":1.0,"Hw":0.0,"H_joint":1.0,"I_x_w":0.0}
    assert e1=={"Hx":1.0,"Hw":1.0,"H_joint":1.0,"I_x_w":1.0}
    equilibrium=Counter({s:1 for s in allstates})
    assert entropy(equilibrium)==entropy(Counter(witness(*s) for s in allstates))
    assert entropy(equilibrium)["I_x_w"]==0
    # Under reverse preparation (already correlated), witness loses record;
    # the update algebra by itself has no unique orienting direction.
    assert entropy(reverse)["Hw"]==0.0
    cycles={}
    for m,n in ((2,3),(3,5),(4,6),(5,7),(7,11)):
        cycles[f"{m},{n}"]=compare_clocks(m,n)
        reciprocal=compare_clocks(n,m)
        assert F(cycles[f"{m},{n}"]["relative_turns_ratio"])*F(
            reciprocal["relative_turns_ratio"])==1
    output={"status":"REP, exact finite DER/DEM, not global time or entropy GEN",
       "full_microevent":"(X,W)->(X,W XOR X)",
       "all_microstates_permuted":4,
       "prepared_blank_witness_entropy_before":e0,
       "prepared_blank_witness_entropy_after":e1,
       "closed_world_entropy_unchanged":True,
       "inverse_undoes_record_with_correlated_prep":True,
       "uniform_full_world_has_no_record_creation":True,
       "relative_clocks":cycles,
       "claim":"Conditional physical records supply a local arrow only after selecting an asymmetric preparation; reversible event algebra alone does not orient time. Two clocks compare cycles only through a physically realized shared contact.",
       "limits":["Clock periods and common shared contact imposed, not derived from difference alone.",
                 "Two-bit source/witness are a representational physical contact, not preexisting ontic objects.",
                 "Shannon H and uniform preparations are chosen statistical descriptions.",
                 "No physical duration, Lorentz metric, quantum Born rule or thermodynamic second law generated."]}
    out=Path(__file__).with_name("r16_r17_internal_clock_records.json")
    out.write_text(json.dumps(output,indent=2,ensure_ascii=False)+"\n")
    print("PASS R16: exact reversible source-witness map; 0->1 bit correlation with invariant full entropy.")
    print("PASS R16: uniform whole distribution unchanged; inverse removes apparent record.")
    print("PASS R17: five exact internally compared clock pairs, reciprocal phase rates.")
    return output
if __name__=="__main__":main()
