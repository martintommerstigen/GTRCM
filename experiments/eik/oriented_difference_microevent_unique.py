#!/usr/bin/env python3
"""Eik R14 — a unique minimal oriented difference-event law, conditional on explicit constraints.

EXHAUSTIVE RESULT on all 8! reversible maps of three bits (a,b,m).

Representation:
- a,b : two already-individuated participant response bits;
- m   : a mediator/orientation bit with no independent agency.

Imposed constraints:
C1 reversible: F is a bijection.
C2 participant-role symmetry:
       F(b,a,m) = swap(F(a,b,m)).
C3 participant 0/1 relabeling is gauge-like:
       F(1-a,1-b,m) = complement_participants(F(a,b,m)).
C4 fully integrated dependence:
       every output coordinate depends somewhere on every input coordinate.
C5 genuine temporal orientation:
       F != F^{-1}.
C6 mediator-polarity reversal implements time reversal:
       C_m F C_m = F^{-1},
   where C_m flips m.
C7 selective indifference / mediator non-agency:
       if a=b, then F(a,b,m)=(a,b,m) for BOTH m values.

Exhaustive enumeration leaves exactly TWO oriented maps, which are inverses.
Thus there is ONE unoriented law up to choice of temporal orientation.

Forward representative:
    d = a XOR b
    a' = a XOR (m AND d)
    b' = b XOR (m AND d)
    m' = m XOR d

For d=0: identity.
For d=1 the four differentiated states form a directed 4-cycle:
    010 -> 011 -> 100 -> 101 -> 010.

The inverse is obtained by m-polarity conjugation and reverses this cycle.

This is a CONDITIONAL microevent candidate, not a derivation of nature:
- the bits/participants/mediator are REP;
- C4, C6 and especially C7 are physical hypotheses;
- no contact generation, quantum probabilities, spacetime, or Standard Model
  follows yet.

Status: REP / exhaustive DER / DEM / OPEN.
"""

from __future__ import annotations

from itertools import permutations, product
import json

State = tuple[int, int, int]
STATES = list(product((0, 1), repeat=3))
INDEX = {s: i for i, s in enumerate(STATES)}


def apply(p, s: State) -> State:
    return STATES[p[INDEX[s]]]


def swap_participants(s: State) -> State:
    return s[1], s[0], s[2]


def complement_participants(s: State) -> State:
    return 1 - s[0], 1 - s[1], s[2]


def flip_mediator(s: State) -> State:
    return s[0], s[1], 1 - s[2]


def equivariant(p, transform) -> bool:
    return all(
        apply(p, transform(s)) == transform(apply(p, s))
        for s in STATES
    )


def inverse_permutation(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def conjugate_by_involution(p, transform):
    return tuple(
        INDEX[transform(apply(p, transform(s)))]
        for s in STATES
    )


def depends_on(p, output_bit: int, input_bit: int) -> bool:
    others = [j for j in range(3) if j != input_bit]
    for values in product((0, 1), repeat=2):
        s0 = [0, 0, 0]
        s1 = [0, 0, 0]
        for j, value in zip(others, values):
            s0[j] = s1[j] = value
        s0[input_bit] = 0
        s1[input_bit] = 1
        if apply(p, tuple(s0))[output_bit] != apply(p, tuple(s1))[output_bit]:
            return True
    return False


def fully_integrated(p) -> bool:
    return all(
        depends_on(p, outbit, inbit)
        for outbit in range(3)
        for inbit in range(3)
    )


def selective_indifference(p) -> bool:
    return all(
        apply(p, (a, a, m)) == (a, a, m)
        for a, m in product((0, 1), repeat=2)
    )


def forward_formula(s: State) -> State:
    a, b, m = s
    d = a ^ b
    return (
        a ^ (m & d),
        b ^ (m & d),
        m ^ d,
    )


def inverse_formula(s: State) -> State:
    # Equivalent to flip_mediator o forward o flip_mediator.
    a, b, m = s
    d = a ^ b
    return (
        a ^ ((1 ^ m) & d),
        b ^ ((1 ^ m) & d),
        m ^ d,
    )


def cycles(p) -> list[list[str]]:
    seen = set()
    out = []
    for s in STATES:
        if s in seen:
            continue
        cycle = []
        x = s
        while x not in seen:
            seen.add(x)
            cycle.append("".join(map(str, x)))
            x = apply(p, x)
        out.append(cycle)
    return out


def verify() -> dict:
    survivors = []
    counts = {
        "reversible_total": 0,
        "C2_role_symmetry": 0,
        "C3_participant_relabel": 0,
        "C4_full_dependence": 0,
        "C5_non_involutive": 0,
        "C6_mediator_flip_is_time_reverse": 0,
        "C7_selective_indifference": 0,
    }

    for p in permutations(range(8)):
        counts["reversible_total"] += 1

        if not equivariant(p, swap_participants):
            continue
        counts["C2_role_symmetry"] += 1

        if not equivariant(p, complement_participants):
            continue
        counts["C3_participant_relabel"] += 1

        if not fully_integrated(p):
            continue
        counts["C4_full_dependence"] += 1

        pinv = inverse_permutation(p)
        if p == pinv:
            continue
        counts["C5_non_involutive"] += 1

        if conjugate_by_involution(p, flip_mediator) != pinv:
            continue
        counts["C6_mediator_flip_is_time_reverse"] += 1

        if not selective_indifference(p):
            continue
        counts["C7_selective_indifference"] += 1
        survivors.append(tuple(p))

    assert counts == {
        "reversible_total": 40320,
        "C2_role_symmetry": 192,
        "C3_participant_relabel": 32,
        "C4_full_dependence": 16,
        "C5_non_involutive": 8,
        "C6_mediator_flip_is_time_reverse": 8,
        "C7_selective_indifference": 2,
    }
    assert len(survivors) == 2
    assert inverse_permutation(survivors[0]) == survivors[1]

    forward_perm = tuple(INDEX[forward_formula(s)] for s in STATES)
    reverse_perm = tuple(INDEX[inverse_formula(s)] for s in STATES)
    assert set(survivors) == {forward_perm, reverse_perm}

    # Structural checks of the closed-form law.
    for s in STATES:
        a, b, m = s
        out = forward_formula(s)
        d = a ^ b

        # Participant difference is preserved.
        assert (out[0] ^ out[1]) == d

        # Equal participants are completely indifferent.
        if d == 0:
            assert out == s

        # Forward/reverse relation.
        assert inverse_formula(forward_formula(s)) == s
        assert forward_formula(inverse_formula(s)) == s
        assert (
            flip_mediator(forward_formula(flip_mediator(s)))
            == inverse_formula(s)
        )

    differentiated_cycle = [
        (0, 1, 0),
        (0, 1, 1),
        (1, 0, 0),
        (1, 0, 1),
    ]
    for i, state in enumerate(differentiated_cycle):
        assert forward_formula(state) == differentiated_cycle[(i + 1) % 4]
        assert inverse_formula(state) == differentiated_cycle[(i - 1) % 4]

    result = {
        "status": "PASS",
        "constraint_counts": counts,
        "surviving_oriented_laws": len(survivors),
        "surviving_unoriented_laws_mod_time_reversal": 1,
        "forward_formula": {
            "d": "a XOR b",
            "a_prime": "a XOR (m AND d)",
            "b_prime": "b XOR (m AND d)",
            "m_prime": "m XOR d",
        },
        "forward_cycles": cycles(forward_perm),
        "reverse_cycles": cycles(reverse_perm),
        "differentiated_forward_cycle": [
            "".join(map(str, s)) for s in differentiated_cycle
        ],
        "conditional_result": (
            "Within this complete 3-bit grammar and constraints C1-C7, one "
            "unoriented law survives. Equal participants are fixed; when a "
            "difference exists, the participant relation plus mediator runs "
            "through an oriented reversible four-cycle. Mediator polarity "
            "conjugates forward evolution to its inverse."
        ),
        "critical_open_assumptions": [
            "pre-existing binary participants and mediator are representation",
            "C4 every output must depend on every input",
            "C6 mediator polarity is exact time-reversal orientation",
            "C7 mediator has no independent agency when participants are equal",
            "no argument yet selects this finite grammar as nature's grammar",
        ],
        "not_generated": [
            "contact/network birth",
            "probability or Born rule",
            "continuous phase/Hilbert structure",
            "Lorentz spacetime",
            "gravity",
            "Standard Model",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
