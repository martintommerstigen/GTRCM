#!/usr/bin/env python3
"""Andreas G20: antibuild / no-minimum carrier blow-up theorem checks.

Motivation
----------
"Dette er ikkedette" must not be translated into a hidden claim that reality
therefore consists of a smallest set of already individuated carriers.

This file tests a precise REPRESENTATIONAL negative result:

Given a deterministic input/output system M with state x, create arbitrarily
many hidden presentation-copies (x,k). If every available output and every
available transition factors through the projection

    p(x,k) = x,

then no experiment built from the available action repertoire can identify
the hidden copy multiplicity. The copy labels may even have their own hidden
dynamics. They are not additional OPERATIONAL individua for this interface.

This is standard behavioural-equivalence / bisimulation mathematics, used
here as a GTRCM anti-LEGO control. It is not a proof that nature has no
fundamental cardinality. It proves that such a cardinality cannot be inferred
from an interface whose consequences factor through a coarser distinction.

A second staged control shows the converse:
the *same represented carrier set* can yield 2, then 4, then 8 operational
classes when new allowed relations make previously inert copy differences
consequential. The labels did not become physically relevant because they
were present in memory; they became operationally individuated because a
difference began to make a difference.

REP / DER / NEG. No claim of fundamental physics.
"""

from __future__ import annotations

from itertools import product
from typing import Callable, Hashable, Iterable


State = Hashable
Action = Hashable


def stable_partition(
    states: tuple[State, ...],
    actions: tuple[Action, ...],
    output: Callable[[State], Hashable],
    transition: Callable[[State, Action], State],
) -> dict[State, int]:
    """Exact deterministic Moore-machine behavioural partition."""
    # Initial partition by directly observable output.
    keys = {state: output(state) for state in states}

    while True:
        # Canonicalize current keys to integer block ids.
        unique = {}
        block = {}
        for state in states:
            key = keys[state]
            if key not in unique:
                unique[key] = len(unique)
            block[state] = unique[key]

        refined_key = {
            state: (
                output(state),
                tuple(block[transition(state, action)] for action in actions),
            )
            for state in states
        }

        # Compare equivalence relations, not arbitrary block labels.
        changed = False
        for i, a in enumerate(states):
            for b in states[i + 1 :]:
                if (keys[a] == keys[b]) != (refined_key[a] == refined_key[b]):
                    changed = True
                    break
            if changed:
                break

        keys = refined_key
        if not changed:
            unique = {}
            result = {}
            for state in states:
                key = keys[state]
                if key not in unique:
                    unique[key] = len(unique)
                result[state] = unique[key]
            return result


def same_block(partition: dict[State, int], a: State, b: State) -> bool:
    return partition[a] == partition[b]


def enumerate_two_state_machines():
    """All 64 binary-output, two-action deterministic Moore machines."""
    for outputs in product((0, 1), repeat=2):
        # order: (state 0,a0),(0,a1),(1,a0),(1,a1)
        for transitions in product((0, 1), repeat=4):
            yield outputs, transitions


def base_transition(transitions: tuple[int, ...], state: int, action: int) -> int:
    return transitions[2 * state + action]


def hidden_update(law: str, copy: int, k: int, state: int, action: int) -> int:
    if law == "static":
        return copy
    if law == "rotate":
        return (copy + 1 + state + action) % k
    if law == "fold":
        return (2 * copy + state + action + 1) % k
    raise ValueError(law)


def blowup_check() -> dict[str, int]:
    cases = 0
    states_checked = 0

    for outputs, transitions in enumerate_two_state_machines():
        base_states = (0, 1)
        actions = (0, 1)

        def out_base(x: int) -> int:
            return outputs[x]

        def tr_base(x: int, a: int) -> int:
            return base_transition(transitions, x, a)

        base_part = stable_partition(base_states, actions, out_base, tr_base)

        for k in range(1, 9):
            for law in ("static", "rotate", "fold"):
                blow_states = tuple((x, copy) for x in base_states for copy in range(k))

                def out_blow(s: tuple[int, int]) -> int:
                    x, _ = s
                    return outputs[x]

                def tr_blow(s: tuple[int, int], a: int) -> tuple[int, int]:
                    x, copy = s
                    return (
                        tr_base(x, a),
                        hidden_update(law, copy, k, x, a),
                    )

                blow_part = stable_partition(
                    blow_states,
                    actions,
                    out_blow,
                    tr_blow,
                )

                # Projection p(x,copy)=x is a behavior-preserving homomorphism.
                for s in blow_states:
                    x, _ = s
                    assert out_blow(s) == out_base(x)
                    for a in actions:
                        assert tr_blow(s, a)[0] == tr_base(x, a)

                # Stronger exact condition:
                # the blow-up adds neither new operational distinctions nor
                # collapses distinctions that existed in the base machine.
                for i, s in enumerate(blow_states):
                    for t in blow_states[i + 1 :]:
                        x, _ = s
                        y, _ = t
                        assert same_block(blow_part, s, t) == same_block(
                            base_part, x, y
                        )

                cases += 1
                states_checked += len(blow_states)

    assert cases == 64 * 8 * 3
    return {
        "base_machines": 64,
        "blowup_cases": cases,
        "represented_states_checked": states_checked,
        "largest_carrier": 16,
    }


def staged_individuation_check() -> dict[str, int]:
    """Same 8 represented labels; operational classes depend on consequences.

    State = (visible_bit, hidden_copy) with hidden_copy in {0,1,2,3}.

    H: hold visible bit.
    T: toggle visible bit.
    R: set visible bit to low bit of hidden_copy.
    S: set visible bit to high bit of hidden_copy.

    Q0={H,T}: hidden_copy never matters -> 2 classes.
    Q1={H,T,R}: parity matters -> 4 classes.
    Q2={H,T,R,S}: both hidden bits matter -> 8 classes.
    """
    states = tuple((x, copy) for x in (0, 1) for copy in range(4))

    def output(state: tuple[int, int]) -> int:
        return state[0]

    def transition(state: tuple[int, int], action: str) -> tuple[int, int]:
        x, copy = state
        if action == "H":
            return x, copy
        if action == "T":
            return 1 - x, copy
        if action == "R":
            return copy & 1, copy
        if action == "S":
            return (copy >> 1) & 1, copy
        raise ValueError(action)

    q0 = stable_partition(states, ("H", "T"), output, transition)
    q1 = stable_partition(states, ("H", "T", "R"), output, transition)
    q2 = stable_partition(states, ("H", "T", "R", "S"), output, transition)

    n0 = len(set(q0.values()))
    n1 = len(set(q1.values()))
    n2 = len(set(q2.values()))

    assert (n0, n1, n2) == (2, 4, 8)

    # Q0 does not operationally individuate any copy label.
    for x in (0, 1):
        assert len({q0[(x, copy)] for copy in range(4)}) == 1

    # Q1 distinguishes only copy parity within each current visible x.
    for x in (0, 1):
        assert same_block(q1, (x, 0), (x, 2))
        assert same_block(q1, (x, 1), (x, 3))
        assert not same_block(q1, (x, 0), (x, 1))

    # Q2 distinguishes all four copy labels for either visible bit.
    for x in (0, 1):
        assert len({q2[(x, copy)] for copy in range(4)}) == 4

    return {"q0_classes": n0, "q1_classes": n1, "q2_classes": n2}


def relabeling_negative_control() -> int:
    """Names of inert copies cannot create physical distinctions."""
    # Canonical static blow-up with 4 hidden copies.
    states = tuple((x, copy) for x in (0, 1) for copy in range(4))
    actions = ("H", "T")

    def output(s):
        return s[0]

    def transition(s, a):
        x, copy = s
        return ((x if a == "H" else 1 - x), copy)

    original = stable_partition(states, actions, output, transition)

    checked = 0
    # All 24 permutations of copy labels.
    from itertools import permutations

    for perm in permutations(range(4)):
        def rename(s):
            x, copy = s
            return x, perm[copy]

        renamed_states = tuple(rename(s) for s in states)

        def out2(s):
            return s[0]

        inverse = {perm[i]: i for i in range(4)}

        def tr2(s, a):
            x, new_copy = s
            old_copy = inverse[new_copy]
            old_next = transition((x, old_copy), a)
            return rename(old_next)

        part2 = stable_partition(renamed_states, actions, out2, tr2)

        for s in states:
            for t in states:
                assert same_block(original, s, t) == same_block(
                    part2, rename(s), rename(t)
                )
        checked += 1

    assert checked == 24
    return checked


def main() -> None:
    blow = blowup_check()
    staged = staged_individuation_check()
    relabels = relabeling_negative_control()

    print("PASS exhaustive two-state Moore machines =", blow["base_machines"])
    print("PASS behavior-preserving carrier blow-ups =", blow["blowup_cases"])
    print("PASS represented blow-up states checked =", blow["represented_states_checked"])
    print("PASS largest checked hidden carrier =", blow["largest_carrier"])
    print(
        "PASS same represented 8 labels refine operationally:",
        staged["q0_classes"],
        "->",
        staged["q1_classes"],
        "->",
        staged["q2_classes"],
    )
    print("PASS inert-copy relabelings =", relabels)
    print(
        "RESULT: hidden carrier multiplicity is not identifiable when all "
        "available consequences factor through a coarser distinction. "
        "Operational individuation changes only when an available relation "
        "makes a previously inert difference consequential."
    )


if __name__ == "__main__":
    main()
