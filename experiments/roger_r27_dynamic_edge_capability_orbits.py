#!/usr/bin/env python3
"""Roger R27: physically represented edge-access bit can change orbit laws.

The 7-bit full world stores 3 node bits, 3 edge mediator bits, and a
reversible capability bit g controlling access to the triangle's chord.
The two tree edges are always usable; the chord's SAME H law is usable
only while g=1. Compare unconditional versus condition-triggered
reversible changes of g. All 128 full states checked exhaustively.
This is a deliberately chosen model of repertoire change, not GEN.
"""
from collections import Counter,defaultdict
import json

EDGE=((0,1),(1,2),(0,2))
N=3
def H(s,e):
    i,j=EDGE[e]
    a=(s>>i)&1;b=(s>>j)&1;m=(s>>(3+e))&1
    d=1^a^b
    if d:
        if m:s^=(1<<i)|(1<<j)
        s^=1<<(3+e)
    return s

def edge_bit(s):
    return (s>>6)&1

def allowed_change(s,policy):
    a0=(s>>0)&1
    a2=(s>>2)&1
    difference=a0^a2
    if policy=="frozen":return False
    if policy=="free":return True
    if policy=="equal":return difference==0
    if policy=="different":return difference==1
    if policy=="xor_clock":return (difference^((s>>5)&1))==1
    raise ValueError(policy)

def events(s,policy,allow_chord=True):
    moves=[H(s,0),H(s,1)]
    if allow_chord and edge_bit(s):moves.append(H(s,2))
    if allowed_change(s,policy):moves.append(s^(1<<6))
    return moves

def all_orbits(policy,allow_chord=True):
    total=1<<7
    seen=set();orbits=[]
    for root in range(total):
        if root in seen:continue
        todo=[root];new={root}
        for s in todo:
            for y in events(s,policy,allow_chord):
                if y not in new:new.add(y);todo.append(y)
                assert sum((s>>i)&1 for i in range(3))%2==sum((y>>i)&1 for i in range(3))%2
        assert not (new&seen)
        seen|=new
        par=next(iter(new))
        par=sum((par>>i)&1 for i in range(3))%2
        orbits.append({"size":len(new),"parity":par,"enabled":sorted({edge_bit(s) for s in new}),
                       "initial":root})
    assert len(seen)==total
    return orbits

def compact(policy,allow_chord=True):
    out=all_orbits(policy,allow_chord)
    sizes=sorted((x["size"] for x in out),reverse=True)
    return {"count":len(out),"sizes":sizes,"singleton_count":sizes.count(1),
            "parity_orbit_counts":{
                str(p):sum(x["parity"]==p for x in out) for p in (0,1)},
            "cross_enabled_orbits":sum(x["enabled"]==[0,1] for x in out)}

def main():
    checks={
      "edge_frozen":compact("frozen"),
      "free_access":compact("free"),
      "selective_equal_access":compact("equal"),
      "selective_different_access":compact("different"),
      "conditional_reference_xor_access":compact("xor_clock"),
      "free_but_chord_never_usable":compact("free",allow_chord=False)
    }
    assert checks["edge_frozen"]["count"]==22
    assert checks["free_access"]["count"]==2
    assert checks["free_access"]["sizes"]==[64,64]
    assert checks["free_but_chord_never_usable"]["count"]==20
    # Access expansion is not automatic: a response condition can
    # leave invariant closed regions even when an access bit exists.
    assert checks["selective_different_access"]["count"]>2
    assert checks["selective_equal_access"]["count"]>=2
    assert checks["conditional_reference_xor_access"]["count"]>=2

    # The exact physical transition changing g always preserves source
    # nodes and mediators; only later allowable H_e events are different.
    for s in range(128):
        if allowed_change(s,"free"):
            t=s^(1<<6)
            assert (s&63)==(t&63)
            assert allowed_change(t,"free")
        for policy in ("equal","different","xor_clock"):
            if allowed_change(s,policy):
                assert allowed_change(s^(1<<6),policy)
    print(json.dumps({
       "status":"REP/DER/DEM/NEG, not spontaneous capability GEN",
       "states":128,
       "capability_bit_held_inside_full_world":True,
       "reversible_capability_flip":True,
       "local_H_gate_unchanged_on_every_edge":True,
       "results":checks,
       "interpretation":"Same local physics with an internally stored, actually reachable access bit can transition between bipartite-only and odd-cycle parity-only orbit regimes, but conditional access triggers may leave frozen regions.",
       "not_generated":"why an event changes availability, trigger rates, actual initial state, or physical cost of constructing an edge"
    },indent=2,ensure_ascii=False))
    print("R27 ENDOGENOUS CAPABILITY ORBIT AUDIT PASS")
if __name__=="__main__":main()
