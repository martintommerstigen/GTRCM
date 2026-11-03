#!/usr/bin/env python3
"""Eik R5 — a physical event changes an embedded individuation's probe repertoire.

Finite exact reversible representation.

World:
    (x, n, r, s)

x : a source difference that the embedded sensor may or may not access
n : an encounter/control difference
r : an internal physical resource/gate
s : an internal sensor record

Two reversible world-events:
    encounter: r <- r XOR n
    read:      s <- s XOR (r AND x)

The physically effective repertoire of S is state dependent:
    r=0: read is dynamically null for x
    r=1: read can make x operative for s

This is REP / DER / DEM only.  The gate law is chosen by the model.
It is not spontaneous curiosity, a unique GTRCM law, or phenomenal experience.
"""

from __future__ import annotations

from itertools import product
import json

World = tuple[int, int, int, int]  # x, n, r, s


def encounter(w: World) -> World:
    x, n, r, s = w
    return x, n, r ^ n, s


def read_probe(w: World) -> World:
    x, n, r, s = w
    return x, n, r, s ^ (r & x)


def sensor_view(w: World) -> tuple[int, int]:
    """Physical internal control+sensor state accessible to S."""
    _, _, r, s = w
    return r, s


def effective_probe_active(w: World) -> bool:
    """Whether read_probe can respond to x in the current physical state."""
    return w[2] == 1


def verify() -> dict:
    worlds = tuple(product((0, 1), repeat=4))

    # Both chosen world events are reversible involutions on the full state.
    assert all(encounter(encounter(w)) == w for w in worlds)
    assert all(read_probe(read_probe(w)) == w for w in worlds)
    assert len({encounter(w) for w in worlds}) == len(worlds)
    assert len({read_probe(w) for w in worlds}) == len(worlds)

    # Experimental pair: same S-state, same encounter bit, different source x.
    a0: World = (0, 1, 0, 0)
    b0: World = (1, 1, 0, 0)
    assert sensor_view(a0) == sensor_view(b0) == (0, 0)

    # Before the encounter, the available read coupling is physically null.
    a_pre = read_probe(a0)
    b_pre = read_probe(b0)
    assert sensor_view(a_pre) == sensor_view(b_pre) == (0, 0)
    assert not effective_probe_active(a0)
    assert not effective_probe_active(b0)

    # A reversible encounter writes a physical gate/resource trace.
    a1 = encounter(a0)
    b1 = encounter(b0)
    assert sensor_view(a1) == sensor_view(b1) == (1, 0)
    assert effective_probe_active(a1)
    assert effective_probe_active(b1)

    # The same probe now turns the source distinction into a sensor distinction.
    a2 = read_probe(a1)
    b2 = read_probe(b1)
    assert sensor_view(a2) == (1, 0)
    assert sensor_view(b2) == (1, 1)
    assert sensor_view(a2) != sensor_view(b2)

    # Negative control: n=0 cannot open the gate.
    c0: World = (0, 0, 0, 0)
    d0: World = (1, 0, 0, 0)
    c1, d1 = encounter(c0), encounter(d0)
    c2, d2 = read_probe(c1), read_probe(d1)
    assert sensor_view(c1) == sensor_view(d1) == (0, 0)
    assert sensor_view(c2) == sensor_view(d2) == (0, 0)
    assert not effective_probe_active(c1)
    assert not effective_probe_active(d1)

    # The resource change itself is reversible if the same encounter recurs.
    assert encounter(a1) == a0
    assert encounter(b1) == b0

    result = {
        "status": "PASS",
        "world_states": len(worlds),
        "full_encounter_bijective": True,
        "full_read_probe_bijective": True,
        "test_pair": {
            "before": {"x0": list(a0), "x1": list(b0)},
            "read_before_encounter": {"x0": list(a_pre), "x1": list(b_pre)},
            "after_encounter": {"x0": list(a1), "x1": list(b1)},
            "read_after_encounter": {"x0": list(a2), "x1": list(b2)},
        },
        "negative_control_n0": {
            "after_encounter": {"x0": list(c1), "x1": list(d1)},
            "after_read": {"x0": list(c2), "x1": list(d2)},
        },
        "claim": (
            "In this finite reversible representation, a physical encounter "
            "changes an embedded sensor's internal gate so that the same "
            "source-sensitive probe changes from dynamically ineffective to "
            "effective.  The operative repertoire is therefore state-dependent "
            "and can itself be changed by world dynamics."
        ),
        "not_claimed": [
            "endogenous discovery of a new probe law",
            "spontaneous curiosity",
            "unique natural-law selection",
            "phenomenal experience",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
