#!/usr/bin/env python3
"""R9: minimal operative individuation under ACTUAL event/probe repertoire.

Reuses R8 reversible whole-world microevents F. A response is never a
mystical passive observer: readout writes into a PHYSICAL blank witness
register by a bijective CNOT. Observable signatures indicate which witness
could be prepared and coupled, not which microstates an analyst can label.

Partition refinement finds the smallest right congruence of an event monoid
for each chosen physical response access. Both results and source are exact.
"""
from __future__ import annotations
from itertools import product
from collections import defaultdict
from pathlib import Path
import json
from soelve_r8_local_law_and_records import update

STATES=tuple(product((0,1),repeat=6))
INDICES=("A","B","L","R","M","C")

def flip(s,index):
    w=list(s)
    w[index]^=1
    return tuple(w)

def witness_write(s,witness,observables):
    """Physical reversible source-witness interaction, with observed source not erased."""
    assert len(witness)==len(observables)
    return tuple(a^s[i] for a,i in zip(witness,observables))

def event_repertoire(indices):
    actions=[update]
    for i in indices:
        actions.append(lambda s, i=i:flip(s,i))
    return actions

def refine(observed,actions):
    """Nerode right congruence of reachable physical readouts under events."""
    labels={s:tuple(s[i] for i in observed) for s in STATES}
    trace=[len(set(labels.values()))]
    for i in range(20):
        signatures={s:(labels[s],tuple(labels[a(s)] for a in actions))
                    for s in STATES}
        uniq=sorted(set(signatures.values()))
        classes={v:i for i,v in enumerate(uniq)}
        nxt={s:classes[signatures[s]] for s in STATES}
        trace.append(len(uniq))
        # Convergence is equality of partitions, not numeric class IDs.
        a=defaultdict(set);b=defaultdict(set)
        for s in STATES:
            a[labels[s]].add(s);b[nxt[s]].add(s)
        if set(map(frozenset,a.values()))==set(map(frozenset,b.values())):
            return nxt,trace
        labels=nxt
    raise RuntimeError("No convergence")

def equivalent_partition(left,right):
    ls=defaultdict(set);rs=defaultdict(set)
    for s in STATES:
        ls[left[s]].add(s);rs[right[s]].add(s)
    return set(map(frozenset,ls.values()))==set(map(frozenset,rs.values()))

def observable_quotient(s):
    a,b,l,r,m,c=s
    return (l,r^m,a^b^c)

def reduced_update(z):
    l,v,t=z
    if t:return (v,v^l,t)
    return z

def run(out="r9_operative_quotient_results.json"):
    all_events=event_repertoire(range(6))
    passive_analytic=refine((2,),[update])
    only_l=refine((2,),all_events)
    many=[
        ("L",(2,),8),
        ("L_R",(2,3),16),
        ("L_A",(2,0),16),
        ("L_A_R",(2,0,3),32),
        ("L_A_B_R",(2,0,1,3),64)
    ]
    tab=[]
    for name,access,expect in many:
        partition,hist=refine(access,all_events)
        assert len(set(partition.values()))==expect,(name,hist)
        # Input w=0 produces actually distinguishable physical witness.
        for s in STATES:
            response=witness_write(s,(0,)*len(access),access)
            assert response==tuple(s[i] for i in access)
            assert witness_write(s,response,access)==(0,)*len(access)
        tab.append({"physical_preparable_witnesses":name,
                    "operative_classes":expect,
                    "refinement_classes":hist})
    # With only L witness and all physically available local flips:
    lab=only_l[0]
    predicted={s:observable_quotient(s) for s in STATES}
    assert equivalent_partition(lab,predicted)
    assert len(set(predicted.values()))==8
    assert len(set(passive_analytic[0].values()))==5
    # Prove quotient map is correct for EVERY current worldstate, no
    # memory of absolute site-identity required:
    for s in STATES:
        assert observable_quotient(update(s))==reduced_update(observable_quotient(s))
    # Irrelevant simultaneous A/B flip changes NO physically accessible L
    # consequences under the full selected action repertoire.
    for s in STATES:
        s2=flip(flip(s,0),1)
        assert lab[s2]==lab[s]
    result={
      "status":"REP/DER/DEM: physical readout + transition congruence, not consciousness or full law GEN",
      "microworld_states":len(STATES),
      "physical_readout":"for each chosen source bit x, a prepared witness w updates as w'=w XOR x (bijective, apparatus belongs to world)",
      "L_only_without_control":{
         "classes":len(set(passive_analytic[0].values())),
         "refinement":passive_analytic[1]},
      "available_controls":"existing R8 F, plus local reversible flips on each actually accessible physical register",
      "with_local_event_repertoire":tab,
      "minimal_operational_response_state":"(L, R XOR M, A XOR B XOR C)",
      "explicit_reduced_law":"if T=A xor B xor C=1: (L,V,T)->(V,V xor L,T); else unchanged",
      "exact_partition_equivalence":True,
      "exact_dynamics_intertwining":True,
      "gauge_like_unobservable_joint_A_B_flip":True,
      "limits":[
         "Analytic partition is not a magical readout: corresponding readout has its own reversible physical witness and prepared basis.",
         "No observer-independent enumeration of absolute sites needed inside quotient, but the mathematical model assumes six distinguishable register roles.",
         "Flip event repertoire selected; physical ability to prepare and enact those contacts not generated from ontology.",
         "L is a current operative response variable, not a persistent entity; its transient change suffices as individuation.",
         "No claim of physical observer consciousness, gravity, Born, spin2 generation or unique natural parameters." ]
    }
    Path(out).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS: 64 exact microstates -> 5 time-only / 8 active-probe operative classes.")
    print("PASS: richer physical witness repertoires 8,16,16,32,64 classes.")
    print("PASS: quotient dynamics is closed and exact on 3 physical XOR invariants.")
    print("PASS: witness copies actually update and can uncompute, no passive omniscient sensor.")
    return result
if __name__=="__main__":run()
