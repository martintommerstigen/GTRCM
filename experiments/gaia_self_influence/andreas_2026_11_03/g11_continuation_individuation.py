#!/usr/bin/env python3
"""Andreas G11: individuation from continuation behavior, not named metadata.

Known mathematical analogue:
- Myhill-Nerode / automaton minimization
- Angluin-style observation-table refinement

GTRCM purpose:
Start with no labels such as "context", "mode", or "hidden state".
Treat two access histories as the same operational state while all currently
available continuation probes give the same response. When a continuation
probe produces different consequences, split the histories into different
operational classes.

Toy oracle
----------
Hidden test state is two bits (x,y). Core never sees x or y.

output(state) = x

Actions:
    X: (x,y) -> (1-x, y)
    S: (x,y) -> (y, x)

All four hidden states are reachable from initial (0,0):
    ""    -> (0,0)
    "X"   -> (1,0)
    "XS"  -> (0,1)
    "XSX" -> (1,1)

With only the empty continuation probe, Core sees two classes by current
output x. Histories "" and "XS" both output 0, but appending S yields outputs
0 and 1. The inconsistency therefore *generates* suffix probe "S", after which
four operational classes appear.

Negative control:
If the permitted action/probe alphabet is restricted to {X}, y can never
affect any observation. The same four hidden labels collapse to only two
operational classes. G11 must not individuate an inaccessible difference.

REP/DEM only. Reset/replay query access is a strong architectural assumption.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from itertools import product


Action = str
Word = str
Signature = tuple[int, ...]


@dataclass(frozen=True)
class HiddenState:
    x: int
    y: int


class ToyOracle:
    """Black-box deterministic test environment."""

    def __init__(self, allowed_actions: tuple[Action, ...]) -> None:
        self.allowed_actions = allowed_actions

    @staticmethod
    def transition(state: HiddenState, action: Action) -> HiddenState:
        if action == "X":
            return HiddenState(1 - state.x, state.y)
        if action == "S":
            return HiddenState(state.y, state.x)
        raise ValueError(f"unknown action: {action}")

    @staticmethod
    def output(state: HiddenState) -> int:
        return state.x

    def run_state(self, word: Word) -> HiddenState:
        state = HiddenState(0, 0)
        for action in word:
            if action not in self.allowed_actions:
                raise ValueError(f"action not permitted: {action}")
            state = self.transition(state, action)
        return state

    def query(self, word: Word) -> int:
        return self.output(self.run_state(word))


ACCESS = ("", "X", "XS", "XSX")


def row(oracle: ToyOracle, access: Word, suffixes: tuple[Word, ...]) -> Signature:
    """Observed continuation signature; no hidden state identifier is used."""
    return tuple(oracle.query(access + suffix) for suffix in suffixes)


def classes(
    oracle: ToyOracle,
    access_words: tuple[Word, ...],
    suffixes: tuple[Word, ...],
) -> dict[Signature, tuple[Word, ...]]:
    groups: dict[Signature, list[Word]] = defaultdict(list)
    for access in access_words:
        groups[row(oracle, access, suffixes)].append(access)
    return {signature: tuple(words) for signature, words in groups.items()}


def find_consistency_counterexample(
    oracle: ToyOracle,
    access_words: tuple[Word, ...],
    suffixes: tuple[Word, ...],
) -> tuple[Word, Word, Action, Word] | None:
    """Find same-row histories whose one-action extensions differ.

    If row(u)==row(v) but some existing suffix e distinguishes u+a from v+a,
    then a+e is a newly justified continuation probe.
    """
    grouped = classes(oracle, access_words, suffixes)

    for histories in grouped.values():
        for i, u in enumerate(histories):
            for v in histories[i + 1 :]:
                for action in oracle.allowed_actions:
                    for suffix in suffixes:
                        left = oracle.query(u + action + suffix)
                        right = oracle.query(v + action + suffix)
                        if left != right:
                            return u, v, action, suffix

    return None


def refine_suffixes(
    oracle: ToyOracle,
    access_words: tuple[Word, ...],
    initial_suffixes: tuple[Word, ...] = ("",),
) -> tuple[tuple[Word, ...], list[dict]]:
    suffixes = list(initial_suffixes)
    journal: list[dict] = []

    while True:
        witness = find_consistency_counterexample(
            oracle,
            access_words,
            tuple(suffixes),
        )
        if witness is None:
            return tuple(suffixes), journal

        u, v, action, suffix = witness
        new_suffix = action + suffix
        assert new_suffix not in suffixes

        before = classes(oracle, access_words, tuple(suffixes))
        suffixes.append(new_suffix)
        after = classes(oracle, access_words, tuple(suffixes))

        journal.append(
            {
                "previously_same_histories": [u, v],
                "witness_action": action,
                "witness_existing_suffix": suffix,
                "generated_suffix": new_suffix,
                "classes_before": len(before),
                "classes_after": len(after),
            }
        )


def recovered_transition_table(
    oracle: ToyOracle,
    access_words: tuple[Word, ...],
    suffixes: tuple[Word, ...],
) -> dict[Signature, dict[Action, Signature]]:
    """Build transitions between operational classes using only row signatures."""
    representative: dict[Signature, Word] = {}
    for access in access_words:
        representative.setdefault(row(oracle, access, suffixes), access)

    table: dict[Signature, dict[Action, Signature]] = {}
    for signature, access in representative.items():
        table[signature] = {}
        for action in oracle.allowed_actions:
            table[signature][action] = row(
                oracle,
                access + action,
                suffixes,
            )
    return table


def full_probe_check() -> dict:
    oracle = ToyOracle(("X", "S"))

    initial_suffixes = ("",)
    initial_classes = classes(oracle, ACCESS, initial_suffixes)
    assert len(initial_classes) == 2

    # Explicitly verify the motivating witness:
    # "" and "XS" look identical now, but S distinguishes their continuation.
    assert row(oracle, "", initial_suffixes) == row(
        oracle,
        "XS",
        initial_suffixes,
    )
    assert oracle.query("S") == 0
    assert oracle.query("XSS") == 1

    suffixes, journal = refine_suffixes(oracle, ACCESS, initial_suffixes)
    assert suffixes == ("", "S")
    assert len(journal) == 1
    assert journal[0]["classes_before"] == 2
    assert journal[0]["classes_after"] == 4

    final_classes = classes(oracle, ACCESS, suffixes)
    assert len(final_classes) == 4

    # The signatures are exactly (current x, x after swap) = (x,y).
    expected = {
        "": (0, 0),
        "X": (1, 0),
        "XS": (0, 1),
        "XSX": (1, 1),
    }
    for access, signature in expected.items():
        assert row(oracle, access, suffixes) == signature

    transitions = recovered_transition_table(oracle, ACCESS, suffixes)

    # Verify recovered operational transitions without consulting hidden IDs.
    for signature in expected.values():
        x, y = signature
        assert transitions[signature]["X"] == (1 - x, y)
        assert transitions[signature]["S"] == (y, x)

    return {
        "initial_classes": len(initial_classes),
        "final_classes": len(final_classes),
        "suffixes": suffixes,
        "journal": journal,
    }


def restricted_probe_check() -> dict:
    """With only X available, y is operationally inaccessible."""
    oracle = ToyOracle(("X",))

    # We use access histories that correspond to the same four hidden states,
    # but S cannot be used by this restricted protocol. To avoid illegal access
    # queries, provide four abstract start states directly for the theorem below.
    hidden_states = (
        HiddenState(0, 0),
        HiddenState(1, 0),
        HiddenState(0, 1),
        HiddenState(1, 1),
    )

    def query_from(state: HiddenState, word: Word) -> int:
        current = state
        for action in word:
            assert action == "X"
            current = ToyOracle.transition(current, action)
        return ToyOracle.output(current)

    # Exhaust all X-only continuation words up to length 12.
    probes = tuple("X" * n for n in range(13))

    signatures = {
        state: tuple(query_from(state, probe) for probe in probes)
        for state in hidden_states
    }

    assert signatures[HiddenState(0, 0)] == signatures[HiddenState(0, 1)]
    assert signatures[HiddenState(1, 0)] == signatures[HiddenState(1, 1)]
    assert signatures[HiddenState(0, 0)] != signatures[HiddenState(1, 0)]

    # Exactly two observable classes despite four hidden labels.
    assert len(set(signatures.values())) == 2

    # Stronger than the finite check: X never changes y and output ignores y.
    # Therefore no finite X-only word can ever distinguish states differing
    # only in y. The loop above is a regression test, not the proof.
    return {
        "hidden_labels": 4,
        "operational_classes": 2,
        "tested_probe_lengths": 13,
    }


def duplicate_description_check() -> None:
    """An extra hidden color label with no transition/output role is unobservable."""

    # Two different hidden descriptions of the same x,y start state.
    # The oracle behavior is intentionally independent of color.
    for x, y in product((0, 1), repeat=2):
        for word_length in range(8):
            for actions in product(("X", "S"), repeat=word_length):
                word = "".join(actions)
                base = HiddenState(x, y)

                def run_with_color(color: int) -> int:
                    state = base
                    hidden_color = color
                    for action in word:
                        state = ToyOracle.transition(state, action)
                        hidden_color = hidden_color  # deliberately inert
                    assert hidden_color == color
                    return ToyOracle.output(state)

                assert run_with_color(0) == run_with_color(1)


def main() -> None:
    full = full_probe_check()
    restricted = restricted_probe_check()
    duplicate_description_check()

    print(
        "PASS response-only refinement:",
        full["initial_classes"],
        "->",
        full["final_classes"],
        "operational classes",
    )
    print(
        "PASS generated continuation probe set =",
        full["suffixes"],
        "from one consistency counterexample",
    )
    print("PASS recovered transition table matches all four operational signatures")
    print(
        "PASS restricted probe alphabet: hidden labels =",
        restricted["hidden_labels"],
        "operational classes =",
        restricted["operational_classes"],
    )
    print(
        "PASS inert duplicate hidden description never changes any tested observation"
    )
    print(
        "RESULT: operational individuation can be generated from differential "
        "continuation behavior without named metadata. Hidden labels that no "
        "permitted continuation can distinguish must not be counted as separate "
        "operational states for this protocol."
    )


if __name__ == "__main__":
    main()
