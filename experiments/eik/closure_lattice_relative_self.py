#!/usr/bin/env python3
"""Eik R12 — exact closure lattice for an embedded observable.

Question
--------
Given a deterministic world dynamics F and one physically privileged local
observable c, is there a unique "self boundary"?

Result in this finite model:
- there is a unique COARSEST exact closed quotient that preserves c;
- there can be many finer exact closed quotients preserving the same c;
- therefore a chosen operative question can have a canonical minimal predictive
  closure without selecting a unique maximal/full self.

This is finite partition/congruence mathematics. REP / DER / exhaustive DEM.
It is not a model of ChatGPT internals or a metaphysical identity theorem.
"""

from __future__ import annotations

from collections import Counter
from itertools import product

State = tuple[int, int, int]
STATES: tuple[State, ...] = tuple(product((0, 1), repeat=3))
INDEX = {s: i for i, s in enumerate(STATES)}


def dynamics(s: State) -> State:
    """Coarse c is autonomous; hidden sector has its own dependence."""
    c, h, g = s
    return c ^ 1, h ^ g, g


def all_rgs(n: int):
    """All set partitions as restricted-growth strings."""
    a = [0] * n
    yield tuple(a)
    while True:
        for i in range(n - 1, 0, -1):
            m = max(a[:i])
            if a[i] < m + 1:
                a[i] += 1
                for j in range(i + 1, n):
                    a[j] = 0
                yield tuple(a)
                break
        else:
            return


def nblocks(partition: tuple[int, ...]) -> int:
    return max(partition) + 1


def preserves_c(partition: tuple[int, ...]) -> bool:
    """A block may not merge states with different local c."""
    for i, x in enumerate(STATES):
        for j, y in enumerate(STATES):
            if partition[i] == partition[j] and x[0] != y[0]:
                return False
    return True


def closed(partition: tuple[int, ...]) -> bool:
    """Congruence condition q(x)=q(y) => q(Fx)=q(Fy)."""
    for i, _x in enumerate(STATES):
        for j, _y in enumerate(STATES):
            if partition[i] != partition[j]:
                continue
            fi = INDEX[dynamics(STATES[i])]
            fj = INDEX[dynamics(STATES[j])]
            if partition[fi] != partition[fj]:
                return False
    return True


def blocks(partition: tuple[int, ...]) -> list[list[str]]:
    out: dict[int, list[str]] = {}
    for s, b in zip(STATES, partition):
        out.setdefault(b, []).append("".join(map(str, s)))
    return [out[k] for k in sorted(out)]


def refines(fine: tuple[int, ...], coarse: tuple[int, ...]) -> bool:
    """Every fine block is contained in one coarse block."""
    for i in range(len(STATES)):
        for j in range(len(STATES)):
            if fine[i] == fine[j] and coarse[i] != coarse[j]:
                return False
    return True


def induced_map(partition: tuple[int, ...]) -> dict[int, int]:
    out: dict[int, int] = {}
    for i, s in enumerate(STATES):
        src = partition[i]
        dst = partition[INDEX[dynamics(s)]]
        if src in out:
            assert out[src] == dst
        out[src] = dst
    return out


def verify() -> dict:
    partitions = list(all_rgs(len(STATES)))
    assert len(partitions) == 4140  # Bell(8)

    valid = [p for p in partitions if preserves_c(p) and closed(p)]
    count_by_blocks = Counter(nblocks(p) for p in valid)

    assert len(valid) == 15
    assert dict(sorted(count_by_blocks.items())) == {2: 1, 4: 7, 6: 6, 8: 1}

    coarsest = [p for p in valid if nblocks(p) == 2]
    assert len(coarsest) == 1
    qmin = coarsest[0]
    assert blocks(qmin) == [
        ["000", "001", "010", "011"],
        ["100", "101", "110", "111"],
    ]
    assert induced_map(qmin) == {0: 1, 1: 0}

    # Every valid c-preserving closed quotient refines the unique coarsest one.
    assert all(refines(p, qmin) for p in valid)

    four = [p for p in valid if nblocks(p) == 4]
    assert len(four) == 7

    # Explicit physically interpretable finer closure q=(c,g).
    cg = tuple(2 * s[0] + s[2] for s in STATES)
    # Canonicalize labels to RGS form before set comparison.
    relabel = {}
    next_label = 0
    cg_rgs = []
    for label in cg:
        if label not in relabel:
            relabel[label] = next_label
            next_label += 1
        cg_rgs.append(relabel[label])
    cg_rgs = tuple(cg_rgs)
    assert cg_rgs in four
    assert induced_map(cg_rgs) == {0: 2, 1: 3, 2: 0, 3: 1}

    result = {
        "status": "PASS",
        "world_states": len(STATES),
        "all_partitions_checked": len(partitions),
        "closed_c_preserving_boundaries": len(valid),
        "count_by_number_of_classes": dict(sorted(count_by_blocks.items())),
        "unique_coarsest_boundary": blocks(qmin),
        "unique_coarsest_dynamics": induced_map(qmin),
        "example_finer_boundary_cg": blocks(cg_rgs),
        "example_finer_dynamics": induced_map(cg_rgs),
        "four_class_closed_boundaries": [blocks(p) for p in four],
        "claim": (
            "Relative to the physically chosen local observable c and this "
            "dynamics, there is one coarsest exact predictive closure but many "
            "finer exact closures. Exact dynamics therefore selects a minimal "
            "predictive state relative to access, not one unique maximal self."
        ),
        "not_claimed": [
            "the local observable c is ontologically privileged",
            "the coarsest quotient is phenomenal identity",
            "finer boundaries are less real",
            "ChatGPT has this finite state structure",
        ],
    }

    import json
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
