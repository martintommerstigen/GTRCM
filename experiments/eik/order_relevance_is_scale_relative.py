#!/usr/bin/env python3
"""Eik R26 — event-order relevance is scale-relative.

Use the same three-node / two-mediator half-exchange representation as R25.

For each full state x compare:
    E12(E01(x))
    E01(E12(x))

Then project the two outcomes through several physically interpretable
coarse observables q.

An order difference is relevant for q at x iff:
    q(E12(E01(x))) != q(E01(E12(x))).

Exact result over all 32 full states:
    full state              : 14 sensitive
    participant tuple       :  6 sensitive
    right sensor bit        :  4 sensitive
    participant Hamming wt  :  0 sensitive
    mediator tuple          : 14 sensitive
    mediator count          : 12 sensitive

Thus the statement "order matters" is not absolute with respect to an
operational individuation. Fine event order can be selectively indifferent
to a coarser observable while remaining physically different elsewhere.

Status: REP / exact DER / exhaustive DEM / NEG.
Not a derivation of fundamental time or relativity.
"""

from __future__ import annotations

from itertools import product
import json

State = tuple[int,int,int,int,int]  # a,b,c,m01,m12
STATES = tuple(product((0,1), repeat=5))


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


def AB(s:State)->State:
    return edge(edge(s,0),1)


def BA(s:State)->State:
    return edge(edge(s,1),0)


PROJECTIONS = {
    "full_state": lambda s:s,
    "participant_tuple": lambda s:s[:3],
    "right_sensor_bit": lambda s:(s[2],),
    "participant_hamming_weight": lambda s:(sum(s[:3]),),
    "mediator_tuple": lambda s:s[3:],
    "mediator_count": lambda s:(sum(s[3:]),),
}


def verify():
    counts={}
    witnesses={}

    for name,q in PROJECTIONS.items():
        sens=[]
        for s in STATES:
            x=AB(s)
            y=BA(s)
            if q(x)!=q(y):
                sens.append({
                    "initial":"".join(map(str,s)),
                    "AB":"".join(map(str,x)),
                    "BA":"".join(map(str,y)),
                    "qAB":q(x),
                    "qBA":q(y),
                })
        counts[name]=len(sens)
        witnesses[name]=sens[:4]

    assert counts == {
        "full_state":14,
        "participant_tuple":6,
        "right_sensor_bit":4,
        "participant_hamming_weight":0,
        "mediator_tuple":14,
        "mediator_count":12,
    }

    # Global fine dynamics differs somewhere, yet total participant count
    # is invariant to the event ordering for every admissible full state.
    assert any(AB(s)!=BA(s) for s in STATES)
    assert all(
        sum(AB(s)[:3]) == sum(BA(s)[:3])
        for s in STATES
    )

    result={
        "status":"PASS",
        "states_checked":len(STATES),
        "order_sensitive_state_count_by_projection":counts,
        "sample_witnesses":witnesses,
        "claim":(
            "Whether the order of two physically admissible local events is "
            "an operative distinction depends on the chosen physical "
            "projection/individuation. The same fine order difference can be "
            "visible to one boundary and selectively indifferent to another."
        ),
        "conditional_definition":(
            "For individuation S with physical projection q_S, event-order "
            "relevance at x may be represented by "
            "q_S(B(A(x))) != q_S(A(B(x)))."
        ),
        "not_claimed":[
            "order-insensitivity of one projection makes order globally gauge",
            "participant Hamming weight is a fundamental observable",
            "this defines a relativistic causal order",
            "noncommutation alone selects a time arrow",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
