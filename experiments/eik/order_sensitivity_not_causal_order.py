#!/usr/bin/env python3
"""Eik R27 — order sensitivity is not a causal partial order.

Use the conditional half-exchange event on an open 4-node chain with three
edge mediators E0=(0,1), E1=(1,2), E2=(2,3).

Define two event TYPES Ei,Ej as order-sensitive for a projection q iff there
exists at least one admissible full state x such that

    q(Ej(Ei(x))) != q(Ei(Ej(x))).

This relation cannot be a causal precedence relation:
1. It is symmetric by definition: sensitivity(Ei,Ej)=sensitivity(Ej,Ei).
2. On the chain, adjacent event types are order-sensitive while disjoint
   E0,E2 commute exactly. Thus sensitivity is non-transitive:
       E0 ~ E1
       E1 ~ E2
       not(E0 ~ E2).

Therefore noncommutation/order relevance says that order carries physical
information for the chosen projection. It does NOT select which order is
actual, does not orient time, and is not a partial causal order.

Status: exact DER / exhaustive DEM / NEG in chosen REP.
"""

from __future__ import annotations

from itertools import product
import json

# four participant bits + three edge mediators
State=tuple[int,int,int,int,int,int,int]
STATES=tuple(product((0,1), repeat=7))


def local_f(a:int,b:int,m:int):
    if a==b:
        return a,b,m
    if m==0:
        return a,b,1
    return b,a,0


def edge(s:State,e:int)->State:
    nodes=list(s[:4])
    meds=list(s[4:])
    a,b,m=local_f(nodes[e],nodes[e+1],meds[e])
    nodes[e],nodes[e+1],meds[e]=a,b,m
    return tuple(nodes+meds)  # type: ignore[return-value]


PROJECTIONS={
    "full":lambda s:s,
    "participants":lambda s:s[:4],
    "right_sensor":lambda s:(s[3],),
    "participant_count":lambda s:(sum(s[:4]),),
}


def pair_count(i:int,j:int,q)->tuple[int,list[dict]]:
    witnesses=[]
    for s in STATES:
        ij=edge(edge(s,i),j)
        ji=edge(edge(s,j),i)
        if q(ij)!=q(ji):
            witnesses.append({
                "initial":"".join(map(str,s)),
                f"E{j}_after_E{i}":"".join(map(str,ij)),
                f"E{i}_after_E{j}":"".join(map(str,ji)),
                "q_ij":q(ij),
                "q_ji":q(ji),
            })
    return len(witnesses),witnesses


def verify():
    result_counts={}
    examples={}

    for name,q in PROJECTIONS.items():
        matrix={}
        for i in range(3):
            for j in range(i+1,3):
                n,w=pair_count(i,j,q)
                matrix[f"{i}{j}"]=n
                examples[f"{name}_{i}{j}"]=w[:1]
        result_counts[name]=matrix

    # Fine-scale exact facts.
    full=result_counts["full"]
    assert full["01"]>0
    assert full["12"]>0
    assert full["02"]==0  # disjoint local maps commute

    # The sensitivity relation on event types is symmetric automatically;
    # pair_count only stores unordered pairs because swapping names changes
    # neither the inequality nor the count.
    symmetry=True

    # Non-transitive witness on event TYPES:
    # E0 sensitive E1, E1 sensitive E2, E0 not sensitive E2.
    nontransitive = (
        full["01"]>0 and full["12"]>0 and full["02"]==0
    )
    assert nontransitive

    # Coarse count projection erases all ordering distinctions.
    assert all(v==0 for v in result_counts["participant_count"].values())

    out={
        "status":"PASS",
        "full_states_checked":len(STATES),
        "order_sensitivity_counts_by_projection":result_counts,
        "relation_symmetric":symmetry,
        "fine_relation_nontransitive":nontransitive,
        "fine_nontransitive_pattern":{
            "E0_sensitive_E1":True,
            "E1_sensitive_E2":True,
            "E0_sensitive_E2":False,
        },
        "sample_witnesses":examples,
        "claim":(
            "Observable event-order sensitivity is neither an orientation nor "
            "a partial causal order. It is symmetric and can be non-transitive. "
            "It only establishes that swapping two admissible events can change "
            "a chosen individuation's accessible consequence."
        ),
        "three_distinctions":[
            "order relevance: swapping admissible events changes q-accessible consequence",
            "actual provenance order: which event sequence was physically realized",
            "directed influence: an intervention on one event/source can alter a later accessible response",
        ],
        "not_claimed":[
            "actual provenance is fundamentally linear",
            "directed causal influence is always transitive",
            "half-exchange is nature's event law",
            "this derives relativistic causality",
        ],
    }
    print(json.dumps(out,indent=2,sort_keys=True))
    return out


if __name__=="__main__":
    verify()
