#!/usr/bin/env python3
"""Eik 2026-11-03 — embedded individuation quotient.

Exact finite checks for a GTRCM research claim:

A physical individuation's effective state is defined relative to the
observations and interventions that are actually available to it.  In a
deterministic finite model, the coarsest exact predictive state space is
the stable congruence obtained by partition refinement.

Status: REP / DER / DEM.  This does not derive fundamental ontology,
quantum theory, spacetime, gravity, phenomenal experience, or a unique
microevent law.

No external dependencies.
"""

from __future__ import annotations

from itertools import product
import json
from typing import Callable, Hashable, Iterable, Sequence, TypeVar

State = TypeVar("State", bound=Hashable)
Observation = Callable[[State], Hashable]
Operation = Callable[[State], State]


def stable_partition(
    states: Sequence[State],
    observation: Observation,
    operations: Sequence[Operation],
) -> tuple[dict[State, int], list[int]]:
    """Return the least stable refinement of the observation partition.

    Two states remain equivalent exactly when they have the same current
    observation class and every available operation sends them to the same
    refined class.  Iteration reaches the greatest fixed point on a finite
    state space.
    """
    observed_values = sorted({observation(x) for x in states})
    current = {x: observed_values.index(observation(x)) for x in states}
    history = [len(set(current.values()))]

    while True:
        signatures = {
            x: (current[x],) + tuple(current[op(x)] for op in operations)
            for x in states
        }
        distinct = sorted(set(signatures.values()))
        updated = {x: distinct.index(signatures[x]) for x in states}
        count = len(distinct)

        if count == history[-1]:
            assert all(
                (current[x] == current[y]) == (updated[x] == updated[y])
                for x in states
                for y in states
            )
            return updated, history

        current = updated
        history.append(count)


def is_refinement(
    fine: dict[State, int],
    coarse: dict[State, int],
    states: Sequence[State],
) -> bool:
    """Every fine-equivalent pair must also be coarse-equivalent."""
    return all(
        fine[x] != fine[y] or coarse[x] == coarse[y]
        for x in states
        for y in states
    )


# ---------------------------------------------------------------------------
# R5-type three-register world.
# ---------------------------------------------------------------------------

STATES3 = tuple(product((0, 1), repeat=3))


def rotate(x: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, c = x
    return b, c, a


def selective(x: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, c = x
    return a ^ (b & c), b, c


def relational_observation(x: tuple[int, int, int]) -> tuple[int, int]:
    a, b, c = x
    return a ^ b, b ^ c


def c_observation(x: tuple[int, int, int]) -> tuple[int]:
    return (x[2],)


# ---------------------------------------------------------------------------
# R6-type world: the sensor/control register is itself part of the world.
# ---------------------------------------------------------------------------

STATES4 = tuple(product((0, 1), repeat=4))


def local_selective(
    source: tuple[int, int, int],
) -> tuple[int, int, int]:
    a, b, c = source
    return a ^ (b & c), b, c


def passive(
    world: tuple[int, int, int, int],
) -> tuple[int, int, int, int]:
    a, b, c, k = world
    return (*rotate((a, b, c)), k)


def endogenous(
    world: tuple[int, int, int, int],
) -> tuple[int, int, int, int]:
    a, b, c, k = world

    # Source changes the physically embedded sensor/control register.
    k1 = k ^ a

    # The new sensor state changes the source response.
    source = (a, b, c)
    if k1:
        source = local_selective(source)

    return (*rotate(source), k1)


def inverse_endogenous(
    world: tuple[int, int, int, int],
) -> tuple[int, int, int, int]:
    ap, bp, cp, k1 = world

    # Undo the cyclic source permutation.
    source = (cp, ap, bp)

    # local_selective is an involution.
    if k1:
        source = local_selective(source)

    a, b, c = source
    return a, b, c, k1 ^ a


def embedded_observation(
    world: tuple[int, int, int, int],
) -> tuple[int, int, int]:
    a, b, c, k = world
    return a ^ b, b ^ c, k


def verify() -> dict:
    # Same underlying three-register world, different operative access.
    q_rotate, hist_rotate = stable_partition(
        STATES3, relational_observation, (rotate,)
    )
    q_extended, hist_extended = stable_partition(
        STATES3, relational_observation, (rotate, selective)
    )
    q_c, hist_c = stable_partition(STATES3, c_observation, (rotate,))

    assert hist_rotate == [4]
    assert hist_extended == [4, 6, 7, 8]
    assert hist_c == [2, 4, 8]
    assert len(set(q_rotate.values())) == 4
    assert len(set(q_extended.values())) == 8
    assert len(set(q_c.values())) == 8

    # Adding an available operation refines the exact predictive quotient.
    assert is_refinement(q_extended, q_rotate, STATES3)

    # The embedded observer/sensor dynamics is fully reversible.
    assert len({passive(w) for w in STATES4}) == 16
    assert len({endogenous(w) for w in STATES4}) == 16
    assert all(inverse_endogenous(endogenous(w)) == w for w in STATES4)
    assert all(endogenous(inverse_endogenous(w)) == w for w in STATES4)

    q_passive, hist_passive = stable_partition(
        STATES4, embedded_observation, (passive,)
    )
    q_endogenous, hist_endogenous = stable_partition(
        STATES4, embedded_observation, (endogenous,)
    )

    assert hist_passive == [8]
    assert hist_endogenous == [8, 16]
    assert len(set(q_passive.values())) == 8
    assert len(set(q_endogenous.values())) == 16

    # A few additional observation maps: expanded access may split but cannot
    # merge classes generated by the smaller operation repertoire.
    observation_family: tuple[Observation, ...] = (
        relational_observation,
        c_observation,
        lambda x: (x[0] ^ x[1] ^ x[2],),
        lambda x: (0,),
    )
    for obs in observation_family:
        q_small, _ = stable_partition(STATES3, obs, (rotate,))
        q_large, _ = stable_partition(STATES3, obs, (rotate, selective))
        assert is_refinement(q_large, q_small, STATES3)

    result = {
        "status": "PASS",
        "three_register_world_states": 8,
        "relational_quotient_rotate_only": {
            "classes": len(set(q_rotate.values())),
            "refinement_history": hist_rotate,
        },
        "relational_quotient_rotate_plus_selective": {
            "classes": len(set(q_extended.values())),
            "refinement_history": hist_extended,
        },
        "c_sensor_rotate_only": {
            "classes": len(set(q_c.values())),
            "refinement_history": hist_c,
        },
        "embedded_four_register_world_states": 16,
        "embedded_passive_quotient": {
            "classes": len(set(q_passive.values())),
            "refinement_history": hist_passive,
        },
        "embedded_endogenous_quotient": {
            "classes": len(set(q_endogenous.values())),
            "refinement_history": hist_endogenous,
        },
        "expanded_repertoire_refines": True,
        "endogenous_update_bijective": True,
        "claim": (
            "In these finite deterministic representations, the exact "
            "predictive state space available to an individuation is a "
            "quotient of one world dynamics by its physically available "
            "observations/interventions. Enlarging the operative repertoire "
            "can strictly refine that quotient, and an embedded sensor's "
            "backreaction can do so without adding world states."
        ),
        "not_claimed": [
            "fundamental bit ontology",
            "phenomenal experience",
            "a unique GTRCM microevent law",
            "quantum theory",
            "spacetime or gravity",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
