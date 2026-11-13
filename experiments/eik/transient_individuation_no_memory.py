#!/usr/bin/env python3
"""Eik R2 — transient individuation without durable sensor memory.

A reversible source-sensor coupling can make a source difference physically
operative for a sensor during an event and later exactly undo the sensor
record.

This is a finite REP/DER/DEM counterexample to the claim that every
individuation requires persistence or memory.  It does not show phenomenal
experience, learning, or a fundamental GTRCM microevent law.
"""

from __future__ import annotations

from itertools import product
import json


State = tuple[int, int]  # (source x, sensor s)


def couple(world: State) -> State:
    """Reversible CNOT-like source -> sensor coupling."""
    x, sensor = world
    return x, sensor ^ x


def verify() -> dict:
    states = tuple(product((0, 1), repeat=2))

    # Involution: applying the same coupling twice returns the full world.
    assert all(couple(couple(world)) == world for world in states)

    source_zero: State = (0, 0)
    source_one: State = (1, 0)

    mid_zero = couple(source_zero)
    mid_one = couple(source_one)

    # During the interaction, the sensor responds differently.
    assert mid_zero[1] == 0
    assert mid_one[1] == 1
    assert mid_zero[1] != mid_one[1]

    end_zero = couple(mid_zero)
    end_one = couple(mid_one)

    # The sensor carries no new persistent record after the cycle.
    assert end_zero[1] == end_one[1] == 0

    # The entire represented world returns exactly to its initial state.
    assert end_zero == source_zero
    assert end_one == source_one

    result = {
        "status": "PASS",
        "source_zero_path": [list(source_zero), list(mid_zero), list(end_zero)],
        "source_one_path": [list(source_one), list(mid_one), list(end_one)],
        "transient_sensor_difference": True,
        "durable_sensor_record": False,
        "global_cycle_exactly_reversible": True,
        "claim": (
            "A difference can be physically operative for an embedded sensor "
            "during a reversible interaction even when the sensor later "
            "returns exactly to its ready state. Persistent memory is "
            "therefore not necessary for event-local individuation in this "
            "representation."
        ),
        "not_claimed": [
            "learning",
            "delayed self-influence",
            "phenomenal experience",
            "fundamental physics",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
