#!/usr/bin/env python3
"""Eik R107 — mutual individuation from one relation in an anonymous response field.

Goal
----
Model the smallest possible "noe blir noe når det er noe for noe" event without
pre-individuating semantic objects and probes.

Representation
--------------
Use an n x n binary response/incidence matrix M only as coordinates.

Rows and columns are NOT physical identities.  The coordinate gauge is:
    S_n (row relabeling) x S_n (column relabeling)
plus optional transpose duality exchanging the two sides.

Operational individuation at one instant:
- two rows are same-for-the-relation iff their complete response rows are equal;
- two columns are same-for-the-relation iff their complete response columns are equal.

Start:
    Z = all-zero matrix.
Then every row is equivalent and every column is equivalent:
    1 row class, 1 column class.

One relation event:
    toggle one 0-cell to 1.

At the labelled level there are n^2 possible cell coordinates.
But under row/column relabeling ALL one-cell matrices lie in ONE orbit.
Therefore the unlabeled relational transition has one physical target class,
not n^2 distinct outcomes.

After the event:
- the incident row differs from all blank rows;
- the incident column differs from all blank columns:
    2 row classes, 2 column classes.

The SAME relation individuates both sides simultaneously.

Reverse:
From any one-cell matrix, the unique occupied relation can be toggled off,
returning to the homogeneous orbit.  Thus the two-state UNLABELLED dynamics
    homogeneous <-> one_relation
is reversible.

This does not derive why the toggle law exists.  It demonstrates that apparent
event-selection multiplicity can be pure coordinate gauge, and that relata on
both sides can be consequences of one relation rather than prerequisites.

Status: finite group-action / Chu-style response DER / exhaustive DEM / GTRCM REP.
"""

from __future__ import annotations

from itertools import permutations
import json


def zero_matrix(n):
    return tuple(tuple(0 for _ in range(n)) for _ in range(n))


def one_cell_matrix(n,i,j):
    return tuple(
        tuple(1 if (r,c)==(i,j) else 0 for c in range(n))
        for r in range(n)
    )


def transpose(M):
    return tuple(tuple(M[r][c] for r in range(len(M))) for c in range(len(M[0])))


def relabel(M,pr,pc):
    n=len(M)
    # active coordinate relabeling: old row r -> pr[r], old col c -> pc[c]
    out=[[0]*n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            out[pr[r]][pc[c]]=M[r][c]
    return tuple(tuple(row) for row in out)


def row_classes(M):
    return len(set(M))


def col_classes(M):
    return len(set(transpose(M)))


def unique_row_signatures(M):
    return tuple(sorted(set(M)))


def unique_col_signatures(M):
    return tuple(sorted(set(transpose(M))))


def reduced_biextensional(M):
    rows=list(unique_row_signatures(M))
    # Once duplicate rows are removed, recompute unique columns.
    if not rows:
        return ()
    cols=list(zip(*rows))
    keep=[]
    seen=[]
    for j,col in enumerate(cols):
        t=tuple(col)
        if t not in seen:
            seen.append(t)
            keep.append(j)
    return tuple(tuple(row[j] for j in keep) for row in rows)


def verify_n(n):
    Z=zero_matrix(n)
    perms=tuple(permutations(range(n)))

    assert row_classes(Z)==1
    assert col_classes(Z)==1

    one_cells=[one_cell_matrix(n,i,j) for i in range(n) for j in range(n)]
    assert len(set(one_cells))==n*n

    # Orbit from one representative under coordinate gauge.
    rep=one_cells[0]
    orbit=set()
    for pr in perms:
        for pc in perms:
            orbit.add(relabel(rep,pr,pc))
    assert orbit==set(one_cells)

    # Every one-cell representative gives simultaneous mutual individuation.
    for M in one_cells:
        assert row_classes(M)==2
        assert col_classes(M)==2

        # Transpose exchanges sides but stays in the same unlabeled orbit.
        assert transpose(M) in orbit

        # Reverse event is uniquely identified by the relation itself.
        occupied=[(r,c) for r in range(n) for c in range(n) if M[r][c]==1]
        assert len(occupied)==1
        r,c=occupied[0]
        R=[list(row) for row in M]
        R[r][c]=0
        assert tuple(tuple(row) for row in R)==Z

    red_Z=reduced_biextensional(Z)
    red_O=reduced_biextensional(rep)

    assert len(red_Z)==1 and len(red_Z[0])==1
    assert len(red_O)==2 and len(red_O[0])==2

    return {
        "n":n,
        "labelled_cell_choices":n*n,
        "distinct_labelled_one_relation_matrices":n*n,
        "unlabelled_one_relation_orbits":1,
        "homogeneous_row_classes":row_classes(Z),
        "homogeneous_column_classes":col_classes(Z),
        "after_event_row_classes":row_classes(rep),
        "after_event_column_classes":col_classes(rep),
        "homogeneous_biextensional_shape":[len(red_Z),len(red_Z[0])],
        "one_relation_biextensional_shape":[len(red_O),len(red_O[0])],
        "row_col_transpose_dual_same_orbit":True,
        "reverse_relation_unique":True,
    }


def verify():
    audits=[verify_n(n) for n in range(2,6)]

    result={
        "status":"PASS",
        "audits":audits,
        "unlabelled_dynamics":"homogeneous <-> one_relation",
        "claim":(
            "A single anonymous response relation can simultaneously individuate "
            "both sides of a two-sided physical response structure. The n^2 "
            "labelled locations of the first relation are one coordinate-gauge "
            "orbit, so the first unlabeled transition need not contain n^2 "
            "physically distinct JA alternatives."
        ),
        "gtrcm_consequence":(
            "Relata need not precede the relation that distinguishes them. In "
            "this finite REP the relation event itself creates one distinguished "
            "row-class and one distinguished column-class. Some apparent event "
            "selection problems disappear after quotienting representational "
            "labels before counting physical alternatives."
        ),
        "p1a_reading":(
            "The two sides become operationally more individuated in the same "
            "event: the row becomes something for the column-response structure "
            "and the column becomes something for the row-response structure."
        ),
        "remaining_gap":(
            "The binary response alphabet, two-sided carrier multiplicity n, and "
            "the homogeneous<->one-relation toggle are still represented inputs. "
            "A full GTRCM must generate the response field and continuation rule "
            "rather than assume them."
        ),
        "not_claimed":[
            "physical reality is a binary matrix",
            "rows and columns are fundamental substances",
            "symmetry breaking literally chooses no physical location in spacetime",
            "this solves later non-gauge JA alternatives",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
