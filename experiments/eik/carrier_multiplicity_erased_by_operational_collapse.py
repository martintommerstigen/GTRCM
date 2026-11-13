#!/usr/bin/env python3
"""Eik R108 — carrier multiplicity disappears under operational collapse.

R107 used an n x n labelled binary response matrix as a computational carrier.
But if rows/columns are not physical identities, n itself may be unobservable.

For each n>=2 compare two relational configurations:

H_n:
    all-zero response matrix.

R_n:
    exactly one positive relation.

Perform iterative biextensional reduction:
- merge identical rows;
- merge identical columns;
- repeat to fixed point.

Exact result for all tested n=2..32:

    reduce(H_n) = [[0]]

and, up to row/column permutation,

    reduce(R_n) = [[0,0],
                   [0,1]]

for EVERY n.

Thus the operational transition type

    homogeneous <-> one_relation

does not contain the hidden coordinate carrier count n.

The n x n arrays are calculational embeddings of the same reduced relational
states, not automatically different physical worlds for this access regime.

Status: finite response-equivalence DER / exhaustive DEM / GTRCM REP.
"""

from __future__ import annotations
import json


def zero_matrix(n):
    return tuple(tuple(0 for _ in range(n)) for _ in range(n))


def one_relation(n):
    return tuple(
        tuple(1 if (r,c)==(0,0) else 0 for c in range(n))
        for r in range(n)
    )


def unique_rows(M):
    out=[]
    for row in M:
        t=tuple(row)
        if t not in out:
            out.append(t)
    return tuple(out)


def transpose(M):
    if not M:
        return ()
    return tuple(tuple(M[r][c] for r in range(len(M))) for c in range(len(M[0])))


def reduce_once(M):
    rows=unique_rows(M)
    cols=unique_rows(transpose(rows))
    return transpose(cols)


def reduce_fixed(M):
    M=tuple(tuple(row) for row in M)
    hist=[]
    while True:
        M2=reduce_once(M)
        hist.append((len(M2),len(M2[0]) if M2 else 0))
        if M2==M:
            return M,hist
        M=M2


def canonical_under_row_col_permutation(M):
    # For the reduced matrices here dimensions <=2; enumerate directly.
    from itertools import permutations
    nr=len(M)
    nc=len(M[0]) if M else 0
    reps=[]
    for pr in permutations(range(nr)):
        for pc in permutations(range(nc)):
            reps.append(tuple(
                tuple(M[pr[r]][pc[c]] for c in range(nc))
                for r in range(nr)
            ))
    return min(reps)


def verify():
    audits=[]
    Hcanon=None
    Rcanon=None

    for n in range(2,33):
        H,histH=reduce_fixed(zero_matrix(n))
        R,histR=reduce_fixed(one_relation(n))
        Hc=canonical_under_row_col_permutation(H)
        Rc=canonical_under_row_col_permutation(R)

        if Hcanon is None:
            Hcanon=Hc
            Rcanon=Rc
        assert Hc==Hcanon
        assert Rc==Rcanon

        assert Hc==((0,),)
        assert len(Rc)==2 and len(Rc[0])==2
        assert sum(sum(row) for row in Rc)==1

        audits.append({
            "hidden_carrier_n":n,
            "raw_homogeneous_shape":[n,n],
            "reduced_homogeneous_shape":[len(H),len(H[0])],
            "reduced_one_relation_shape":[len(R),len(R[0])],
            "homogeneous_reduction_steps":len(histH),
            "one_relation_reduction_steps":len(histR),
        })

    result={
        "status":"PASS",
        "carrier_sizes_checked":[2,32],
        "all_homogeneous_reduce_to":[list(row) for row in Hcanon],
        "all_one_relation_reduce_to":[list(row) for row in Rcanon],
        "audits":audits,
        "claim":(
            "For the homogeneous and first-relation states, hidden coordinate "
            "carrier multiplicity n is erased completely by operational "
            "biextensional reduction. All n>=2 tested realize the same two "
            "reduced relational state types."
        ),
        "gtrcm_consequence":(
            "The first mutual-individuation law can be written at the reduced "
            "response level without assigning a physical count to unindividuated "
            "pre-relational carriers. Different mathematical embeddings need not "
            "represent different physical multiplicities before an available "
            "relation can distinguish them."
        ),
        "important_limit":(
            "Later relational configurations may reveal distinctions correlated "
            "with embedding size. This result only says n is not physically "
            "licensed by the current response access in these states; it does "
            "not prove that no finer reality exists."
        ),
        "not_claimed":[
            "there are literally no finer carriers",
            "all matrix sizes are gauge-equivalent under every future probe",
            "the binary alphabet is derived",
            "homogeneous<->one_relation is nature's fundamental law",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
