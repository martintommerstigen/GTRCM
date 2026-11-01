#!/usr/bin/env python3
"""R23: exact finite no-go for a relabel-invariant chooser of two
symmetry-related reversible response laws, and constructive CORRELATED
internal, reversible witness-mediated response breaking that symmetry.

No fundamental physical objects assumed by interpretation; the four named
bits and selected permutation law are explicit REPRESENTATIONS. Neither
no-go nor constructive world determines nature's true local contact law.
"""
from itertools import product
from collections import Counter
from pathlib import Path
import json

def exchange(s):
    """Exchange two physical source and witness roles together."""
    x,y,u,v=s
    return (y,x,v,u)

def A(x,y):return (x,y^x)
def B(x,y):return (x^y,y)

def conjugated(g,s):
    u=tuple(reversed(s))
    return tuple(reversed(g(*u)))

def physically_reversible_event(s):
    """Two symmetry-conjugate transpositions, else identity."""
    pairs={
       (1,0,0,0):(1,1,1,0),
       (1,1,1,0):(1,0,0,0),
       (0,1,0,0):(1,1,0,1),
       (1,1,0,1):(0,1,0,0),
    }
    return pairs.get(s,s)

def run():
    assert all(conjugated(A,p)==B(*p) for p in product((0,1),repeat=2))
    assert A!=B
    # An equivariant deterministic choice f(d) from a symmetry-fixed
    # datum d into a law-orbit {A,B} would have to be both law choices.
    laws=(0,1)
    swap_law=lambda v:1-v
    fixed_choices=[v for v in laws if v==swap_law(v)]
    assert fixed_choices==[]

    states=list(product((0,1),repeat=4))
    images=[physically_reversible_event(s) for s in states]
    assert len(set(images))==len(states)==16
    assert all(physically_reversible_event(physically_reversible_event(s))==s
               for s in states)
    assert all(physically_reversible_event(exchange(s))==
               exchange(physically_reversible_event(s))
               for s in states)

    # Actual distinguishable, physically prepared change with blank witness:
    observed={}
    for s in [(1,0,0,0),(0,1,0,0)]:
        nxt=physically_reversible_event(s)
        assert nxt[:2]==(1,1)
        assert nxt[2:] == s[:2] # the originally asymmetric source is now an internal trace
        observed["".join(map(str,s))]="".join(map(str,nxt))
    assert observed["1000"]=="1110"
    assert observed["0100"]=="1101"

    fixed=sum(physically_reversible_event(s)==s for s in states)
    assert fixed==12
    cycles=Counter()
    visited=set()
    for s in states:
        if s in visited:continue
        t=s;count=0
        while t not in visited:
            visited.add(t);count+=1;t=physically_reversible_event(t)
        assert t==s
        cycles[count]+=1
    assert cycles=={1:12,2:2}

    data={"status":"R23 exact NEG/DEM; symmetry-selection obstruction and internal witness",
      "symmetry":"simultaneous role swap x↔y,w_x↔w_y",
      "law_orbit":["CNOT_x_to_y","CNOT_y_to_x"],
      "conjugacy_verified_on_all_two_bit_inputs":True,
      "symmetry_fixed_single_law_choices":len(fixed_choices),
      "no_go":"For a symmetry-fixed input with a free transitive law orbit, no deterministic equivariant map can output exactly one law. A symmetry-breaking physical fact or additional constraint must be supplied.",
      "constructed_full_event":{"full_states":16,"unique_images":16,
        "globally_reversible":True,"commutes_with_source_witness_exchange":True,
        "cycle_sizes":dict(cycles),"prepared_reactions":observed},
      "internal_effect":"The actual asymmetric prepared source triggers a joint reversible event and the physical witness stores which role was active; no exterior oracle assigns its label.",
      "limitations":["The physical four-channel XOR permutation is chosen, not derived from P0–P11.",
           "An invariant law selector may output a set or distribution, but not a single member without extra asymmetry.",
           "This no-go forbids symmetry-invariant deterministic CHOICE from symmetric data; it does not forbid actual spontaneous outcomes with extra physical dynamics.",
           "Finite gates are not quantum measurement, mass, GR, Born or field-theoretic law GEN."]}
    Path(__file__).with_name("r23_symmetry_law_selection.json").write_text(
       json.dumps(data,indent=2,ensure_ascii=False)+"\n")
    print("PASS: neither of two exchange-related laws is a symmetry-fixed deterministic selection.")
    print("PASS: 16/16 reversible whole states; event equivariant under role exchange.")
    print("PASS: source-derived orientation written into physically transforming witness, not erased.")
    return data
if __name__=="__main__":run()
