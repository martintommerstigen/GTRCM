#!/usr/bin/env python3
"""Eik R2 — probabilistic individuation quotient.

Exact finite probabilistic-bisimulation refinement with Fraction arithmetic.

Purpose:
- generalize Eik R1's deterministic operational quotient to stochastic
  action-indexed transition kernels;
- show that physically available interventions can refine the exact
  predictive state space of an individuation even when current observations
  are identical;
- keep the result explicitly model-relative.

Status: REP / DER / DEM.  This is standard finite probabilistic-bisimulation
mathematics applied to a GTRCM individuation question.  It is not a
fundamental microevent law, quantum theory, or a claim about phenomenal
experience.
"""

from __future__ import annotations

from fractions import Fraction as F
import json
from typing import Hashable, Mapping, Sequence

State = int
Kernel = Mapping[State, Mapping[State, F]]

STATES: tuple[State, ...] = tuple(range(6))
OBSERVATION: dict[State, str] = {
    0: "A",
    1: "A",
    2: "B",
    3: "B",
    4: "C",
    5: "D",
}


def distribution(**kwargs: F | int) -> dict[State, F]:
    result = {s: F(0) for s in STATES}
    for key, value in kwargs.items():
        result[int(key)] = F(value)
    assert sum(result.values(), F(0)) == 1
    assert all(value >= 0 for value in result.values())
    return result


EVOLVE: dict[State, dict[State, F]] = {
    0: distribution(**{"0": 1}),
    1: distribution(**{"1": 1}),
    2: distribution(**{"4": 1}),
    3: distribution(**{"5": 1}),
    4: distribution(**{"4": 1}),
    5: distribution(**{"5": 1}),
}

PROBE: dict[State, dict[State, F]] = {
    0: distribution(**{"2": F(1, 2), "3": F(1, 2)}),
    1: distribution(**{"2": F(3, 4), "3": F(1, 4)}),
    2: distribution(**{"2": 1}),
    3: distribution(**{"3": 1}),
    4: distribution(**{"4": 1}),
    5: distribution(**{"5": 1}),
}


def validate_kernel(kernel: Kernel) -> None:
    assert set(kernel) == set(STATES)
    for state in STATES:
        assert set(kernel[state]) == set(STATES)
        assert all(p >= 0 for p in kernel[state].values())
        assert sum(kernel[state].values(), F(0)) == 1


def stable_probabilistic_partition(
    actions: Sequence[Kernel],
) -> tuple[dict[State, int], list[int]]:
    """Coarsest observation-respecting probabilistic bisimulation.

    Starting from the current observation partition, refine until states in
    the same class assign exactly the same transition probability to every
    current class under every physically available action.
    """
    for action in actions:
        validate_kernel(action)

    observation_values = sorted(set(OBSERVATION.values()))
    current = {
        state: observation_values.index(OBSERVATION[state]) for state in STATES
    }
    history = [len(set(current.values()))]

    while True:
        blocks = sorted(set(current.values()))
        signatures: dict[State, tuple[Hashable, ...]] = {}

        for state in STATES:
            parts: list[Hashable] = [current[state]]
            for action in actions:
                for block in blocks:
                    probability = sum(
                        (
                            action[state][target]
                            for target in STATES
                            if current[target] == block
                        ),
                        F(0),
                    )
                    parts.append(probability)
            signatures[state] = tuple(parts)

        distinct = sorted(set(signatures.values()), key=repr)
        updated = {state: distinct.index(signatures[state]) for state in STATES}
        count = len(distinct)

        if count == history[-1]:
            assert all(
                (current[x] == current[y]) == (updated[x] == updated[y])
                for x in STATES
                for y in STATES
            )
            return updated, history

        current = updated
        history.append(count)


def verify() -> dict:
    base, base_history = stable_probabilistic_partition((EVOLVE,))
    extended, extended_history = stable_probabilistic_partition((EVOLVE, PROBE))

    # Under EVOLVE alone, states 0 and 1 are operationally identical for this
    # individuation despite being different fine states.
    assert OBSERVATION[0] == OBSERVATION[1] == "A"
    assert base[0] == base[1]
    assert len(set(base.values())) == 5

    # The probe does not merely reveal a label.  It creates different
    # probability mass over already future-distinguishable B states.
    assert PROBE[0][2] == F(1, 2)
    assert PROBE[1][2] == F(3, 4)
    assert extended[0] != extended[1]
    assert len(set(extended.values())) == 6

    result = {
        "status": "PASS",
        "states": len(STATES),
        "base_actions": ["evolve"],
        "base_refinement_history": base_history,
        "base_classes": len(set(base.values())),
        "states_0_1_base_equivalent": base[0] == base[1],
        "extended_actions": ["evolve", "probe"],
        "extended_refinement_history": extended_history,
        "extended_classes": len(set(extended.values())),
        "states_0_1_probe_distinguishable": extended[0] != extended[1],
        "probe_probability_to_state_2": {
            "from_0": str(PROBE[0][2]),
            "from_1": str(PROBE[1][2]),
        },
        "claim": (
            "In this finite stochastic representation, the exact predictive "
            "physics available to an individuation is the coarsest "
            "observation-respecting probabilistic bisimulation under its "
            "physically available actions. Adding a probe strictly refines "
            "that quotient by making different future response distributions "
            "operationally accessible."
        ),
        "not_claimed": [
            "fundamental Markov ontology",
            "a unique GTRCM microevent law",
            "quantum theory",
            "phenomenal experience",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
