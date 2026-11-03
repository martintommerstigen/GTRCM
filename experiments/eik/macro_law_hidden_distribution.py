#!/usr/bin/env python3
"""Eik R19 — macro transition law depends on hidden micro-distribution.

Take the 3-edge configuration from R18 and a fixed Gray-cycle builder dynamics:

    000 -> 001 -> 011 -> 010 -> 110 -> 111 -> 101 -> 100 -> 000

Macro observable:
    A = e01 AND e12 AND e23

Seven microstates map to macro A=0; only 111 maps to A=1.

Because 010 and 110 have the same current macro A=0 but different next macro A,
there is no unique Markov transition law on A alone.

If the macro observer represents a probability distribution over hidden
microstates, it can assign a transition probability. But that probability
depends on the hidden/posterior distribution, not only on A.

Status: REP / exact DER / DEM. Standard hidden-state/non-lumpability result.
"""

from __future__ import annotations
from fractions import Fraction as F
import json

Config=tuple[int,int,int]

CYCLE:tuple[Config,...]=(
    (0,0,0),
    (0,0,1),
    (0,1,1),
    (0,1,0),
    (1,1,0),
    (1,1,1),
    (1,0,1),
    (1,0,0),
)

NEXT={CYCLE[i]:CYCLE[(i+1)%len(CYCLE)] for i in range(len(CYCLE))}

def macro(c:Config)->int:
    return c[0]&c[1]&c[2]

BLIND=tuple(c for c in CYCLE if macro(c)==0)
assert len(BLIND)==7

def p_birth(dist:dict[Config,F])->F:
    total=sum(dist.values(),F(0))
    assert total==1
    assert all(macro(c)==0 for c in dist)
    return sum((p for c,p in dist.items() if macro(NEXT[c])==1),F(0))

def verify():
    # Two pure hidden preparations, same macro A=0.
    px={c:(F(1) if c==(0,1,0) else F(0)) for c in BLIND}
    py={c:(F(1) if c==(1,1,0) else F(0)) for c in BLIND}
    assert p_birth(px)==0
    assert p_birth(py)==1

    uniform={c:F(1,len(BLIND)) for c in BLIND}
    assert p_birth(uniform)==F(1,7)

    # A different posterior over the same macro class changes the macro law.
    biased={c:F(0) for c in BLIND}
    biased[(1,1,0)]=F(1,2)
    others=[c for c in BLIND if c!=(1,1,0)]
    for c in others:
        biased[c]=F(1,12)
    assert sum(biased.values(),F(0))==1
    assert p_birth(biased)==F(1,2)

    # Exact transition signatures from every blind microstate.
    signatures={
        "".join(map(str,c)):macro(NEXT[c])
        for c in BLIND
    }
    assert set(signatures.values())=={0,1}

    result={
        "status":"PASS",
        "blind_microstates":["".join(map(str,c)) for c in BLIND],
        "same_current_macro_state":0,
        "next_macro_by_microstate":signatures,
        "birth_probability_given_macro0":{
            "hidden_micro_010":"0",
            "hidden_micro_110":"1",
            "uniform_over_blind":"1/7",
            "posterior_half_on_110":"1/2",
        },
        "claim":(
            "The macro observable alone does not determine its own next-state "
            "law. A stochastic macro law becomes well-defined only after an "
            "additional distribution/history state over hidden microstructure "
            "is supplied. Different histories compatible with the same current "
            "macro observation can therefore induce different future laws."
        ),
        "not_claimed":[
            "fundamental randomness",
            "Born rule",
            "Gaia has hidden human microstates of this form",
            "all coarse physics is non-Markovian",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result

if __name__=="__main__":
    verify()
