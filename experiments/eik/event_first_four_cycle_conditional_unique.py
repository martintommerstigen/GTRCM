#!/usr/bin/env python3
"""Eik R99 — conditional uniqueness of the event-first four-cycle.

State grammar
-------------
No primitive participants are stored.

The minimal relational state used in R88 has only:
    c : whether three anonymous pairwise-overlapping events share one common locus
    o : present provenance/orientation class

Four represented states:
    (c,o) in {0,1}^2.

We exhaust ALL 4! reversible update laws.

Constraints
-----------
C1 Reversible:
   F is a permutation of the four states.

C2 Internal time reversal:
   R(c,o)=(c,1-o)
   and
       R F R = F^{-1}.
   R preserves current common-locus structure and reverses provenance orientation.

C3 Genuine individuation change:
   c changes on at least one state.

C4 Minimal irreducibility:
   F is one 4-cycle, so the minimal grammar is not split into dynamically
   disconnected superselection components.

C5 One-distinction locality:
   each microevent changes exactly ONE of the two currently represented
   relational distinctions:
       Hamming(s,F(s)) = 1
   for every state.

Exact result
------------
24 reversible laws
 -> 10 satisfy C2
 -> 6 also satisfy C3
 -> 4 also satisfy C4
 -> 2 also satisfy C5.

The final two are mutual inverses.  Up to orientation/time reversal there is
ONE law, the Gray-cycle square:

    00 -> 10 -> 11 -> 01 -> 00

or its reverse.

This is exactly the law used in R88, now conditionally selected rather than
arbitrarily chosen.

Critical status
---------------
The result does NOT derive nature's microevent law.
C4 and especially C5 are physical assumptions.  C5 says one elementary event
changes one operative distinction at a time; it must itself be generated or
empirically justified in a full GTRCM.

Status: exhaustive finite DER / DEM / conditional law-selection result.
"""

from __future__ import annotations

from itertools import permutations, product
import json

STATES=tuple(product((0,1),repeat=2))
INDEX={s:i for i,s in enumerate(STATES)}


def apply(p,s):
    return STATES[p[INDEX[s]]]


def inverse_perm(p):
    q=[0]*len(p)
    for i,j in enumerate(p):
        q[j]=i
    return tuple(q)


def R(s):
    c,o=s
    return (c,1-o)


def conjugate_R(p):
    return tuple(
        INDEX[R(apply(p,R(s)))]
        for s in STATES
    )


def cycle_lengths(p):
    seen=set()
    out=[]
    for s in STATES:
        if s in seen:
            continue
        x=s
        n=0
        while x not in seen:
            seen.add(x)
            n+=1
            x=apply(p,x)
        out.append(n)
    return tuple(sorted(out))


def hamming(a,b):
    return sum(x!=y for x,y in zip(a,b))


def table(p):
    return {
        "".join(map(str,s)):"".join(map(str,apply(p,s)))
        for s in STATES
    }


def verify():
    counts={
        "C1_reversible_total":0,
        "C2_time_reversal":0,
        "C3_plus_common3_changes":0,
        "C4_plus_single_four_cycle":0,
        "C5_plus_one_distinction_per_event":0,
    }
    survivors=[]

    for p in permutations(range(4)):
        counts["C1_reversible_total"]+=1

        if conjugate_R(p)!=inverse_perm(p):
            continue
        counts["C2_time_reversal"]+=1

        if not any(apply(p,s)[0]!=s[0] for s in STATES):
            continue
        counts["C3_plus_common3_changes"]+=1

        if cycle_lengths(p)!=(4,):
            continue
        counts["C4_plus_single_four_cycle"]+=1

        if not all(hamming(s,apply(p,s))==1 for s in STATES):
            continue
        counts["C5_plus_one_distinction_per_event"]+=1
        survivors.append(tuple(p))

    assert counts=={
        "C1_reversible_total":24,
        "C2_time_reversal":10,
        "C3_plus_common3_changes":6,
        "C4_plus_single_four_cycle":4,
        "C5_plus_one_distinction_per_event":2,
    }

    assert len(survivors)==2
    assert inverse_perm(survivors[0])==survivors[1]

    expected_forward={
        "00":"10",
        "10":"11",
        "11":"01",
        "01":"00",
    }
    tables=[table(p) for p in survivors]
    assert expected_forward in tables

    # Both surviving laws change exactly one relational bit per event.
    for p in survivors:
        assert all(hamming(s,apply(p,s))==1 for s in STATES)

    # Remove irreducibility but retain C1,C2,C3,C5: one extra 2+2 law exists.
    weaker=[]
    for p in permutations(range(4)):
        if conjugate_R(p)!=inverse_perm(p):
            continue
        if not any(apply(p,s)[0]!=s[0] for s in STATES):
            continue
        if all(hamming(s,apply(p,s))==1 for s in STATES):
            weaker.append((tuple(p),cycle_lengths(p)))
    assert len(weaker)==3
    assert sum(1 for _,cyc in weaker if cyc==(2,2))==1

    result={
        "status":"PASS",
        "constraint_counts":counts,
        "surviving_oriented_laws":2,
        "surviving_unoriented_laws_mod_time_reversal":1,
        "survivor_truth_tables":tables,
        "weaker_C1_C2_C3_C5_laws":[
            {"truth_table":table(p),"cycle_lengths":list(cyc)}
            for p,cyc in weaker
        ],
        "selected_unoriented_cycle":"00-10-11-01-00",
        "claim":(
            "Within the minimal two-bit event-first grammar, reversibility, "
            "internal time-reversal conjugacy, actual common-locus change, one "
            "dynamically connected component, and one-distinction locality "
            "select exactly one law up to time orientation: the R88 four-cycle."
        ),
        "gtrcm_consequence":(
            "The reversible individuation-birth cycle need not remain an arbitrary "
            "truth table if elementary relational change is local in distinction "
            "space. But GTRCM must still derive or empirically justify why one "
            "elementary JA changes only one operative distinction and why the "
            "minimal sector is irreducible."
        ),
        "critical_assumptions":[
            "C4 minimal irreducibility / one dynamical component",
            "C5 exactly one represented relational distinction changes per event",
            "R(c,o)=(c,1-o) is the appropriate time-reversal action",
            "the two-bit grammar is sufficient for this sector",
        ],
        "not_claimed":[
            "nature is fundamentally two bits",
            "C5 follows from P0-P11",
            "this selects quantum probabilities",
            "this solves the general JA problem",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
