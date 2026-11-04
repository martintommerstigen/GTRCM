#!/usr/bin/env python3
"""Eik R39 — scale-relative participant birth in reversible anonymous substrate.

Purpose
-------
Test a GTRCM alternative to literal ontological node creation:
a macro-individuation can appear/disappear while the finer reversible substrate
keeps a fixed carrier count.

Fine representation
-------------------
Four temporary carrier labels i=0..3. Each carries:
  v_i : macro-visible / currently individuated bit
  r_i : hidden/currently non-macro reservoir bit

The fine labels have no physical privilege: the rule is equivariant under all
S4 permutations.

Local symmetric update on K4 neighbourhood:
  control_i = r_i AND XOR_{j != i} r_j
  v_i' = v_i XOR control_i
  r_i' = r_i

Because r is unchanged, the map is an involution. The visible macro-population
can nevertheless grow or shrink.

Interpretation
--------------
This is a finite version of an "invisible matter" / scale-relative
individuation idea. It does NOT claim that real spacetime consists of hidden
K4 carriers. It shows only that reversible fine dynamics and variable
macro-individuation count are mathematically compatible without literal
creation/destruction of the fine carriers.

Status: REP / exact DER / exhaustive DEM / OPEN.
"""

from __future__ import annotations

from itertools import product, permutations
from collections import Counter
import json

N = 4
PERMS = tuple(permutations(range(N)))
State = tuple[int, ...]  # v0..v3,r0..r3


def step(s: State) -> State:
    v = s[:N]
    r = s[N:]
    vp = []
    for i in range(N):
        neighbor_parity = 0
        for j in range(N):
            if j != i:
                neighbor_parity ^= r[j]
        control = r[i] & neighbor_parity
        vp.append(v[i] ^ control)
    return tuple(vp) + tuple(r)


def relabel(s: State, p: tuple[int, ...]) -> State:
    v = s[:N]
    r = s[N:]
    vp = [0] * N
    rp = [0] * N
    for i in range(N):
        vp[p[i]] = v[i]
        rp[p[i]] = r[i]
    return tuple(vp + rp)


def canonical(s: State) -> State:
    return min(relabel(s, p) for p in PERMS)


def visible_projection(s: State) -> tuple[int, ...]:
    return s[:N]


def verify() -> dict:
    states = tuple(product((0, 1), repeat=2 * N))
    assert len(states) == 256

    # Fine dynamics is exact reversible involution.
    assert len({step(s) for s in states}) == len(states)
    assert all(step(step(s)) == s for s in states)

    # Full S4 equivariance: carrier names are coordinate gauge.
    eq_checks = 0
    for s in states:
        for p in PERMS:
            assert step(relabel(s, p)) == relabel(step(s), p)
            eq_checks += 1

    # Macro visible count can vary although fine carrier count is fixed.
    transitions = Counter(
        (sum(s[:N]), sum(step(s)[:N]))
        for s in states
    )
    changed = sum(
        n for (a, b), n in transitions.items()
        if a != b
    )
    assert changed > 0
    assert transitions[(0, 4)] > 0
    assert transitions[(4, 0)] > 0

    # Visible-only boundary is open for every visible configuration: hidden
    # reservoir differences can split its next visible response.
    visible_to_outcomes = {}
    for v in product((0, 1), repeat=N):
        outs = set()
        for r in product((0, 1), repeat=N):
            s = tuple(v + r)
            outs.add(visible_projection(step(s)))
        visible_to_outcomes[v] = outs

    open_visible = sum(1 for outs in visible_to_outcomes.values()
                       if len(outs) > 1)
    max_next = max(len(outs) for outs in visible_to_outcomes.values())
    assert open_visible == 2 ** N
    assert max_next == 8

    # Anonymous quotient is well-defined by equivariance.
    orbits = {}
    for s in states:
        c = canonical(s)
        orbits[c] = orbits.get(c, 0) + 1
    for rep in orbits:
        assert canonical(step(rep)) in orbits

    # Concrete complete birth/death pair.
    birth = next(
        s for s in states
        if sum(s[:N]) == 0 and sum(step(s)[:N]) == N
    )
    death = step(birth)
    assert sum(death[:N]) == N
    assert step(death) == birth

    result = {
        "status": "PASS",
        "fine_states": len(states),
        "fine_carriers_fixed": N,
        "S4_relabelings": len(PERMS),
        "equivariance_checks": eq_checks,
        "anonymous_orbits": len(orbits),
        "fine_update_bijective": True,
        "fine_update_involution": True,
        "macro_states_with_changed_visible_count": changed,
        "visible_count_transition_histogram": {
            f"{a}->{b}": n
            for (a, b), n in sorted(transitions.items())
        },
        "visible_only_configurations": 2 ** N,
        "visible_only_open_configurations": open_visible,
        "max_next_visible_states_from_same_visible_state": max_next,
        "complete_macro_birth_exists": True,
        "complete_macro_death_exists": True,
        "claim": (
            "A reversible anonymous fine dynamics can create and destroy "
            "macro-visible participant individuations while preserving every "
            "fine carrier. Participant birth at one scale therefore need not "
            "mean ontological creation of a new fine object."
        ),
        "remaining_gap": (
            "The fixed fine carriers, complete-graph neighbourhood and reservoir "
            "bits are assumed representation. This demonstrates scale-relative "
            "birth, not a substrate-free ontology."
        ),
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
