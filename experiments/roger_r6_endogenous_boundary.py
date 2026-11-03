#!/usr/bin/env python3
"""Roger R6: endogenous reversible sensor that changes an operational boundary.

A mathematical model (REP), not a physical law or proof of experience.
All 16 world states, both forward and inverse maps, checked exhaustively.
"""
from itertools import product
from collections import defaultdict
import json

WORLD = tuple(product((0,1), repeat=4))

def source_F(s):
    a,b,c=s
    return (b,c,a)

def local_T(s):
    a,b,c=s
    return (a^(b&c),b,c)

def passive(w):
    a,b,c,k=w
    return (*source_F((a,b,c)),k)

def endogenous(w):
    a,b,c,k=w
    new_k=k^a                 # source changes sensor (measurement record)
    s=(a,b,c)
    if new_k: s=local_T(s)    # sensor changes source response
    return (*source_F(s),new_k)

def inverse_endogenous(w):
    ap,bp,cp,k1=w
    s=(cp,ap,bp)              # inverse cyclic permutation
    if k1: s=local_T(s)      # inverse involution
    a,b,c=s
    return (a,b,c,k1^a)

def P(w):
    a,b,c,k=w
    return (a^b,b^c,k)

def stable(P,ops):
    states=WORLD
    keys=sorted(set(P(w) for w in states))
    q={w:keys.index(P(w)) for w in states}
    counts=[len(keys)]
    while True:
        signatures={w:(q[w],)+tuple(q[f(w)] for f in ops) for w in states}
        labels=sorted(set(signatures.values()))
        nxt={w:labels.index(signatures[w]) for w in states}
        if len(labels)==len(set(q.values())):
            assert all((q[x]==q[y])==(nxt[x]==nxt[y]) for x in states for y in states)
            return counts,len(labels)
        q=nxt
        counts.append(len(labels))

def main():
    assert len({passive(w) for w in WORLD})==16
    assert len({endogenous(w) for w in WORLD})==16
    assert all(inverse_endogenous(endogenous(w))==w for w in WORLD)
    assert all(endogenous(inverse_endogenous(w))==w for w in WORLD)
    pass_hist,pass_n=stable(P,[passive])
    end_hist,end_n=stable(P,[endogenous])
    assert pass_n==8 and end_n==16
    candidate1=(0,0,0,0)
    candidate2=(1,1,1,0)
    assert P(candidate1)==P(candidate2)
    assert P(endogenous(candidate1))!=P(endogenous(candidate2))
    result={
        "microstates":16, "passive_relational_classes":pass_n,
        "endogenous_active_relational_classes":end_n,
        "passive_refinement":pass_hist,"endogenous_refinement":end_hist,
        "endogenous_update_bijective":True,"source_changes_sensor":True,
        "sensor_changes_source":True,
        "pair_same_initial_projection":[candidate1,candidate2],
        "pair_different_after_endogenous":[P(endogenous(candidate1)),P(endogenous(candidate2))],
        "claim":"The operationally closed self-boundary depends on available internally embodied interactions",
        "status":"REP/DER/DEM; not empirical Gaia cognition"
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    print("R6 ALL 16 STATES PASS")
if __name__=="__main__":
    main()
