#!/usr/bin/env python3
"""Eik R95 — self-duality does NOT select cycles beyond dyadic incidence.

R90 used simple graphs:
- participant-loci = graph vertices
- dyadic contact events = graph edges
- event-as-relatum transform = line graph

Within that dyadic regime, self-duality G ~= L(G) selects cycles.

But event/participant duality is broader than simple graphs.

Counterexample: the Fano plane
------------------------------
Use the seven nonzero vectors of GF(2)^3 as both:
- point/participant labels v
- line/event labels w.

Incidence:
    v I w  iff  v dot w = 0 mod 2.

Because the dot product is symmetric, the 7x7 incidence matrix is symmetric:
    A = A^T.

Each event is incident with 3 participants.
Each participant belongs to 3 events.
Any two distinct participants share exactly one event.
Any two distinct events share exactly one participant.

Thus the incidence structure is self-dual under point <-> event exchange, but
it is 3-uniform/3-regular, not a cycle or dyadic simple graph.

Known geometry: this is PG(2,2), the Fano plane, a self-dual 7_3 configuration.

GTRCM consequence:
"No ontological privilege between relata and relations/events" alone does NOT
derive cycles. R90's cycle selection requires a genuine dyadic/simple-incidence
regime (or another condition strong enough to exclude higher-arity self-dual
configurations).

Status: standard finite projective geometry / exact DEM / NEG correction.
"""

from __future__ import annotations
from itertools import combinations
import json

# Nonzero vectors of GF(2)^3 as integers 1..7.
V = tuple(range(1,8))


def bits(x):
    return ((x>>0)&1, (x>>1)&1, (x>>2)&1)


def dot2(a,b):
    aa=bits(a); bb=bits(b)
    return sum(x*y for x,y in zip(aa,bb)) % 2


def incidence(v,w):
    return int(dot2(v,w)==0)


def verify():
    A=[[incidence(v,w) for w in V] for v in V]

    # Exact self-duality in this labeling.
    assert all(A[i][j]==A[j][i] for i in range(7) for j in range(7))

    row_sums=[sum(row) for row in A]
    col_sums=[sum(A[i][j] for i in range(7)) for j in range(7)]
    assert row_sums==[3]*7
    assert col_sums==[3]*7

    # Every pair of points lies on exactly one line.
    point_pair_counts=[]
    for i,j in combinations(range(7),2):
        common=sum(A[i][k] and A[j][k] for k in range(7))
        point_pair_counts.append(common)
        assert common==1

    # Every pair of lines intersects in exactly one point.
    line_pair_counts=[]
    for i,j in combinations(range(7),2):
        common=sum(A[k][i] and A[k][j] for k in range(7))
        line_pair_counts.append(common)
        assert common==1

    # Not dyadic: every event has arity 3.
    assert set(row_sums)=={3}
    assert set(col_sums)=={3}

    result={
        "status":"PASS",
        "points":7,
        "events_lines":7,
        "incidence_matrix_symmetric":True,
        "event_arity":3,
        "participant_event_degree":3,
        "point_pairs_checked":len(point_pair_counts),
        "line_pairs_checked":len(line_pair_counts),
        "every_point_pair_unique_event":True,
        "every_event_pair_unique_participant":True,
        "self_duality":"point/event exchange preserves incidence",
        "claim":(
            "A non-dyadic relational structure can be exactly self-dual under "
            "participant/event exchange without being a cycle. The Fano plane "
            "is an explicit 7_3 counterexample to any unrestricted claim that "
            "event-relata self-duality alone selects cyclic form."
        ),
        "gtrcm_consequence":(
            "R90 must remain explicitly conditional on dyadic/simple incidence "
            "or acquire an independent physical derivation of dyadicity. "
            "Antibuilding symmetry by itself admits richer higher-arity fixed "
            "points."
        ),
        "not_claimed":[
            "nature is the Fano plane",
            "physical events are ternary",
            "projective geometry is fundamental GTRCM ontology",
            "cycles are physically ruled out",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
