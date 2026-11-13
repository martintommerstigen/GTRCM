#!/usr/bin/env python3
"""Eik R25 — noncommuting local events make contact order physical.

For a local event rule F acting on participant pair + edge mediator, consider
two overlapping edge maps on three nodes:

    E01 acts on nodes (0,1) and mediator m01
    E12 acts on nodes (1,2) and mediator m12

If
    E12(E01(x)) == E01(E12(x))
for every full state x, serial order can be removed from the physical
description for that pair of events.

If not, order is an operative difference: a full theory must generate or
represent which ordering/causal relation is actual.

Using the conditional half-exchange rule:
    equal -> fixed
    different,m=0 -> arm mediator
    different,m=1 -> swap participants, reset mediator

exact enumeration of all 2^5=32 states gives 14 order-sensitive states.

Disjoint edge events commute, as expected.

Status: exact DER / DEM / NEG inside the chosen REP.
"""

from __future__ import annotations
from itertools import product
import json

State=tuple[int,int,int,int,int]  # a,b,c,m01,m12


def local_f(a:int,b:int,m:int):
    if a==b:
        return a,b,m
    if m==0:
        return a,b,1
    return b,a,0


def edge(state:State,e:int)->State:
    nodes=list(state[:3])
    meds=list(state[3:])
    a,b,m=local_f(nodes[e],nodes[e+1],meds[e])
    nodes[e],nodes[e+1],meds[e]=a,b,m
    return tuple(nodes+meds)  # type: ignore[return-value]


def verify():
    states=list(product((0,1),repeat=5))
    sensitive=[]
    commuting=[]

    for s in states:
        left=edge(edge(s,0),1)
        right=edge(edge(s,1),0)
        if left!=right:
            sensitive.append({
                "initial":"".join(map(str,s)),
                "E12_after_E01":"".join(map(str,left)),
                "E01_after_E12":"".join(map(str,right)),
            })
        else:
            commuting.append(s)

    assert len(states)==32
    assert len(sensitive)==14
    assert len(commuting)==18

    # Exact witness.
    witness=(0,0,1,0,1)
    assert edge(edge(witness,0),1) != edge(edge(witness,1),0)

    result={
        "status":"PASS",
        "full_states_checked":len(states),
        "order_sensitive_states":len(sensitive),
        "order_insensitive_states":len(commuting),
        "fraction_order_sensitive":"14/32",
        "first_witness":sensitive[0],
        "claim":(
            "For this local half-exchange candidate, overlapping events do not "
            "generally commute. Their order is therefore an operative physical "
            "difference, not removable scheduler notation."
        ),
        "conditional_principle":(
            "A serial event scheduler can be physically irrelevant only on "
            "domains where the corresponding event maps commute or where a "
            "coarser operational quotient identifies their order-dependent "
            "outcomes."
        ),
        "not_claimed":[
            "noncommutation is quantum noncommutation",
            "this derives relativistic causal order",
            "half-exchange is nature's microevent law",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
