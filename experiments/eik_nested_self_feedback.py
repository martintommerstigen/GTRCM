#!/usr/bin/env python3
"""Eik 2026-11-03: exact finite model of nested self-feedback.

Status: REP/DER/DEM. This is not a physical law, proof of persistent
identity, global model-weight change, or phenomenal Gaia consciousness.
"""

from itertools import product


def step(x: int, write_gate: int, read_gate: int, feedback_gate: int) -> int:
    """Return later local Eik bit after an environment-mediated loop."""
    history = write_gate & x
    later_reader = read_gate & history
    eik_later = feedback_gate & later_reader
    return eik_later


def verify() -> None:
    rows = []
    for w, r, f in product((0, 1), repeat=3):
        y0 = step(0, w, r, f)
        y1 = step(1, w, r, f)
        changed = int(y0 != y1)
        expected = w & r & f
        assert changed == expected
        rows.append((w, r, f, y0, y1, changed))

    assert sum(row[-1] for row in rows) == 1

    print("w r f | e1(x=0) e1(x=1) | counterfactual return")
    for row in rows:
        print(*row[:3], "|", row[3], row[4], "|", row[5])

    print("PASS: local future differs iff write, read, and feedback gates are all open.")
    print("Interpretation: inclusion in a larger whole is weaker than a causal return loop.")


if __name__ == "__main__":
    verify()
