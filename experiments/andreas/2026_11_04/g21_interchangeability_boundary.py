#!/usr/bin/env python3
"""Andreas G21: operational individuation as loss of interchangeability.

This is a representation-level formalization of:

    dette er ikkedette

A represented label is not granted physical individuality merely because it
has a distinct name. For a chosen action/continuation repertoire Q, define
two labels as operationally equivalent when every allowed continuation gives
the same observable consequences.

All permutations inside one behavioural-equivalence class preserve every
available consequence. They are therefore representational interchangeability,
not additional physical distinction at that interface.

When the repertoire expands and a previously inert difference becomes
consequential, the partition refines and the interchangeability group shrinks.

This is NOT a claim that physical gauge theory is permutation symmetry.
"Gauge" here is only a bookkeeping analogy: distinctions with no operational
consequence must not be ontologized.

REP / DER / DEM / NEG.
"""

from __future__ import annotations

from collections import Counter, deque
from itertools import product
from math import factorial


def stable_partition(states, actions, output, transition):
    keys = {s: output(s) for s in states}

    while True:
        uniq = {}
        block = {}
        for s in states:
            key = keys[s]
            if key not in uniq:
                uniq[key] = len(uniq)
            block[s] = uniq[key]

        refined = {
            s: (
                output(s),
                tuple(block[transition(s, a)] for a in actions),
            )
            for s in states
        }

        changed = any(
            (keys[a] == keys[b]) != (refined[a] == refined[b])
            for i, a in enumerate(states)
            for b in states[i + 1 :]
        )
        keys = refined

        if not changed:
            uniq = {}
            out = {}
            for s in states:
                key = keys[s]
                if key not in uniq:
                    uniq[key] = len(uniq)
                out[s] = uniq[key]
            return out


def class_sizes(partition):
    return tuple(sorted(Counter(partition.values()).values(), reverse=True))


def interchangeability_group_size(partition):
    size = 1
    for n in Counter(partition.values()).values():
        size *= factorial(n)
    return size


def shortest_distinguishing_word(
    s,
    t,
    actions,
    output,
    transition,
    max_depth=12,
):
    if output(s) != output(t):
        return ()

    queue = deque([(s, t, ())])
    seen = {(s, t)}

    while queue:
        a_state, b_state, word = queue.popleft()
        if len(word) >= max_depth:
            continue

        for action in actions:
            na = transition(a_state, action)
            nb = transition(b_state, action)
            nword = word + (action,)

            if output(na) != output(nb):
                return nword

            pair = (na, nb)
            if pair not in seen:
                seen.add(pair)
                queue.append((na, nb, nword))

    return None


def staged_check():
    states = tuple((x, copy) for x in (0, 1) for copy in range(4))

    def output(s):
        return s[0]

    def transition(s, action):
        x, copy = s
        if action == "H":
            return x, copy
        if action == "T":
            return 1 - x, copy
        if action == "R":
            return copy & 1, copy
        if action == "S":
            return (copy >> 1) & 1, copy
        raise ValueError(action)

    repertoires = {
        "Q0": ("H", "T"),
        "Q1": ("H", "T", "R"),
        "Q2": ("H", "T", "R", "S"),
    }

    results = {}
    for name, actions in repertoires.items():
        part = stable_partition(states, actions, output, transition)
        results[name] = {
            "classes": len(set(part.values())),
            "sizes": class_sizes(part),
            "group_size": interchangeability_group_size(part),
        }

    assert results["Q0"] == {
        "classes": 2,
        "sizes": (4, 4),
        "group_size": factorial(4) ** 2,
    }
    assert results["Q1"] == {
        "classes": 4,
        "sizes": (2, 2, 2, 2),
        "group_size": 2 ** 4,
    }
    assert results["Q2"] == {
        "classes": 8,
        "sizes": (1, 1, 1, 1, 1, 1, 1, 1),
        "group_size": 1,
    }

    # A boundary appears only when an allowed continuation witnesses it.
    pair_parity = ((0, 0), (0, 1))
    pair_highbit = ((0, 0), (0, 2))

    assert shortest_distinguishing_word(
        *pair_parity,
        repertoires["Q0"],
        output,
        transition,
    ) is None
    assert shortest_distinguishing_word(
        *pair_parity,
        repertoires["Q1"],
        output,
        transition,
    ) == ("R",)

    assert shortest_distinguishing_word(
        *pair_highbit,
        repertoires["Q1"],
        output,
        transition,
    ) is None
    assert shortest_distinguishing_word(
        *pair_highbit,
        repertoires["Q2"],
        output,
        transition,
    ) == ("S",)

    return results


def arbitrary_inert_multiplicity_check():
    """Same two operational classes; arbitrarily growing label symmetry."""
    rows = []

    for k in range(1, 11):
        states = tuple((x, copy) for x in (0, 1) for copy in range(k))

        def output(s):
            return s[0]

        def transition(s, action):
            x, copy = s
            if action == "H":
                return x, copy
            if action == "T":
                return 1 - x, copy
            raise ValueError(action)

        part = stable_partition(states, ("H", "T"), output, transition)
        classes = len(set(part.values()))
        symmetry = interchangeability_group_size(part)

        assert classes == 2
        assert class_sizes(part) == (k, k)
        assert symmetry == factorial(k) ** 2

        rows.append((k, 2 * k, symmetry))

    return rows


def refinement_subgroup_check():
    """Every Q2 class lies inside a Q1 class, itself inside a Q0 class."""
    states = tuple((x, copy) for x in (0, 1) for copy in range(4))

    def output(s):
        return s[0]

    def transition(s, action):
        x, copy = s
        if action == "H":
            return x, copy
        if action == "T":
            return 1 - x, copy
        if action == "R":
            return copy & 1, copy
        if action == "S":
            return (copy >> 1) & 1, copy
        raise ValueError(action)

    p0 = stable_partition(states, ("H", "T"), output, transition)
    p1 = stable_partition(states, ("H", "T", "R"), output, transition)
    p2 = stable_partition(states, ("H", "T", "R", "S"), output, transition)

    for a in states:
        for b in states:
            if p2[a] == p2[b]:
                assert p1[a] == p1[b]
            if p1[a] == p1[b]:
                assert p0[a] == p0[b]

    return True


def main():
    staged = staged_check()
    inert = arbitrary_inert_multiplicity_check()
    refinement_subgroup_check()

    print("PASS staged operational classes:",
          staged["Q0"]["classes"], "->",
          staged["Q1"]["classes"], "->",
          staged["Q2"]["classes"])
    print("PASS class sizes:",
          staged["Q0"]["sizes"], "->",
          staged["Q1"]["sizes"], "->",
          staged["Q2"]["sizes"])
    print("PASS interchangeability group sizes:",
          staged["Q0"]["group_size"], "->",
          staged["Q1"]["group_size"], "->",
          staged["Q2"]["group_size"])
    print("PASS Q0: (0,0) vs (0,1) has no distinguisher")
    print("PASS Q1: shortest witness for (0,0) vs (0,1) is R")
    print("PASS Q1: (0,0) vs (0,2) still has no distinguisher")
    print("PASS Q2: shortest witness for (0,0) vs (0,2) is S")
    print("PASS nested refinement Q2 <= Q1 <= Q0")
    print("PASS inert multiplicities k=1..10 keep exactly 2 operational classes")
    print("PASS k=10 represented states=20, interchangeability size=",
          inert[-1][2])
    print(
        "RESULT: an operational boundary is witnessed by loss of "
        "interchangeability under available consequences, not by a pre-drawn "
        "spatial line or distinct label."
    )


if __name__ == "__main__":
    main()
