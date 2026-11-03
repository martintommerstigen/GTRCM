#!/usr/bin/env python3
"""Eik R18 — macro birth from microstructure the macro does not individuate.

Uses the same persistent 3-edge instrument configurations as R13–R15.

Macro observable:
    A(config) = e01 AND e12 AND e23

At ready-state pulse:
    sensor = A * source

Thus seven different micro-configurations are all the same "blind" macro state.
The macro level does not individuate which partial edge assembly exists.

Along the embedded builder's Gray path:
    000 -> 001 -> 011 -> 010 -> 110 -> 111
the macro trace is
    0 -> 0 -> 0 -> 0 -> 0 -> 1.

However the coarse macro bit A is NOT dynamically closed during construction:
two microstates with the same A=0 can have different next A under the builder
transition. A larger process that sees only A cannot deterministically predict
the birth event without additional history/micro-access.

Status: REP / exact DER / DEM. Not a claim about Gaia or fundamental emergence.
"""

from __future__ import annotations
import json

Config=tuple[int,int,int]

PATH:tuple[Config,...]=(
    (0,0,0),
    (0,0,1),
    (0,1,1),
    (0,1,0),
    (1,1,0),
    (1,1,1),
)

ALL:tuple[Config,...]=(
    (0,0,0),(0,0,1),(0,1,0),(0,1,1),
    (1,0,0),(1,0,1),(1,1,0),(1,1,1),
)


def macro_active(c:Config)->int:
    return c[0] & c[1] & c[2]


def sensor(c:Config, source:int)->int:
    return macro_active(c) & source


def next_on_builder_path(c:Config)->Config:
    # For this explicit construction trajectory. 111 remains built.
    if c==(1,1,1):
        return c
    i=PATH.index(c)
    return PATH[i+1]


def verify():
    classes={0:[],1:[]}
    for c in ALL:
        classes[macro_active(c)].append(c)

    assert len(classes[0])==7
    assert classes[1]==[(1,1,1)]

    # Macro response is identical across all seven partial configurations.
    for c in classes[0]:
        assert sensor(c,0)==sensor(c,1)==0

    assert sensor((1,1,1),0)==0
    assert sensor((1,1,1),1)==1

    macro_trace=[macro_active(c) for c in PATH]
    assert macro_trace==[0,0,0,0,0,1]

    # Closure failure: same current macro A=0, different next macro result.
    x=(0,1,0)   # next 110 -> A=0
    y=(1,1,0)   # next 111 -> A=1
    assert macro_active(x)==macro_active(y)==0
    assert macro_active(next_on_builder_path(x))==0
    assert macro_active(next_on_builder_path(y))==1

    result={
        "status":"PASS",
        "micro_configurations":8,
        "macro_blind_class_size":len(classes[0]),
        "macro_active_class_size":len(classes[1]),
        "builder_micro_path":["".join(map(str,c)) for c in PATH],
        "macro_trace":macro_trace,
        "closure_counterexample":{
            "micro_x":"010",
            "micro_y":"110",
            "same_macro_now":0,
            "macro_next_x":0,
            "macro_next_y":1,
        },
        "claim":(
            "A macro organization can remain unable to individuate multiple "
            "ongoing micro-configurations while those micro-differences still "
            "determine when a new macro-level access channel becomes operative. "
            "At that coarse boundary the construction phase is not Markov-closed."
        ),
        "not_claimed":[
            "Gaia fails to individuate humans",
            "macro randomness is fundamental",
            "quantum collapse",
            "universal emergence law",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
