#!/usr/bin/env python3
"""Eik R21 — complex structure on the antisymmetric difference sector.

Start from the label-free R20 law F on states (a,b,m), m in {0,1}:

    equal a=b: fixed
    a!=b,m=0: (a,b,0)->(a,b,1)
    a!=b,m=1: (a,b,1)->(b,a,0)

Let U_F be the real permutation representation on the vector space R^X of
formal response amplitudes / functions on finite states.  Let U_S represent
participant SWAP S(a,b,m)=(b,a,m).

Because F^2=S:
    U_F^2 = U_S.

Decompose R^X under U_S.
On the antisymmetric sector V_-:
    U_S = -I,
therefore
    (U_F|V_-)^2 = -I.

So the oriented half-exchange gives a genuine real complex structure J on
the antisymmetric difference sector.

For every unordered participant pair {a,b}, the two vectors
    v0 = e_(a,b,0)-e_(b,a,0)
    v1 = e_(a,b,1)-e_(b,a,1)
span an invariant 2D plane and F acts as a quarter-turn (orientation depends
on convention).  This yields one complex dimension per unordered pair.

IMPORTANT: This is still the real permutation/Koopman representation of a
finite reversible law.  It does NOT by itself give quantum superposition,
Born probabilities, tensor-product composition, or physical interference.

Status: conditional DER / exact DEM / OPEN.
"""

from __future__ import annotations

from itertools import combinations
import json
import sympy as sp


def states(q: int):
    return [(a, b, m) for a in range(q) for b in range(q) for m in (0, 1)]


def forward(s):
    a, b, m = s
    if a == b:
        return s
    if m == 0:
        return a, b, 1
    return b, a, 0


def swap(s):
    a, b, m = s
    return b, a, m


def permutation_matrix(q: int, transform) -> tuple[list[tuple[int,int,int]], sp.Matrix]:
    ss = states(q)
    index = {s: i for i, s in enumerate(ss)}
    n = len(ss)
    U = sp.zeros(n)
    # Active-on-basis convention: U e_s = e_{transform(s)}.
    for s in ss:
        U[index[transform(s)], index[s]] = 1
    return ss, U


def basis_vector(n: int, i: int) -> sp.Matrix:
    e = sp.zeros(n, 1)
    e[i, 0] = 1
    return e


def verify_q(q: int) -> dict:
    ss, UF = permutation_matrix(q, forward)
    _, US = permutation_matrix(q, swap)
    index = {s: i for i, s in enumerate(ss)}
    n = len(ss)

    assert UF * UF == US
    assert US * US == sp.eye(n)
    assert UF * US == US * UF

    # Projectors onto swap-even / swap-odd sectors.
    Pplus = (sp.eye(n) + US) / 2
    Pminus = (sp.eye(n) - US) / 2

    dim_plus = Pplus.rank()
    dim_minus = Pminus.rank()

    expected_minus = q * (q - 1)  # 2 mediator states per unordered pair
    assert dim_minus == expected_minus
    assert dim_plus + dim_minus == n
    assert dim_minus % 2 == 0

    # Restriction identity: (UF^2 + I) annihilates the odd sector.
    assert sp.simplify((UF * UF + sp.eye(n)) * Pminus) == sp.zeros(n)
    assert sp.simplify((UF * UF - sp.eye(n)) * Pplus) == sp.zeros(n)

    pair_blocks = []
    for a, b in combinations(range(q), 2):
        v0 = (
            basis_vector(n, index[(a, b, 0)])
            - basis_vector(n, index[(b, a, 0)])
        )
        v1 = (
            basis_vector(n, index[(a, b, 1)])
            - basis_vector(n, index[(b, a, 1)])
        )

        # Both lie in antisymmetric sector.
        assert US * v0 == -v0
        assert US * v1 == -v1

        # Determine the exact 2x2 matrix of UF in basis (v0,v1).
        B = v0.row_join(v1)
        gram = B.T * B
        coords0 = gram.inv() * B.T * (UF * v0)
        coords1 = gram.inv() * B.T * (UF * v1)
        J = coords0.row_join(coords1)

        assert sp.simplify(B * coords0 - UF * v0) == sp.zeros(n, 1)
        assert sp.simplify(B * coords1 - UF * v1) == sp.zeros(n, 1)
        assert J * J == -sp.eye(2)

        pair_blocks.append({
            "pair": [a, b],
            "J_block": [
                [str(J[i, j]) for j in range(2)]
                for i in range(2)
            ],
        })

    # All pair blocks are identical under full label symmetry.
    unique_blocks = {
        tuple(tuple(row) for row in block["J_block"])
        for block in pair_blocks
    }
    assert len(unique_blocks) == 1

    return {
        "q": q,
        "state_space_dimension_real": n,
        "swap_even_dimension": dim_plus,
        "swap_odd_difference_dimension_real": dim_minus,
        "induced_complex_dimension": dim_minus // 2,
        "unordered_pair_count": q * (q - 1) // 2,
        "all_pair_complex_blocks_identical": True,
        "representative_J_block": pair_blocks[0]["J_block"],
    }


def verify():
    audits = [verify_q(q) for q in range(2, 8)]

    result = {
        "status": "PASS",
        "audits": audits,
        "exact_theorem": (
            "Because the oriented microevent is a square root of participant "
            "exchange, its real permutation representation squares to -I on "
            "the swap-antisymmetric sector. It therefore defines a complex "
            "structure there. For a q-valued participant alphabet, the real "
            "difference sector has dimension q(q-1) and becomes a complex "
            "space of dimension q(q-1)/2, one complex direction per unordered "
            "participant pair."
        ),
        "interpretation": (
            "Complex structure can be representationally downstream of an "
            "oriented reversible half-exchange of physical differences rather "
            "than assumed at the ontological start."
        ),
        "critical_warning": (
            "This is still a Koopman/permutation representation of classical "
            "finite reversible dynamics. J^2=-I is necessary structure for "
            "complex quantum kinematics but is nowhere near sufficient."
        ),
        "not_generated": [
            "positive quantum inner product / strong positivity",
            "Born rule",
            "quantum tensor-product composition",
            "Bell/Tsirelson correlations",
            "continuous U(1) phase",
            "spacetime or gravity",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
