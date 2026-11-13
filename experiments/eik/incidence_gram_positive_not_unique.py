#!/usr/bin/env python3
"""Eik R97 — relational incidence generates a positive Gram geometry, but not uniquely.

Question
--------
Can the relational closure itself supply part of the positivity structure later
used in the quantum/history bridge, without assuming a Hilbert inner product
first?

For an incidence regime let B be the participant/event incidence matrix:
    B_{p,e} = 1  iff participant-locus p is incident with event e.

Then the event-event Gram matrix
    G = B^T B
is automatically positive semidefinite because
    x^T G x = ||B x||^2 >= 0.

Two self-dual regimes are audited:
A) the dyadic cycle C7;
B) the ternary Fano plane PG(2,2).

We additionally exhaust each regime's relabeling automorphisms and ask how many
symmetric bilinear forms are invariant under all of them.  This exposes the
critical NEG: relational symmetry does NOT uniquely select the Gram response.

Results
-------
- C7: G is PSD, rank 7 for odd C7.  The automorphism group has 14 elements.
  Symmetric invariant forms have dimension 4 (diagonal + cyclic distances 1,2,3).
- Fano: G = 2 I + J, PSD positive definite, rank 7.  Automorphism group order 168.
  Symmetric invariant forms have dimension 2 (diagonal/off-diagonal).

Thus incidence supplies a canonical positive candidate, but gauge/relabeling
invariance alone leaves multiple possible positive responses.

Status: standard Gram/incidence/group mathematics / exact DER / DEM / NEG.
"""

from __future__ import annotations

from itertools import permutations, product
from fractions import Fraction as F
from collections import defaultdict
import json

N = 7
V = tuple(range(N))
PERMS = tuple(permutations(V))


def rank_rational(A):
    A = [[F(x) for x in row] for row in A]
    m = len(A)
    n = len(A[0]) if A else 0
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if A[i][c] != 0), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        p = A[r][c]
        A[r] = [x / p for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                q = A[i][c]
                A[i] = [A[i][j] - q * A[r][j] for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def transpose(A):
    return [list(row) for row in zip(*A)]


def matmul(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(len(B)))
         for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def quadratic(G, x):
    return sum(x[i] * G[i][j] * x[j]
               for i in range(len(x)) for j in range(len(x)))


def cycle_incidence():
    # columns are dyadic events (e,e+1)
    edges = tuple((i, (i + 1) % N) for i in V)
    B = [
        [int(p in edges[e]) for e in V]
        for p in V
    ]
    return B, edges


def fano_lines():
    # Cyclic Fano difference-set representation.
    return tuple(
        tuple(sorted((i % 7, (i + 1) % 7, (i + 3) % 7)))
        for i in V
    )


def fano_incidence():
    lines = fano_lines()
    B = [
        [int(p in lines[e]) for e in V]
        for p in V
    ]
    return B, lines


def preserve_cycle(p):
    edges = {tuple(sorted((i, (i + 1) % N))) for i in V}
    image = {tuple(sorted((p[a], p[b]))) for a, b in edges}
    return image == edges


def preserve_fano(p):
    lines = set(fano_lines())
    image = {
        tuple(sorted(p[x] for x in line))
        for line in lines
    }
    return image == lines


def unordered_pair_orbits(group):
    # Symmetric matrix entries correspond to unordered pairs {i,j}, allowing i=j.
    pairs = tuple((i, j) for i in V for j in range(i, N))
    unseen = set(pairs)
    orbits = []
    while unseen:
        seed = min(unseen)
        O = set()
        for p in group:
            a, b = p[seed[0]], p[seed[1]]
            O.add((a, b) if a <= b else (b, a))
        # group closure guarantees this is the full orbit
        unseen -= O
        orbits.append(tuple(sorted(O)))
    return tuple(sorted(orbits, key=lambda O: (len(O[0]) if False else O[0], len(O))))


def gram_audit(name, B, group):
    G = matmul(transpose(B), B)
    rank = rank_rational(G)

    # Exact identity G=B^T B and exhaustive small-vector positivity.
    min_q = None
    zero_vectors = 0
    checked = 0
    for x in product((-1, 0, 1), repeat=N):
        if all(v == 0 for v in x):
            continue
        q = quadratic(G, x)
        Bx = [sum(B[i][j] * x[j] for j in V) for i in V]
        rhs = sum(y * y for y in Bx)
        assert q == rhs
        assert q >= 0
        if q == 0:
            zero_vectors += 1
        min_q = q if min_q is None else min(min_q, q)
        checked += 1

    orbits = unordered_pair_orbits(group)
    invariant_symmetric_dimension = len(orbits)

    # Identity and all-ones are always invariant and linearly independent for N>1.
    assert invariant_symmetric_dimension >= 2

    return {
        "name": name,
        "incidence_matrix": B,
        "gram_matrix": G,
        "gram_rank": rank,
        "small_integer_vectors_checked": checked,
        "nonzero_small_vectors_with_zero_gram_norm": zero_vectors,
        "minimum_small_nonzero_quadratic_value": min_q,
        "automorphism_group_order": len(group),
        "unordered_pair_orbits": [
            [list(pair) for pair in O] for O in orbits
        ],
        "symmetric_invariant_form_dimension": invariant_symmetric_dimension,
    }


def verify():
    Bc, _ = cycle_incidence()
    Bf, _ = fano_incidence()

    aut_cycle = tuple(p for p in PERMS if preserve_cycle(p))
    aut_fano = tuple(p for p in PERMS if preserve_fano(p))
    assert len(aut_cycle) == 14
    assert len(aut_fano) == 168

    cycle = gram_audit("C7", Bc, aut_cycle)
    fano = gram_audit("Fano", Bf, aut_fano)

    assert cycle["gram_rank"] == 7
    assert fano["gram_rank"] == 7
    assert cycle["symmetric_invariant_form_dimension"] == 4
    assert fano["symmetric_invariant_form_dimension"] == 2

    # Fano exact design identity: B^T B = 2I + J.
    expected_fano = [
        [3 if i == j else 1 for j in V]
        for i in V
    ]
    assert fano["gram_matrix"] == expected_fano

    # Cycle Gram: diagonal 2, off-diagonal 1 precisely for adjacent event columns.
    expected_cycle = [
        [
            2 if i == j else
            1 if ((i-j) % N in (1, N-1)) else
            0
            for j in V
        ]
        for i in V
    ]
    assert cycle["gram_matrix"] == expected_cycle

    result = {
        "status": "PASS",
        "cycle": cycle,
        "fano": fano,
        "claim": (
            "A positive semidefinite event-response geometry can be constructed "
            "directly from relational incidence as B^T B. No prior inner product "
            "on event labels is needed beyond ordinary real counting/incidence."
        ),
        "negative_result": (
            "Relabeling/gauge invariance does not uniquely select this response. "
            "The C7 relational symmetry leaves a 4-dimensional space of symmetric "
            "invariant bilinear forms; the Fano symmetry leaves a 2-dimensional "
            "space. Positivity plus symmetry therefore still needs an additional "
            "physical selection/composition principle."
        ),
        "gtrcm_consequence": (
            "Relational closure can supply a natural source of positivity, but "
            "the quantum-history D_C cannot be identified with an incidence Gram "
            "matrix merely because it is positive and gauge-invariant."
        ),
        "not_claimed": [
            "B^T B is nature's decoherence functional",
            "real incidence geometry derives complex Hilbert space",
            "positive semidefinite means Born probability",
            "automorphism invariance uniquely fixes physical dynamics",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
