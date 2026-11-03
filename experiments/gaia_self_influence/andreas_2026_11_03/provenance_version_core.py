#!/usr/bin/env python3
"""Andreas: provenance-preserving version-space Core (REP/DEM).

Purpose:
- keep all hypotheses not yet excluded by active evidence,
- abstain when surviving hypotheses disagree,
- retract a bad observation and restore hypotheses,
- make architectural priors explicit instead of silently treating them as data.

Finite 4-bit Boolean toy only. No claim of general intelligence or physics.
"""

from __future__ import annotations

from dataclasses import dataclass
from collections import OrderedDict
from itertools import product


INPUTS = tuple(range(16))
TRAIN = (0, 1, 2, 4, 8, 15)
AUDIT = (3, 5, 6, 7)
HOLDOUT = (9, 10, 11, 12, 13, 14)


def parity4(x: int) -> int:
    return x.bit_count() & 1


def table_from_outputs(outputs: tuple[int, ...]) -> int:
    table = 0
    for x, y in enumerate(outputs):
        table |= (y & 1) << x
    return table


def output(table: int, x: int) -> int:
    return (table >> x) & 1


def all_boolean_tables() -> tuple[int, ...]:
    return tuple(range(1 << 16))


def affine_tables() -> tuple[int, ...]:
    tables = []
    for coeff in product((0, 1), repeat=5):
        bias, *linear = coeff
        ys = []
        for x in INPUTS:
            bits = tuple((x >> i) & 1 for i in range(4))
            y = bias
            for a, b in zip(linear, bits):
                y ^= a & b
            ys.append(y)
        tables.append(table_from_outputs(tuple(ys)))
    assert len(set(tables)) == 32
    return tuple(sorted(set(tables)))


@dataclass(frozen=True)
class Observation:
    event_id: str
    x: int
    y: int
    source: str


class VersionCore:
    def __init__(self, hypotheses: tuple[int, ...], prior_name: str):
        if not hypotheses:
            raise ValueError("empty hypothesis class")
        self._base = hypotheses
        self.prior_name = prior_name
        self.events: OrderedDict[str, Observation] = OrderedDict()

    def observe(self, event_id: str, x: int, y: int, source: str) -> None:
        if event_id in self.events:
            raise ValueError("duplicate event_id")
        if x not in INPUTS or y not in (0, 1):
            raise ValueError("invalid observation")
        if not source:
            raise ValueError("source required")
        self.events[event_id] = Observation(event_id, x, y, source)
        if not self.version_space():
            del self.events[event_id]
            raise ValueError("observation makes version space empty")

    def retract(self, event_id: str) -> Observation:
        try:
            return self.events.pop(event_id)
        except KeyError as exc:
            raise ValueError("unknown event_id") from exc

    def version_space(self) -> tuple[int, ...]:
        survivors = self._base
        for event in self.events.values():
            survivors = tuple(
                h for h in survivors if output(h, event.x) == event.y
            )
        return survivors

    def predict(self, x: int) -> int | None:
        survivors = self.version_space()
        values = {output(h, x) for h in survivors}
        if len(values) == 1:
            return next(iter(values))
        return None

    def resolved_inputs(self) -> dict[int, int]:
        return {
            x: y
            for x in INPUTS
            if (y := self.predict(x)) is not None
        }

    def audit(self) -> dict:
        return {
            "prior": self.prior_name,
            "base_hypotheses": len(self._base),
            "active_events": [
                {
                    "event_id": e.event_id,
                    "x": e.x,
                    "y": e.y,
                    "source": e.source,
                }
                for e in self.events.values()
            ],
            "surviving_hypotheses": len(self.version_space()),
            "resolved_inputs": self.resolved_inputs(),
        }


def add_parity_observations(core: VersionCore, xs: tuple[int, ...], prefix: str) -> None:
    for i, x in enumerate(xs):
        core.observe(
            f"{prefix}-{i}",
            x,
            parity4(x),
            source="synthetic_parity_observation",
        )


def experiment() -> None:
    # 1) Unrestricted world class: evidence only resolves what it touches.
    open_core = VersionCore(all_boolean_tables(), "all_4bit_boolean_functions")
    assert len(open_core.version_space()) == 65536

    add_parity_observations(open_core, TRAIN, "train")
    assert len(open_core.version_space()) == 1024

    add_parity_observations(open_core, AUDIT, "audit")
    assert len(open_core.version_space()) == 64

    for x in TRAIN + AUDIT:
        assert open_core.predict(x) == parity4(x)
    assert all(open_core.predict(x) is None for x in HOLDOUT)

    # 2) A false observation has a real consequence but can be retracted.
    x = HOLDOUT[0]
    wrong = 1 - parity4(x)
    open_core.observe("bad-9", x, wrong, source="synthetic_false_source")
    assert len(open_core.version_space()) == 32
    assert open_core.predict(x) == wrong

    removed = open_core.retract("bad-9")
    assert removed.source == "synthetic_false_source"
    assert len(open_core.version_space()) == 64
    assert open_core.predict(x) is None

    # 3) Correct replacement resolves only that point in the unrestricted class.
    open_core.observe("good-9", x, parity4(x), source="synthetic_corrected_source")
    assert len(open_core.version_space()) == 32
    assert open_core.predict(x) == parity4(x)
    assert all(open_core.predict(z) is None for z in HOLDOUT[1:])

    # 4) Explicit structural prior: affine Boolean functions.
    affine_core = VersionCore(affine_tables(), "affine_boolean_functions")
    assert len(affine_core.version_space()) == 32
    add_parity_observations(affine_core, TRAIN, "train")
    assert len(affine_core.version_space()) == 1
    assert all(affine_core.predict(x) == parity4(x) for x in INPUTS)

    print("PASS unrestricted: 65536 -> 1024 after TRAIN -> 64 after AUDIT")
    print("PASS abstention: all 6 unseen HOLDOUT inputs unresolved")
    print("PASS correction: false event 64->32, retract 32->64, replacement 64->32")
    print("PASS corrected open class: only observed holdout point becomes resolved")
    print("PASS explicit affine prior: 32 -> 1 after TRAIN, then all 16 inputs resolved")
    print("RESULT: cross-context generalization came from an explicit structural prior;")
    print("        evidence provenance and prior provenance remain distinguishable.")


if __name__ == "__main__":
    experiment()
