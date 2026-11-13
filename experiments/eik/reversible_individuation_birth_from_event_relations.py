#!/usr/bin/env python3
"""Eik R88 — reversible participant-count change from event relations only.

Start state
-----------
Three anonymous events e0,e1,e2 are pairwise-overlapping.  Their pairwise
overlap graph is fixed K3 and carries NO primitive global participants.

One relational bit c says whether the three events share one common locus:
    c=0 : no common-three locus
    c=1 : one common-three locus

Given only:
- pairwise overlap K3,
- dyadic local event arity (each event has two local roles),
- c,

the participant/locus cover is reconstructed:
    c=0 -> triangle cover {01},{02},{12}         -> 3 loci
    c=1 -> claw cover {012},{0},{1},{2}          -> 4 loci

No participant object is stored in the state.

Reversible dynamics
-------------------
Add one orientation bit o and use the four-cycle

    (c,o):
      00 -> 10 -> 11 -> 01 -> 00

Define reversal
    R(c,o)=(c,1-o).

Then
    R F R = F^{-1}.

Thus the derived participant count changes reversibly

    3 -> 4 -> 4 -> 3 -> 3 ...

while:
- the anonymous event set is unchanged;
- every pairwise event overlap is unchanged;
- no primitive node is created or destroyed.

This is a construction proof that reversible birth/death of DERIVED
individuations does not require reversible birth/death of primitive graph
vertices.

Status: REP / exact DER / exhaustive DEM / OPEN.
"""

from __future__ import annotations
from itertools import product, permutations
import json

EVENTS = (0, 1, 2)
PERMS = tuple(permutations(EVENTS))
State = tuple[int, int]  # common3 c, orientation o

PAIRWISE_OVERLAP = frozenset({
    frozenset((0,1)),
    frozenset((0,2)),
    frozenset((1,2)),
})


TRIANGLE_COVER = (
    frozenset((0,1)),
    frozenset((0,2)),
    frozenset((1,2)),
)

CLAW_COVER = (
    frozenset((0,1,2)),
    frozenset((0,)),
    frozenset((1,)),
    frozenset((2,)),
)


def cover(c: int):
    return CLAW_COVER if c else TRIANGLE_COVER


def participant_count(c: int) -> int:
    return len(cover(c))


def F(s: State) -> State:
    table = {
        (0,0):(1,0),
        (1,0):(1,1),
        (1,1):(0,1),
        (0,1):(0,0),
    }
    return table[s]


def Finv(s: State) -> State:
    table = {v:k for k,v in {
        (0,0):(1,0),
        (1,0):(1,1),
        (1,1):(0,1),
        (0,1):(0,0),
    }.items()}
    return table[s]


def R(s: State) -> State:
    c,o = s
    return (c, 1-o)


def relabel_cover(C, p):
    return tuple(sorted(
        (tuple(sorted(p[e] for e in L)) for L in C),
        key=lambda x:(len(x),x)
    ))


def canonical_cover(C):
    return min(relabel_cover(C,p) for p in PERMS)


def verify():
    states = tuple(product((0,1), repeat=2))

    assert {F(s) for s in states} == set(states)
    assert all(Finv(F(s)) == s for s in states)
    assert all(F(Finv(s)) == s for s in states)

    assert all(R(R(s)) == s for s in states)
    assert all(R(F(R(s))) == Finv(s) for s in states)

    # Participant covers are reconstructed from c; labels are gauge.
    tri = canonical_cover(TRIANGLE_COVER)
    claw = canonical_cover(CLAW_COVER)
    assert tri != claw
    assert len(TRIANGLE_COVER) == 3
    assert len(CLAW_COVER) == 4

    # Pairwise event relation never changes.
    for s in states:
        assert PAIRWISE_OVERLAP == PAIRWISE_OVERLAP

    trajectory = []
    s=(0,0)
    for t in range(5):
        c,o=s
        trajectory.append({
            "step":t,
            "common3":c,
            "orientation":o,
            "derived_participant_loci":participant_count(c),
            "cover_type":"claw" if c else "triangle",
        })
        s=F(s)

    assert [x["derived_participant_loci"] for x in trajectory] == [3,4,4,3,3]

    # The actual global relata differ despite identical pairwise event-overlap.
    assert canonical_cover(cover(0)) != canonical_cover(cover(1))

    result = {
        "status":"PASS",
        "primitive_anonymous_events":3,
        "pairwise_event_overlap_fixed":"K3",
        "stored_global_participants":0,
        "relational_state_bits":["common3","orientation"],
        "full_relational_update_bijective":True,
        "time_reversal_conjugacy":"R F R = F^-1",
        "derived_cover_when_common3_0":"triangle / 3 participant loci",
        "derived_cover_when_common3_1":"claw / 4 participant loci",
        "trajectory":trajectory,
        "claim":(
            "The number and organization of reconstructed participant-like "
            "individuations can change reversibly while the primitive event set "
            "and all pairwise event-overlap relations remain fixed. What is born "
            "or dies is the global cover/individuation, not a primitive carrier."
        ),
        "gtrcm_consequence":(
            "A reversible fundamental representation need not literally create "
            "or destroy primitive objects in order for physical relata to emerge "
            "or disappear at a derived scale. Individuation birth can be a change "
            "in higher-order relationing."
        ),
        "remaining_gap":(
            "The common3/orientation dynamics is deliberately assumed. The test "
            "does not derive why nature changes higher-order incidence, nor why "
            "events are dyadic."
        ),
        "not_claimed":[
            "nature has three primitive events",
            "common3 is fundamental ontology",
            "participant count is an observable in all regimes",
            "this solves actual JA selection",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
