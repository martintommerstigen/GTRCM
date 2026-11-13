#!/usr/bin/env python3
"""Eik R33 — reversible orientation does not generate a thermodynamic arrow.

Use R31/R32 contact-token dynamics U, which is bijective and has exact
time-reversal conjugacy.

Initial ensemble:
- one fixed fine world: participant bits 1000, mediator bits 000
- uniform over all six token states (p,d)

Because U is bijective, the six fine ensemble members remain six distinct
fine states forever. Fine ensemble Shannon entropy is constant log2(6).

Project away token/mediator details and look only at participant nodes.
The coarse distribution changes, but its entropy/support is non-monotone.
The complete labelled ensemble returns exactly after 24 microsteps.

Therefore neither reversibility nor a physical orientation variable alone
produces a monotonic thermodynamic arrow.

Status: REP / exact finite DER / DEM / NEG.
"""

from __future__ import annotations
from collections import Counter
from math import log2
import json

World=tuple[int,int,int,int,int,int,int]
Ext=tuple[World,int,int]
TOKENS=tuple((p,d) for p in range(3) for d in (-1,1))

def local_f(a:int,b:int,m:int):
    if a==b: return a,b,m
    if m==0: return a,b,1
    return b,a,0

def edge(w:World,e:int)->World:
    nodes=list(w[:4]); meds=list(w[4:])
    a,b,m=local_f(nodes[e],nodes[e+1],meds[e])
    nodes[e],nodes[e+1],meds[e]=a,b,m
    return tuple(nodes+meds)

def U(x:Ext)->Ext:
    w,p,d=x
    return edge(w,p),(p+d)%3,d

def shannon(values)->float:
    c=Counter(values); n=sum(c.values())
    return -sum((v/n)*log2(v/n) for v in c.values())

def histogram(values):
    c=Counter(values)
    return {"".join(map(str,k)):v for k,v in sorted(c.items())}

def verify():
    initial_world:World=(1,0,0,0,0,0,0)
    ensemble=tuple((initial_world,p,d) for p,d in TOKENS)
    fine_entropy=log2(6)
    trace=[]; current=ensemble; period=None

    for t in range(25):
        assert len(set(current))==6
        nodes=[x[0][:4] for x in current]
        trace.append({
            "step":t,
            "fine_distinct_states":6,
            "fine_entropy_bits":fine_entropy,
            "coarse_node_support":len(set(nodes)),
            "coarse_node_entropy_bits":shannon(nodes),
            "coarse_node_histogram":histogram(nodes),
        })
        if t>0 and current==ensemble:
            period=t
            break
        current=tuple(U(x) for x in current)

    assert period==24
    supports=[x["coarse_node_support"] for x in trace]
    entropies=[x["coarse_node_entropy_bits"] for x in trace]
    assert supports[:7]==[1,1,1,1,2,2,1]
    assert entropies[0]==0.0 and entropies[4]>0.0 and entropies[6]==0.0

    result={
        "status":"PASS",
        "ensemble_size":6,
        "exact_recurrence_period_microsteps":period,
        "fine_entropy_bits":fine_entropy,
        "coarse_support_first_seven":supports[:7],
        "coarse_entropy_first_seven_bits":entropies[:7],
        "trace":trace,
        "claim":"Reversible oriented dynamics can raise and later lower coarse entropy while fine entropy stays constant.",
        "consequence":"Ordered/provenance time does not by itself derive a thermodynamic arrow.",
        "not_claimed":[
            "real thermodynamic entropy is this projection",
            "the second law is false",
            "a unique low-entropy boundary condition is derived",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result

if __name__=="__main__":
    verify()
