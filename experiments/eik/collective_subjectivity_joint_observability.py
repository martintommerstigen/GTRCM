#!/usr/bin/env python3
r"""Eik R48 — collective subjectivity as a jointly separating family.

General finite theorem
----------------------
Let X be a fine state space, U:X->X an unknown deterministic dynamics, and
physical observers/projections q_i:X->Y_i with exact closed coarse laws F_i:

    q_i(U(x)) = F_i(q_i(x)).

Define the joint observation map

    Q(x) = (q_1(x),...,q_m(x)).

If Q is injective, then at most ONE fine U can satisfy all the coarse laws:
if U and V both satisfy them, then Q(U(x))=Q(V(x)) for every x; injectivity
gives U(x)=V(x).

If Q is not injective, uniqueness need not hold.

Exact two-bit audit
-------------------
X={(a,b)} has four states.

Observer A reads a and reports exact coarse law
    a' = a XOR 1.

Among all 4^4=256 deterministic fine maps, this alone leaves 16 candidates:
the second output bit can still be chosen independently at all four inputs.

Observer B reads b.

Case 1: B reports b'=b.
A+B jointly separate all four fine states and exactly ONE fine map survives:
    (a,b)->(a XOR 1,b).

Case 2: duplicate observer A2 also reads a with same law.
A+A2 still leave the same 16 fine maps. More observers do not help when their
joint map has the same blind spot.

Status: standard observability/separating-family DER / exhaustive DEM.
"""

from itertools import product
import json

X = tuple(product((0, 1), repeat=2))


def qA(s):
    return s[0]


def qB(s):
    return s[1]


def FA(a):
    return a ^ 1


def FB_identity(b):
    return b


def enumerate_dynamics():
    """All deterministic U:X->X, represented by output tuple in X order."""
    for outputs in product(X, repeat=len(X)):
        yield dict(zip(X, outputs))


def respects(U, q, F):
    return all(q(U[x]) == F(q(x)) for x in X)


def joint_signature(s, projections):
    return tuple(q(s) for q in projections)


def joint_injective(projections):
    return len({joint_signature(s, projections) for s in X}) == len(X)


def verify():
    all_U = list(enumerate_dynamics())
    assert len(all_U) == 4 ** 4

    A_candidates = [U for U in all_U if respects(U, qA, FA)]
    assert len(A_candidates) == 16

    AB_candidates = [
        U for U in A_candidates
        if respects(U, qB, FB_identity)
    ]
    assert len(AB_candidates) == 1
    unique = AB_candidates[0]

    expected = {s: (s[0] ^ 1, s[1]) for s in X}
    assert unique == expected

    # Duplicate A observer provides no new separation or constraint.
    AA_candidates = [
        U for U in all_U
        if respects(U, qA, FA) and respects(U, qA, FA)
    ]
    assert len(AA_candidates) == 16

    assert not joint_injective((qA,))
    assert not joint_injective((qA, qA))
    assert joint_injective((qA, qB))

    # Direct theorem check: no second U can share both exact coarse laws.
    for U in all_U:
        if respects(U, qA, FA) and respects(U, qB, FB_identity):
            assert U == unique

    result = {
        "status": "PASS",
        "fine_states": [list(x) for x in X],
        "all_deterministic_fine_laws": len(all_U),
        "A_only_candidates": len(A_candidates),
        "A_plus_duplicate_A_candidates": len(AA_candidates),
        "A_plus_B_candidates": len(AB_candidates),
        "joint_map_A_injective": joint_injective((qA,)),
        "joint_map_A_duplicate_injective": joint_injective((qA, qA)),
        "joint_map_A_B_injective": joint_injective((qA, qB)),
        "unique_A_B_fine_law": {
            str(k): list(v) for k, v in unique.items()
        },
        "claim": (
            "A family of physically realized partial perspectives can uniquely "
            "determine a finer deterministic law when their joint response map "
            "separates the fine states and each coarse response law is exact. "
            "Duplicating observers with the same blind spot adds no information."
        ),
        "gtrcm_consequence": (
            "Collective subjectivity can have a precise non-voting meaning: "
            "different embedded individuation channels jointly constrain reality "
            "when their independent operative distinctions form a separating "
            "family. No external God's-eye observer is required, but shared "
            "blind spots remain real underdetermination."
        ),
        "not_claimed": [
            "real observers have exact deterministic coarse laws",
            "joint injectivity is sufficient for phenomenal objectivity",
            "physical independence follows from mathematical distinctness",
            "all quantum/contextual systems admit this classical reconstruction",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
