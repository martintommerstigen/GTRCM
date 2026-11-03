#!/usr/bin/env python3
"""Roger R41 — Operational scale is NOT an arbitrary coordinate renaming.

R37 warned that a wrongly privileged *probe encoding* can guarantee
uniqueness. R38 showed response-equivalence depends on the actual physical
probe and action repertoire. R41 separates physical change of interaction
from pure bijective recoding, using EXACT 2048-state action automata.

THEOREM (known): If T:X->X is a bijection, p'=p o T^-1 and
F'_a=T o F_a o T^-1, every finite future-response equivalence class maps
isomorphically under T. Thus closure class counts and every partition
refinement depth are preserved. We audit identity, complement, bit rotation
and Gray coding of all 11 world bits, for multiple probe families.
COUNTEREXAMPLE: With exactly one live local edge H_3 (0,3) and rewire,
a one-bit sensor at vertex 0 obtains 6 future-response classes, while the
same-bandwidth sensor at untouched vertex 4 obtains only 2.

This is finite representation/causal access geometry, NOT proof of physical
galaxy subject, microscopic atoms, GR or self-generated event laws.
"""
import sys,json
from collections import Counter

try: import roger_r38_relative_individuation_2026_11_03 as r38
except ImportError as e:
    raise SystemExit("Run alongside the full R38 source file.") from e

N=r38.N
MASK=N-1
ACTIONS=r38.ACTIONS
SHORT=(ACTIONS[3],ACTIONS[-1])
LONG=ACTIONS

def partition(obs,acts,trans=lambda x:x):
    images=[trans(i) for i in range(N)]
    assert len(set(images))==N
    inv=[-1]*N
    for source,dest in enumerate(images):
        inv[dest]=source
    assert all(x>=0 for x in inv)
    initial=[obs(inv[t]) for t in range(N)]
    cls,n=r38.compress(initial)
    levels=[n]
    while True:
        outcomes=[]
        for name,f in acts:
            outcomes.append([cls[images[f(inv[t])]] for t in range(N)])
        next_cls,m=r38.compress([
            tuple([cls[t]]+[a[t] for a in outcomes]) for t in range(N)])
        if m==levels[-1]:break
        assert m>levels[-1] and m<=N
        cls=next_cls
        levels.append(m)
    # Re-run the closure criterion from scratch as a deterministic map:
    for name,f in acts:
        target={}
        for t in range(N):
            old=cls[t]
            new=cls[images[f(inv[t])]]
            if old in target:assert target[old]==new
            else:target[old]=new
    return {
        "levels":levels,
        "classes":cls,
        "permutation":images,
        "classes_final":levels[-1],
        "largest_cell":max(Counter(cls).values()),
        "initial_classes":levels[0]
    }

def isomorphic(a,b):
    # Compare actual equivalence relations via mapped states, not IDs.
    ab={};ba={}
    for s,t in enumerate(b["permutation"]):
        old=a["classes"][s]
        new=b["classes"][t]
        if old in ab:assert ab[old]==new
        else:ab[old]=new
        if new in ba:assert ba[new]==old
        else:ba[new]=old
    assert len(ab)==len(ba)==a["classes_final"]==b["classes_final"]
    assert a["levels"]==b["levels"]
    return True

def sensors():
    return {
       "parity":lambda s:r38.q(s,"parity"),
       "node_count":lambda s:r38.q(s,"node_count"),
       "node0":lambda s:(s>>0)&1,
       "node3":lambda s:(s>>3)&1,
       "node4":lambda s:(s>>4)&1,
       "edge03":lambda s:((s>>0)^(s>>3))&1,
       "topology":lambda s:r38.q(s,"topology"),
       "staggered":lambda s:r38.q(s,"staggered_count")
    }

def transforms():
    return {
       "identity":lambda s:s,
       "global_bit_complement":lambda s:s^MASK,
       "rotate_11_bit_world_code_by_3":
           lambda s:((s<<3)|(s>>(11-3)))&MASK,
       "xor_gray_encoding":lambda s:s^(s>>1)
    }

def main():
    results={}
    comparisons=0
    for name,actions in (("single_local_connection_plus_rewire",SHORT),
                         ("all_five_live_contacts_plus_rewire",LONG)):
        report={}
        for obsname,obs in sensors().items():
            reference=partition(obs,actions)
            cases={}
            for transformname,change in transforms().items():
                candidate=partition(obs,actions,change)
                assert isomorphic(reference,candidate)
                comparisons+=1
                cases[transformname]={"classes":candidate["classes_final"],
                                      "rounds":len(candidate["levels"])-1}
            report[obsname]={
               "initial_classes":reference["initial_classes"],
               "closed_classes":reference["classes_final"],
               "levels":reference["levels"],
               "all_pure_coordinate_transforms_isomorphic":True,
               "transformations":cases
            }
        results[name]=report
    short=results["single_local_connection_plus_rewire"]
    full=results["all_five_live_contacts_plus_rewire"]
    assert short["node0"]["closed_classes"]==6
    assert short["node3"]["closed_classes"]==6
    assert short["node4"]["closed_classes"]==2
    assert short["edge03"]["closed_classes"]==2
    assert full["node0"]["closed_classes"]==N
    assert full["node4"]["closed_classes"]==N
    assert full["parity"]["closed_classes"]==2
    assert short["parity"]["closed_classes"]==2
    assert comparisons==len(sensors())*len(transforms())*2
    result={
       "status":"REP/DER/DEM/NEG; known automaton conjugacy theorem, GTRCM physical-interface audit",
       "whole_world_states":N,
       "isomorphism_checks":comparisons,
       "checked_permutations":list(transforms()),
       "repertoires":results,
       "critical_contrast":{
          "same_binary_sensor_bandwidth":True,
          "one_live_edge_and_rewire":True,
          "node_0_sensor_future_response_classes":6,
          "node_4_sensor_future_response_classes":2,
          "no_physical_difference_under_true_conjugate_relabeling":True,
          "change_of_actual_probe_location_is_not_just_relabeling":True
       },
       "algebraic_proof":"By induction: q'(T x)=q(x); F'_a(T x)=T F_a(x), hence equality of all finite observable response traces is preserved for every finite action word. Partition refinements correspond bijectively.",
       "limitations":[
          "Finite classical chosen full world, not a universal physical ontology",
          "The observer is assumed able to perform each named action in its repertoire",
          "A biological humanity and a galaxy do not automatically possess these test operators",
          "Changing what can be physically sensed is NOT a mere coordinate change",
          "Absolute micro/macro hierarchy is neither derived nor required"
       ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R41 PURE-GAUGE VS ACTUAL-PROBE-CHANGE EXACT PASS")

if __name__=="__main__":main()
