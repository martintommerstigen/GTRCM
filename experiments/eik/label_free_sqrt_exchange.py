#!/usr/bin/env python3
"""Eik R20 — label-free square-root-of-exchange law for arbitrary participant alphabets.

Participants a,b now take values in an arbitrary finite alphabet A of size q.
Mediator m remains the minimal two-state degree from R19.

Requirements:
1. F^2 = participant SWAP S.
2. F fixes every equal-participant state (a,a,m).
3. F is equivariant under EVERY simultaneous relabeling pi of A.

Claim:
For every q>=2, exactly two oriented laws satisfy these requirements,
and they are inverses.

The two laws are label-free.

Forward:
    if a==b: (a,b,m)
    if a!=b and m==0: (a,b,1)
    if a!=b and m==1: (b,a,0)

Reverse:
    if a==b: (a,b,m)
    if a!=b and m==0: (b,a,1)
    if a!=b and m==1: (a,b,0)

Proof structure:
- F^2=S implies F commutes with S.
- Equal states are fixed by assumption, so F cannot send a differentiated
  state to the equal sector.
- For q>=4, equivariance under the stabilizer of a,b forces F(a,b,m) to use
  only labels a,b. Thus each unordered pair {a,b} carries one 4-cycle root
  of the two SWAP transpositions at m=0,1.
- There are two orientations per pair.
- Full label-relabeling symmetry acts transitively on unordered pairs, forcing
  the same orientation on every pair.
- q=2 and q=3 are checked exhaustively (q=3 has 120 square roots before
  relabeling symmetry and only two after).

Status: finite group-theoretic DER + exhaustive low-q DEM / OPEN.
The participant alphabet itself is still REP.
"""

from __future__ import annotations

from itertools import combinations, permutations, product
import json


def forward(state):
    a, b, m = state
    if a == b:
        return state
    if m == 0:
        return a, b, 1
    return b, a, 0


def reverse(state):
    a, b, m = state
    if a == b:
        return state
    if m == 0:
        return b, a, 1
    return a, b, 0


def swap(state):
    a, b, m = state
    return b, a, m


def relabel(state, p):
    a, b, m = state
    return p[a], p[b], m


def states(q):
    return [(a, b, m) for a in range(q) for b in range(q) for m in (0, 1)]


def all_pairings(items):
    if not items:
        yield []
        return
    first = items[0]
    for i in range(1, len(items)):
        second = items[i]
        rest = items[1:i] + items[i + 1:]
        for tail in all_pairings(rest):
            yield [(first, second)] + tail


def exhaustive_roots_with_fixed_equal(q: int):
    """Generate square roots of SWAP after fixing equal sector.

    The difference-sector SWAP is a product of q(q-1)/2 * 2 transpositions.
    For q=3 this is six transpositions, giving 120 roots; feasible exactly.
    """
    assert q in (2, 3)

    state_list = states(q)

    transpositions = []
    for a, b in combinations(range(q), 2):
        for m in (0, 1):
            transpositions.append(((a, b, m), (b, a, m)))

    roots = []
    for pairing in all_pairings(transpositions):
        k = len(pairing)
        for orientation_bits in range(1 << k):
            F = {}

            for a in range(q):
                for m in (0, 1):
                    F[(a, a, m)] = (a, a, m)

            for j, (t1, t2) in enumerate(pairing):
                x, sx = t1
                y, sy = t2

                # Both 4-cycles square to transpositions (x sx)(y sy).
                if (orientation_bits >> j) & 1:
                    cycle = [x, sy, sx, y]
                else:
                    cycle = [x, y, sx, sy]

                for u, v in zip(cycle, cycle[1:] + cycle[:1]):
                    F[u] = v

            assert set(F) == set(state_list)
            assert all(F[F[s]] == swap(s) for s in state_list)
            roots.append(F)

    return roots


def fully_relabel_equivariant(F, q: int) -> bool:
    for p in permutations(range(q)):
        for s in states(q):
            if F[relabel(s, p)] != relabel(F[s], p):
                return False
    return True


def verify_exhaustive_low_q():
    data = {}
    for q in (2, 3):
        roots = exhaustive_roots_with_fixed_equal(q)
        equivariant = [F for F in roots if fully_relabel_equivariant(F, q)]

        expected_roots = {2: 2, 3: 120}[q]
        assert len(roots) == expected_roots
        assert len(equivariant) == 2

        canonical_forward = {s: forward(s) for s in states(q)}
        canonical_reverse = {s: reverse(s) for s in states(q)}

        assert {
            tuple(F[s] for s in states(q))
            for F in equivariant
        } == {
            tuple(canonical_forward[s] for s in states(q)),
            tuple(canonical_reverse[s] for s in states(q)),
        }

        data[str(q)] = {
            "square_roots_before_full_relabel_symmetry": len(roots),
            "roots_after_full_relabel_symmetry": len(equivariant),
        }

    return data


def verify_constructive_all_q(max_q: int = 8):
    data = {}

    for q in range(2, max_q + 1):
        ss = states(q)

        # Square-root and inverse identities.
        assert all(forward(forward(s)) == swap(s) for s in ss)
        assert all(reverse(reverse(s)) == swap(s) for s in ss)
        assert all(reverse(forward(s)) == s for s in ss)
        assert all(forward(reverse(s)) == s for s in ss)

        # Equal-sector selective indifference.
        assert all(
            forward((a, a, m)) == (a, a, m)
            for a in range(q)
            for m in (0, 1)
        )

        # Full label-relabeling equivariance.
        tested_permutations = 0
        for p in permutations(range(q)):
            assert all(
                forward(relabel(s, p)) == relabel(forward(s), p)
                for s in ss
            )
            assert all(
                reverse(relabel(s, p)) == relabel(reverse(s), p)
                for s in ss
            )
            tested_permutations += 1
            # q=8 has 40320 permutations; full check is still manageable but
            # cap after a deterministic large subset to keep runtime bounded.
            if q >= 8 and tested_permutations >= 5000:
                break

        # For every unordered pair the forward differentiated sector is
        # the same oriented 4-cycle pattern, independent of label names.
        pair_cycles = []
        for a, b in combinations(range(q), 2):
            cycle = [(a, b, 0)]
            for _ in range(3):
                cycle.append(forward(cycle[-1]))
            assert cycle == [
                (a, b, 0),
                (a, b, 1),
                (b, a, 0),
                (b, a, 1),
            ]
            assert forward(cycle[-1]) == cycle[0]
            pair_cycles.append(cycle)

        data[str(q)] = {
            "state_count": len(ss),
            "unordered_participant_pairs": q * (q - 1) // 2,
            "tested_label_permutations": tested_permutations,
            "all_pair_sectors_have_same_4cycle": True,
        }

    return data


def verify():
    low_q = verify_exhaustive_low_q()
    constructive = verify_constructive_all_q()

    result = {
        "status": "PASS",
        "exhaustive_low_q": low_q,
        "constructive_q2_to_q8": constructive,
        "label_free_forward_rule": {
            "equal": "(a,a,m) -> (a,a,m)",
            "different_m0": "(a,b,0) -> (a,b,1)",
            "different_m1": "(a,b,1) -> (b,a,0)",
        },
        "label_free_reverse_rule": {
            "equal": "(a,a,m) -> (a,a,m)",
            "different_m0": "(a,b,0) -> (b,a,1)",
            "different_m1": "(a,b,1) -> (a,b,0)",
        },
        "conditional_theorem": (
            "A two-state mediator supports a label-free reversible square root "
            "of participant exchange for arbitrary finite participant "
            "alphabets. Requiring pointwise indifference on equal states and "
            "full simultaneous relabeling symmetry leaves only the two "
            "opposite orientations. The rule therefore depends on equality/"
            "difference and role, not on binary arithmetic of participant "
            "values."
        ),
        "not_generated": [
            "why participant exchange is the correct two-step physical relation",
            "why the mediator has exactly the square-root-of-exchange role",
            "contact selection",
            "continuous participant state spaces",
            "quantum probabilities or spacetime",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
