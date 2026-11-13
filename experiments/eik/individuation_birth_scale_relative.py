#!/usr/bin/env python3
"""Eik R89 — individuation birth is scale-relative.

Use R88's event-first reversible relation dynamics:
    00 -> 10 -> 11 -> 01 -> 00
where state=(common3 c, orientation o).

Derived participant cover:
    c=0 -> triangle -> 3 loci
    c=1 -> claw     -> 4 loci.

Three physical descriptions / access scales:

Q0: pairwise event overlap only.
    It is always K3, so the entire four-state cycle is one macrostate.

Q1: higher-order participant cover / c is accessible, orientation hidden.
    States split into c=0 and c=1.

Q2: full relational state (c,o).

Exact result:
    Q0 CLOSED
    Q1 OPEN
    Q2 CLOSED

Q0 literally sees no change while Q1 sees 3<->4 participant birth/death but
cannot predict its next participant count without the hidden orientation.
Q2 has exact reversible dynamics.

This is a finite demonstration that individuation change can be physically
constitutive at one scale while selectively indifferent at another.

Status: REP / exact DER / DEM / GTRCM scale interpretation.
"""

from itertools import product
import json

STATES=tuple(product((0,1),repeat=2))

def F(s):
    return {
        (0,0):(1,0),
        (1,0):(1,1),
        (1,1):(0,1),
        (0,1):(0,0),
    }[s]

def Q0(s):
    return ("K3_pairwise_overlap",)

def Q1(s):
    c,o=s
    return (c,)

def Q2(s):
    return s

def closure(q):
    violations=[]
    for x in STATES:
        for y in STATES:
            if q(x)==q(y) and q(F(x))!=q(F(y)):
                violations.append((x,y,F(x),F(y)))
    return len(violations)==0,violations

def participant_count(s):
    return 4 if s[0] else 3

def verify():
    c0,v0=closure(Q0)
    c1,v1=closure(Q1)
    c2,v2=closure(Q2)

    assert [c0,c1,c2]==[True,False,True]
    assert len(v0)==0
    assert len(v1)==4
    assert len(v2)==0

    # Q0 has one exact constant macrostate.
    assert len({Q0(s) for s in STATES})==1

    # Q1 distinguishes participant counts but is non-Markovian/open.
    assert {participant_count(s) for s in STATES}=={3,4}
    assert all(participant_count(s)==(4 if Q1(s)==(1,) else 3)
               for s in STATES)

    # Same Q1 macro can have different next participant counts.
    witnesses=[]
    for x in STATES:
        for y in STATES:
            if Q1(x)==Q1(y) and Q1(F(x))!=Q1(F(y)):
                witnesses.append({
                    "same_current_cover":"claw" if x[0] else "triangle",
                    "x":x,
                    "y":y,
                    "next_x_count":participant_count(F(x)),
                    "next_y_count":participant_count(F(y)),
                })
    assert witnesses

    trajectory=[]
    s=(0,0)
    for t in range(5):
        trajectory.append({
            "t":t,
            "full_state":list(s),
            "Q0":Q0(s)[0],
            "Q1_cover":"claw" if s[0] else "triangle",
            "participant_loci":participant_count(s),
        })
        s=F(s)

    result={
        "status":"PASS",
        "closure_pattern":{
            "Q0_pairwise_only":c0,
            "Q1_participant_cover_orientation_hidden":c1,
            "Q2_full_relational_state":c2,
        },
        "Q1_closure_violations":len(v1),
        "trajectory":trajectory,
        "claim":(
            "One and the same reversible relation process can be exactly static "
            "at a coarse pairwise-overlap scale, exhibit participant birth/death "
            "at an intermediate individuation scale, and be fully closed only at "
            "a finer orientation-sensitive scale."
        ),
        "gtrcm_consequence":(
            "Whether a participant exists as a changing physical relatum is "
            "scale/access-relative. A larger organization may be causally built "
            "from finer individuation changes while remaining selectively "
            "indifferent to those participants as separate relata."
        ),
        "not_claimed":[
            "coarse selective indifference means fine events are unreal",
            "the larger scale is phenomenally conscious",
            "orientation bit is fundamental",
            "this four-state rule is nature's law",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result

if __name__=="__main__":
    verify()
