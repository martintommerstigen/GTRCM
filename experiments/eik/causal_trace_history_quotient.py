#!/usr/bin/env python3
"""Eik R17 — causal trace quotient without a global clock, and history aliasing.

Uses the conditional R14 local gate on a 4-node path with three edge events:
    e0=(0,1), e1=(1,2), e2=(2,3).

Exact locality from R16:
- e0 and e2 are disjoint and commute as global maps;
- adjacent generators need not commute.

Define two event words as trace-equivalent if they differ only by swaps of
adjacent INDEPENDENT (disjoint-edge) events. This is the standard finite
trace-monoid / Mazurkiewicz-trace construction.

Results checked exhaustively:
1. Every word in one trace class induces exactly the same global transition.
2. Therefore a global linear event index contains unphysical ordering
   information between independent events.
3. Distinct trace classes can still induce the same complete present-state
   transition: at length 4, e0^4, e1^4, e2^4 are distinct traces but all equal
   the identity because each local R14 gate has order 4.
4. Even when two adjacent orders are different global operators, a particular
   preparation can alias them to the same present state, while another
   preparation distinguishes them.

This is a constructive GTRCM-compatible separation:
    analyst event sequence
      -> quotient by independent reorderings
      -> causal trace
      -> only those historical distinctions that survive as present
         consequences remain physically recoverable.

Status: conditional DER / exhaustive DEM / NEG / OPEN.
"""

from __future__ import annotations

from collections import defaultdict
from itertools import product
import json

N_NODES = 4
EDGES = ((0, 1), (1, 2), (2, 3))
N_BITS = N_NODES + len(EDGES)
STATES = tuple(product((0, 1), repeat=N_BITS))
STATE_INDEX = {s: i for i, s in enumerate(STATES)}


def local_gate(a: int, b: int, m: int) -> tuple[int, int, int]:
    d = a ^ b
    return a ^ (m & d), b ^ (m & d), m ^ d


def act(state: tuple[int, ...], edge_index: int) -> tuple[int, ...]:
    s = list(state)
    u, v = EDGES[edge_index]
    mi = N_NODES + edge_index
    s[u], s[v], s[mi] = local_gate(s[u], s[v], s[mi])
    return tuple(s)


def apply_word(
    state: tuple[int, ...],
    word: tuple[int, ...],
) -> tuple[int, ...]:
    for edge_index in word:
        state = act(state, edge_index)
    return state


def transition_operator(word: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(STATE_INDEX[apply_word(s, word)] for s in STATES)


def independent(e: int, f: int) -> bool:
    return set(EDGES[e]).isdisjoint(EDGES[f])


def trace_class(word: tuple[int, ...]) -> set[tuple[int, ...]]:
    """Closure under adjacent swaps of independent generators."""
    seen = {word}
    queue = [word]
    for current in queue:
        for i in range(len(current) - 1):
            if independent(current[i], current[i + 1]):
                swapped = (
                    current[:i]
                    + (current[i + 1], current[i])
                    + current[i + 2:]
                )
                if swapped not in seen:
                    seen.add(swapped)
                    queue.append(swapped)
    return seen


def canonical_trace(word: tuple[int, ...]) -> tuple[int, ...]:
    return min(trace_class(word))


def word_string(word: tuple[int, ...]) -> str:
    return "".join(str(x) for x in word)


def audit_lengths(max_length: int = 5) -> list[dict]:
    results = []

    for length in range(1, max_length + 1):
        by_trace: dict[tuple[int, ...], list[tuple[int, ...]]] = defaultdict(list)
        by_operator: dict[tuple[int, ...], set[tuple[int, ...]]] = defaultdict(set)

        for word in product(range(len(EDGES)), repeat=length):
            canonical = canonical_trace(word)
            by_trace[canonical].append(word)
            by_operator[transition_operator(word)].add(canonical)

        # Every trace class must have one transition operator.
        for canonical, words in by_trace.items():
            operators = {transition_operator(w) for w in words}
            assert len(operators) == 1, canonical

        collisions = [
            sorted(traces)
            for traces in by_operator.values()
            if len(traces) > 1
        ]

        results.append({
            "length": length,
            "word_count": len(EDGES) ** length,
            "causal_trace_classes": len(by_trace),
            "distinct_global_transition_operators": len(by_operator),
            "operator_collision_count": len(collisions),
            "max_trace_classes_per_operator": max(
                (len(c) for c in collisions),
                default=1,
            ),
            "collision_examples": [
                [word_string(w) for w in collision]
                for collision in collisions[:5]
            ],
        })

    return results


def verify_order_four_identity() -> dict:
    identity = tuple(range(len(STATES)))
    words = [(0, 0, 0, 0), (1, 1, 1, 1), (2, 2, 2, 2)]

    assert all(transition_operator(w) == identity for w in words)
    assert len({canonical_trace(w) for w in words}) == 3

    # Local gate itself has order four on every 3-bit local state.
    local_states = tuple(product((0, 1), repeat=3))
    for x in local_states:
        y = x
        for _ in range(4):
            y = local_gate(*y)
        assert y == x

    return {
        "distinct_causal_traces": [word_string(w) for w in words],
        "all_induce_global_identity": True,
        "local_gate_order_divides_four": True,
    }


def state_dependent_aliasing() -> dict:
    # Adjacent words: causally distinct because e0/e1 share node 1.
    w01 = (0, 1)
    w10 = (1, 0)
    assert canonical_trace(w01) != canonical_trace(w10)
    assert transition_operator(w01) != transition_operator(w10)

    # A preparation on which the different causal order is not retained.
    alias_state = (0, 0, 1, 0, 0, 0, 0)
    alias_01 = apply_word(alias_state, w01)
    alias_10 = apply_word(alias_state, w10)
    assert alias_01 == alias_10

    # A preparation on which the order becomes a present physical difference.
    witness_state = (0, 0, 1, 0, 0, 1, 0)
    witness_01 = apply_word(witness_state, w01)
    witness_10 = apply_word(witness_state, w10)
    assert witness_01 != witness_10

    return {
        "causally_distinct_words": ["01", "10"],
        "global_operators_different": True,
        "aliasing_preparation": {
            "input": list(alias_state),
            "01_output": list(alias_01),
            "10_output": list(alias_10),
            "present_state_distinguishes_order": False,
        },
        "witness_preparation": {
            "input": list(witness_state),
            "01_output": list(witness_01),
            "10_output": list(witness_10),
            "present_state_distinguishes_order": True,
        },
    }


def verify() -> dict:
    # General disjoint commutation of e0,e2.
    assert all(
        act(act(s, 0), 2) == act(act(s, 2), 0)
        for s in STATES
    )

    length_audit = audit_lengths(5)

    expected = {
        1: (3, 3),
        2: (8, 8),
        3: (21, 21),
        4: (55, 53),
    }
    for row in length_audit:
        if row["length"] in expected:
            traces, operators = expected[row["length"]]
            assert row["causal_trace_classes"] == traces
            assert row["distinct_global_transition_operators"] == operators

    # First operator-level history aliasing occurs at length 4.
    assert all(
        row["operator_collision_count"] == 0
        for row in length_audit
        if row["length"] <= 3
    )
    row4 = next(r for r in length_audit if r["length"] == 4)
    assert row4["operator_collision_count"] == 1
    assert set(row4["collision_examples"][0]) == {"0000", "1111", "2222"}

    result = {
        "status": "PASS",
        "independence_relation": {
            "disjoint_edges": [[0, 2]],
            "interpretation": "only e0 and e2 are independent on this path",
        },
        "length_audit": length_audit,
        "order_four_alias": verify_order_four_identity(),
        "state_dependent_history_access": state_dependent_aliasing(),
        "conditional_result": (
            "The local microevent algebra admits a causal-trace quotient: "
            "global order between disjoint events is representational, while "
            "order between overlapping events can be physically operative. "
            "However, even distinct causal traces need not remain recoverable "
            "from the present state. History is physically available only "
            "through consequences that survive in the current organization."
        ),
        "not_generated": [
            "which event occurs",
            "a fundamental global timestamp",
            "a durable physical archive of the event word",
            "a Lorentzian continuum",
            "probabilities over causal traces",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
