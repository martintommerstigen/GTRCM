#!/usr/bin/env python3
"""Eik R105 — operational individuation as a dynamic Chu response space.

External mathematical REP
-------------------------
A Chu space over an alphabet K can be written (X,r,A):
- X: points / candidate states
- A: states, tests, or dual points
- r: X x A -> K response matrix.

Duality transposes the matrix and swaps X/A.
Biextensional reduction removes duplicate rows and duplicate columns.

GTRCM adaptation
----------------
Do NOT use arbitrary static attributes.

Rows:
    represented world preparations x.

Columns:
    physically available intervention WORDS w over an operation repertoire.

Entry:
    r(x,w) = observation after applying w to x.

Then:
- duplicate rows = preparations no available experiment can distinguish;
- row collapse = operational individuation quotient at that experiment depth;
- duplicate columns = experiments with identical response on all preparations;
- adding a real operation expands the experiment side and can refine the row
  individuation.

Exact model
-----------
Use the earlier 3-bit R5 world:
    F(a,b,c)=(b,c,a)
    T(a,b,c)=(a XOR (b AND c),b,c)
    P2(a,b,c)=(a XOR b,b XOR c).

For repertoire {F}:
    row classes remain 4 at all tested depths.

For repertoire {F,T}:
    depth 0: 4
    depth 1: 6
    depth 2: 7
    depth 3: 8
matching the stable operational refinement from earlier GTRCM work.

This shows an established two-sided relational formalism can encode the E1
individuation quotient once physical interventions, not human attributes, form
the dual side.

Status: standard Chu/automata response-matrix mathematics + exact DEM / REP.
"""

from __future__ import annotations

from itertools import product
import json

STATES=tuple(product((0,1),repeat=3))


def F(x):
    a,b,c=x
    return (b,c,a)


def T(x):
    a,b,c=x
    return (a^(b&c),b,c)


def obs(x):
    a,b,c=x
    return (a^b,b^c)


def words(alphabet,depth):
    out=[()]
    for n in range(1,depth+1):
        out.extend(product(alphabet,repeat=n))
    return tuple(out)


def apply_word(x,w,ops):
    y=x
    for symbol in w:
        y=ops[symbol](y)
    return y


def response_matrix(ops,depth):
    W=words(tuple(ops.keys()),depth)
    matrix=tuple(
        tuple(obs(apply_word(x,w,ops)) for w in W)
        for x in STATES
    )
    return W,matrix


def row_classes(matrix):
    unique={}
    labels=[]
    for row in matrix:
        if row not in unique:
            unique[row]=len(unique)
        labels.append(unique[row])
    return tuple(labels),len(unique)


def column_vectors(matrix):
    if not matrix:
        return ()
    return tuple(
        tuple(matrix[i][j] for i in range(len(matrix)))
        for j in range(len(matrix[0]))
    )


def column_classes(matrix):
    cols=column_vectors(matrix)
    unique={}
    labels=[]
    for col in cols:
        if col not in unique:
            unique[col]=len(unique)
        labels.append(unique[col])
    return tuple(labels),len(unique)


def transpose_matrix(matrix):
    return column_vectors(matrix)


def canonical_biextensional(matrix):
    # Repeated duplicate row/column deletion reaches a fixed point.
    M=[list(row) for row in matrix]
    history=[]
    while True:
        before=(len(M),len(M[0]) if M else 0)

        # unique rows, preserving first occurrence
        seen=[]
        new=[]
        for row in M:
            t=tuple(row)
            if t not in seen:
                seen.append(t)
                new.append(list(row))
        M=new

        # unique columns
        if M and M[0]:
            cols=[tuple(M[i][j] for i in range(len(M)))
                  for j in range(len(M[0]))]
            keep=[]
            seen_cols=[]
            for j,col in enumerate(cols):
                if col not in seen_cols:
                    seen_cols.append(col)
                    keep.append(j)
            M=[[row[j] for j in keep] for row in M]

        after=(len(M),len(M[0]) if M else 0)
        history.append(after)
        if after==before:
            break

    return tuple(tuple(row) for row in M),history


def audit(name,ops,max_depth=4):
    levels=[]
    expected_rows={
        "F_only":[4,4,4,4,4],
        "F_T":[4,6,7,8,8],
    }[name]

    for depth in range(max_depth+1):
        W,M=response_matrix(ops,depth)
        rlabels,rcount=row_classes(M)
        clabels,ccount=column_classes(M)
        reduced,hist=canonical_biextensional(M)

        assert rcount==expected_rows[depth]

        # Dual transpose swaps raw row/column response vectors.
        MT=transpose_matrix(M)
        dual_row_count=len(set(MT))
        dual_col_count=len(set(transpose_matrix(MT)))
        assert dual_row_count==ccount
        assert dual_col_count==rcount

        levels.append({
            "depth":depth,
            "physical_experiment_words":len(W),
            "distinct_operational_state_rows":rcount,
            "distinct_experiment_response_columns":ccount,
            "biextensional_reduced_shape":[
                len(reduced),
                len(reduced[0]) if reduced else 0,
            ],
            "biextensional_history":[list(x) for x in hist],
            "dual_row_count":dual_row_count,
            "dual_column_count":dual_col_count,
        })

    return levels


def verify():
    F_only=audit("F_only",{"F":F})
    F_T=audit("F_T",{"F":F,"T":T})

    assert [x["distinct_operational_state_rows"] for x in F_only]==[4,4,4,4,4]
    assert [x["distinct_operational_state_rows"] for x in F_T]==[4,6,7,8,8]

    # At depth 3, all eight preparations are individuated by the intervention
    # response family, although there are no primitive participant names in the
    # quotient definition.
    assert F_T[3]["distinct_operational_state_rows"]==8

    result={
        "status":"PASS",
        "world_preparations":len(STATES),
        "observation":"P2=(a XOR b,b XOR c)",
        "F_only":F_only,
        "F_plus_T":F_T,
        "key_refinement":"4 -> 6 -> 7 -> 8 with physical operation T available",
        "claim":(
            "A Chu-style two-sided response relation whose dual side consists of "
            "physically realizable intervention sequences reproduces the GTRCM "
            "operational individuation quotient. Relata are the surviving "
            "response-distinction classes, not objects that must be supplied "
            "before the relation."
        ),
        "duality_claim":(
            "Matrix transposition exactly swaps preparation-response and "
            "experiment-response viewpoints. This supplies a neutral REP for "
            "event/relata duality without requiring the physical structure to be "
            "self-isomorphic under the swap."
        ),
        "gtrcm_consequence":(
            "R90's strong self-duality condition is not required merely to avoid "
            "ontological privilege. Chu duality can represent both sides "
            "symmetrically while allowing different cardinalities/structures. "
            "Physical self-duality, when present, becomes an additional regime "
            "property rather than an ontology axiom."
        ),
        "critical_limits":[
            "the represented preparation set and operation alphabet are still supplied",
            "finite response equality is access-relative, not absolute identity",
            "static Chu duality alone does not generate dynamics",
            "biextensional collapse does not by itself encode intervention cost/backreaction",
        ],
        "not_claimed":[
            "Chu spaces are GTRCM ontology",
            "Chu duality derives quantum mechanics",
            "all physical individuation is finite",
            "the human labels a,b,c are physically real",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
