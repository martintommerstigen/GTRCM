#!/usr/bin/env python3
"""Roger R5: exact finite witness for operationally changing self-boundaries.

No fundamental bit ontology is claimed: this is a deliberately chosen REP.
Standard library only. No randomness. All 8 microscopic configurations checked.
"""
from itertools import product
from collections import defaultdict
import json

STATES = tuple(product((0, 1), repeat=3))

def F(x):
    a, b, c = x
    return b, c, a

def T(x):
    a, b, c = x
    return a ^ (b & c), b, c

def P1(x):
    a, b, c = x
    return (a ^ b,)

def P2(x):
    a, b, c = x
    return a ^ b, b ^ c

def difference_witness(P, operation):
    for x in STATES:
        for y in STATES:
            if P(x) == P(y) and P(operation(x)) != P(operation(y)):
                return (x, y, P(x), P(operation(x)), P(operation(y)))
    return None

def partition_for(P):
    labels = sorted({P(x) for x in STATES})
    return {x: labels.index(P(x)) for x in STATES}

def closure_refinement(initial, operations):
    """Least deterministic congruence refining an initial partition."""
    current = dict(initial)
    history = [len(set(current.values()))]
    while True:
        signatures = {
            x: (current[x],) + tuple(current[op(x)] for op in operations)
            for x in STATES
        }
        distinct = sorted(set(signatures.values()))
        updated = {x: distinct.index(signatures[x]) for x in STATES}
        count = len(distinct)
        if count == len(set(current.values())):
            assert all((current[x] == current[y]) == (updated[x] == updated[y])
                       for x in STATES for y in STATES)
            return updated, history
        current = updated
        history.append(count)

def verify():
    assert len(STATES) == 8
    assert len({F(x) for x in STATES}) == 8
    assert len({T(x) for x in STATES}) == 8
    assert all(F(F(F(x))) == x and T(T(x)) == x for x in STATES)
    assert difference_witness(P1, F) is not None

    # The 2-bit relational self closes under the original reversible dynamics.
    assert difference_witness(P2, F) is None
    assert all(P2(F(x)) == (P2(x)[1], P2(x)[0] ^ P2(x)[1])
               for x in STATES)
    assert len(set(P2(x) for x in STATES)) == 4
    for x in STATES:
        flipped = tuple(v ^ 1 for v in x)
        assert P2(x) == P2(flipped)

    # A new reversible selective influence exposes previously invisible distinctions.
    w = difference_witness(P2, T)
    assert w is not None
    init = partition_for(P2)
    closed_f, hist_f = closure_refinement(init, (F,))
    closed_ft, hist_ft = closure_refinement(init, (F, T))
    assert len(set(closed_f.values())) == 4
    assert len(set(closed_ft.values())) == 8
    assert len(set(init.values())) == 4
    assert all(closed_ft[x] != closed_ft[y] for x in STATES for y in STATES if x != y)

    result = {
        "model": "R5 triplet reversible finite dynamics",
        "microstates": 8,
        "initial_relational_classes": 4,
        "P1_closed_under_F": False,
        "P2_closed_under_F": True,
        "P2_closed_under_selective_T": False,
        "F_bijective_order": 3,
        "T_bijective_order": 2,
        "refinement_under_F": hist_f,
        "refinement_under_F_and_T": hist_ft,
        "final_classes_F": len(set(closed_f.values())),
        "final_classes_F_and_T": len(set(closed_ft.values())),
        "witness": {
            "x": w[0], "y": w[1], "same_initial_projection": w[2],
            "projection_after_T_x": w[3],
            "projection_after_T_y": w[4],
        },
        "status": "REP / DER / exact finite NEG for unconditional closure"
    }
    print(json.dumps(result, sort_keys=True, ensure_ascii=False, indent=2))
    print("ALL EXACT CHECKS PASSED")
    return result

if __name__ == "__main__":
    verify()
