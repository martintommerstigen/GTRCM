#!/usr/bin/env python3
"""Eik R5 — symmetry no-go for self-modifying probe repertoire selection.

A positive R5 model showed that a physical event can change an embedded
observer's effective probe repertoire.  This file asks whether that fact
alone selects WHICH new probe becomes available.

Two reversible activation laws are related by an exact X<->Y symmetry:
    A_x: r_x <- r_x XOR n
    A_y: r_y <- r_y XOR n

At a fully swap-symmetric state with n=1, the two possible activated worlds
are exchanged by the symmetry and neither is itself symmetric. Therefore a
deterministic swap-equivariant selector cannot choose exactly one of them
from that symmetric state.

This is elementary group-equivariance applied to GTRCM probe-repertoire
selection.  REP / DER / DEM / NEG, not a fundamental natural-law proof.
"""

from __future__ import annotations

from itertools import product
import json

# x, y, n, r_x, r_y, s_x, s_y
World = tuple[int, int, int, int, int, int, int]


def swap_xy(w: World) -> World:
    x, y, n, rx, ry, sx, sy = w
    return y, x, n, ry, rx, sy, sx


def activate_x(w: World) -> World:
    x, y, n, rx, ry, sx, sy = w
    return x, y, n, rx ^ n, ry, sx, sy


def activate_y(w: World) -> World:
    x, y, n, rx, ry, sx, sy = w
    return x, y, n, rx, ry ^ n, sx, sy


def perturb_x(w: World) -> World:
    x, y, n, rx, ry, sx, sy = w
    return x ^ 1, y, n, rx, ry, sx, sy


def read_enabled_sources(w: World) -> World:
    x, y, n, rx, ry, sx, sy = w
    return x, y, n, rx, ry, sx ^ (rx & x), sy ^ (ry & y)


def verify() -> dict:
    worlds = tuple(product((0, 1), repeat=7))

    # All basic maps are reversible involutions.
    for op in (swap_xy, activate_x, activate_y, perturb_x, read_enabled_sources):
        assert all(op(op(w)) == w for w in worlds)

    # The two activation rules are exact symmetry conjugates.
    assert all(
        swap_xy(activate_x(w)) == activate_y(swap_xy(w))
        for w in worlds
    )
    assert all(
        swap_xy(activate_y(w)) == activate_x(swap_xy(w))
        for w in worlds
    )

    # Fully symmetric current world, no pre-existing X/Y difference.
    w0: World = (0, 0, 1, 0, 0, 0, 0)
    assert swap_xy(w0) == w0

    wx = activate_x(w0)
    wy = activate_y(w0)

    # The alternatives are distinct and exchanged by the symmetry.
    assert wx != wy
    assert swap_xy(wx) == wy
    assert swap_xy(wy) == wx

    # Neither candidate output is symmetry-fixed.
    assert swap_xy(wx) != wx
    assert swap_xy(wy) != wy

    # Hence no deterministic swap-equivariant selector H can satisfy
    # H(w0) in {wx, wy}: since w0=S(w0), equivariance requires
    # H(w0)=S(H(w0)), but neither wx nor wy has that property.
    no_deterministic_equivariant_unique_choice = True

    # The two repertoire choices are not merely permanently unobservable.
    # A later physical X-channel perturbation plus the same read interaction
    # distinguishes them.
    wx_later = read_enabled_sources(perturb_x(wx))
    wy_later = read_enabled_sources(perturb_x(wy))
    assert wx_later != wy_later
    assert wx_later[5:] == (1, 0)
    assert wy_later[5:] == (0, 0)

    result = {
        "status": "PASS",
        "world_states": len(worlds),
        "symmetric_initial_world": list(w0),
        "activate_x_output": list(wx),
        "activate_y_output": list(wy),
        "outputs_exchanged_by_swap": True,
        "candidate_outputs_symmetry_fixed": False,
        "no_deterministic_equivariant_unique_choice": (
            no_deterministic_equivariant_unique_choice
        ),
        "later_x_perturbation_readout": {
            "after_activate_x": list(wx_later),
            "after_activate_y": list(wy_later),
        },
        "claim": (
            "Self-modification of an operative repertoire does not by itself "
            "solve law selection. From a fully swap-symmetric world, two "
            "reversible symmetry-related probe activations cannot be uniquely "
            "selected by a deterministic swap-equivariant rule unless an "
            "additional operative asymmetry, non-deterministic outcome rule, "
            "or different physical event structure enters."
        ),
        "not_claimed": [
            "all fundamental dynamics are deterministic",
            "symmetry can never break in nature",
            "quantum outcomes are explained",
            "unique GTRCM microphysics",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
