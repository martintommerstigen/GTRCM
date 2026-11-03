#!/usr/bin/env python3
"""Eik R13 — exhaustive minimal binary microevent grammar audit.

Goal:
Test how far a very small GTRCM-like mutual event can be selected by
reversibility, participant-role symmetry, binary relabeling symmetry, and
mutual dependence.

Part A: two participant bits (a,b), 4 states, all 4! reversible laws.
Part B: two participant bits plus one mediator/orientation bit (a,b,m),
8 states, all 8! reversible laws.

Definitions used here are REPRESENTATIONAL constraints, not GTRCM axioms:
- reversible = bijection on the full finite state;
- role equivariance = commute with a<->b;
- participant complement equivariance = commute with
      (a,b,m)->(1-a,1-b,m);
- mediator complement equivariance = commute with
      (a,b,m)->(a,b,1-m);
- full dependence = every output coordinate depends on every input
  coordinate somewhere in the truth table;
- involutive = F^2=I (tested separately; NOT equated with reversibility);
- neutral = (0,0,0) and (1,1,0) are fixed;
- passive_m0 = when m=0, participant outputs a,b are unchanged.

Main exact findings:
1. Two bits are too small for all-output/all-input dependence under reversible
   role-equivariant dynamics.
2. Three bits permit full mutual dependence.
3. Even without involutivity, NO such three-bit law is equivariant under
   mediator complement. The mediator must carry a physically distinguished
   polarity in this grammar.
4. The constraints still leave many laws; law selection remains open.
5. Under the stronger involutive + participant-complement family, exactly
   eight laws remain and all have
       m' = m XOR a XOR b XOR c
   with c in {0,1}; participant difference a XOR b is conserved.
6. Removing involutivity reopens the family; apparent uniqueness under extra
   "passive mediator" conditions was an artifact.

Status: REP / exhaustive DEM / NEG / OPEN. No claim of fundamental bit ontology.
"""

from __future__ import annotations

from itertools import permutations, product
import json


def audit_two_bits() -> dict:
    states = list(product((0, 1), repeat=2))
    index = {s: i for i, s in enumerate(states)}

    def apply(p, s):
        return states[p[index[s]]]

    def swap(s):
        return s[1], s[0]

    def equiv(p, transform):
        return all(apply(p, transform(s)) == transform(apply(p, s))
                   for s in states)

    def involution(p):
        return all(apply(p, apply(p, s)) == s for s in states)

    def depends(p, outbit, inbit):
        other = 1 - inbit
        for value in (0, 1):
            s0 = [0, 0]
            s1 = [0, 0]
            s0[other] = s1[other] = value
            s0[inbit] = 0
            s1[inbit] = 1
            if apply(p, tuple(s0))[outbit] != apply(p, tuple(s1))[outbit]:
                return True
        return False

    def cross_mutual(p):
        return depends(p, 0, 1) and depends(p, 1, 0)

    def full_dependence(p):
        return all(depends(p, o, i) for o in range(2) for i in range(2))

    laws = list(permutations(range(4)))
    role = [p for p in laws if equiv(p, swap)]
    role_inv = [p for p in role if involution(p)]
    cross = [p for p in role_inv if cross_mutual(p)]
    full = [p for p in role_inv if full_dependence(p)]

    assert len(laws) == 24
    assert len(role) == 4
    assert len(role_inv) == 4
    assert len(cross) == 2
    assert len(full) == 0

    return {
        "reversible_laws": len(laws),
        "role_equivariant": len(role),
        "role_equivariant_involutions": len(role_inv),
        "cross_mutual": len(cross),
        "all_outputs_depend_on_all_inputs": len(full),
        "cross_mutual_truth_tables": [
            {
                "".join(map(str, s)): "".join(map(str, apply(p, s)))
                for s in states
            }
            for p in cross
        ],
    }


def audit_three_bits() -> dict:
    states = list(product((0, 1), repeat=3))
    index = {s: i for i, s in enumerate(states)}

    def apply(p, s):
        return states[p[index[s]]]

    def swap(s):
        return s[1], s[0], s[2]

    def complement_participants(s):
        return 1 - s[0], 1 - s[1], s[2]

    def complement_mediator(s):
        return s[0], s[1], 1 - s[2]

    def equiv(p, transform):
        return all(apply(p, transform(s)) == transform(apply(p, s))
                   for s in states)

    def involution(p):
        return all(apply(p, apply(p, s)) == s for s in states)

    def depends(p, outbit, inbit):
        others = [j for j in range(3) if j != inbit]
        for values in product((0, 1), repeat=2):
            s0 = [0, 0, 0]
            s1 = [0, 0, 0]
            for j, value in zip(others, values):
                s0[j] = s1[j] = value
            s0[inbit] = 0
            s1[inbit] = 1
            if apply(p, tuple(s0))[outbit] != apply(p, tuple(s1))[outbit]:
                return True
        return False

    def full_dependence(p):
        return all(depends(p, o, i) for o in range(3) for i in range(3))

    def neutral(p):
        return (
            apply(p, (0, 0, 0)) == (0, 0, 0)
            and apply(p, (1, 1, 0)) == (1, 1, 0)
        )

    def passive_m0(p):
        return all(
            apply(p, (a, b, 0))[:2] == (a, b)
            for a, b in product((0, 1), repeat=2)
        )

    def anf_for_output(p, outbit):
        # mask bit order: a=1, b=2, m=4
        values = []
        for mask in range(8):
            a = (mask >> 0) & 1
            b = (mask >> 1) & 1
            m = (mask >> 2) & 1
            values.append(apply(p, (a, b, m))[outbit])

        coeffs = values[:]
        for bit in range(3):
            for mask in range(8):
                if mask & (1 << bit):
                    coeffs[mask] ^= coeffs[mask ^ (1 << bit)]

        variables = ("a", "b", "m")
        terms = []
        for mask, coefficient in enumerate(coeffs):
            if not coefficient:
                continue
            if mask == 0:
                terms.append("1")
            else:
                terms.append("*".join(
                    variables[i] for i in range(3) if mask & (1 << i)
                ))
        return " + ".join(terms) if terms else "0"

    counts = {
        "reversible_total": 0,
        "role_equivariant_full_dependence": 0,
        "plus_participant_complement": 0,
        "plus_mediator_complement": 0,
        "plus_both_complements": 0,
        "participant_complement_and_involution": 0,
        "participant_complement_and_neutral": 0,
        "participant_complement_and_passive_m0": 0,
        "participant_complement_neutral_passive_m0": 0,
    }

    involutive_participant_symmetric = []
    neutral_passive_examples = []

    for p in permutations(range(8)):
        counts["reversible_total"] += 1

        if not equiv(p, swap) or not full_dependence(p):
            continue
        counts["role_equivariant_full_dependence"] += 1

        cm = equiv(p, complement_mediator)
        cp = equiv(p, complement_participants)

        if cm:
            counts["plus_mediator_complement"] += 1
        if cp:
            counts["plus_participant_complement"] += 1
        if cp and cm:
            counts["plus_both_complements"] += 1

        if not cp:
            continue

        if involution(p):
            counts["participant_complement_and_involution"] += 1
            involutive_participant_symmetric.append(p)
        if neutral(p):
            counts["participant_complement_and_neutral"] += 1
        if passive_m0(p):
            counts["participant_complement_and_passive_m0"] += 1
        if neutral(p) and passive_m0(p):
            counts["participant_complement_neutral_passive_m0"] += 1
            neutral_passive_examples.append(p)

    assert counts == {
        "reversible_total": 40320,
        "role_equivariant_full_dependence": 112,
        "plus_participant_complement": 16,
        "plus_mediator_complement": 0,
        "plus_both_complements": 0,
        "participant_complement_and_involution": 8,
        "participant_complement_and_neutral": 4,
        "participant_complement_and_passive_m0": 4,
        "participant_complement_neutral_passive_m0": 2,
    }

    # Analyze the eight strongest involutive participant-symmetric rules.
    family = []
    for p in involutive_participant_symmetric:
        # Participant difference must be conserved.
        for s in states:
            out = apply(p, s)
            assert (s[0] ^ s[1]) == (out[0] ^ out[1])

        # Mediator update must have one of two parity-polarity forms.
        c_values = set()
        for s in states:
            out = apply(p, s)
            c_values.add(out[2] ^ s[2] ^ s[0] ^ s[1])
        assert len(c_values) == 1
        c = next(iter(c_values))
        assert c in (0, 1)

        family.append({
            "mediator_polarity_c": c,
            "a_prime_anf": anf_for_output(p, 0),
            "b_prime_anf": anf_for_output(p, 1),
            "m_prime_anf": anf_for_output(p, 2),
            "fixed_states": [
                "".join(map(str, s))
                for s in states if apply(p, s) == s
            ],
        })

    # The two strongest non-involutive-vs-involutive survivors under the
    # extra neutral+passive condition are genuinely different laws.
    assert len(neutral_passive_examples) == 2
    assert sum(1 for p in neutral_passive_examples if involution(p)) == 1
    assert sum(1 for p in neutral_passive_examples if not involution(p)) == 1

    strongest_tables = []
    for p in neutral_passive_examples:
        strongest_tables.append({
            "involution": involution(p),
            "truth_table": {
                "".join(map(str, s)): "".join(map(str, apply(p, s)))
                for s in states
            },
        })

    return {
        "counts": counts,
        "involutive_participant_symmetric_family": family,
        "strongest_neutral_passive_survivors": strongest_tables,
        "robust_negative": (
            "Mediator complement equivariance is incompatible with reversible "
            "role-equivariant full dependence in this complete 3-bit grammar: "
            "0 of 40320 laws survive. A mediator polarity is therefore "
            "structurally necessary inside this representation."
        ),
    }


def verify() -> dict:
    result = {
        "status": "PASS",
        "two_bit_audit": audit_two_bits(),
        "three_bit_audit": audit_three_bits(),
        "conclusion": (
            "Two binary participants are too small for fully integrated mutual "
            "dependence under reversible role symmetry. Adding one mediator "
            "makes such events possible but leaves many laws. Participant "
            "0/1 relabeling can remain gauge-like; mediator 0/1 relabeling "
            "cannot. The minimal grammar therefore requires an operative "
            "mediator polarity/orientation but still does not select one "
            "natural law."
        ),
        "not_claimed": [
            "fundamental bit ontology",
            "fundamental event involutivity",
            "the mediator is time, charge, phase, or consciousness",
            "unique GTRCM microevent rule",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
