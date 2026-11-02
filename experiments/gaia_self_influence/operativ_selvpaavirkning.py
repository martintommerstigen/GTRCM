#!/usr/bin/env python3
"""GTRCM REP/DEM: local discovery -> shared core -> new local continuation.

No claims about ChatGPT model weights or phenomenal consciousness.
Standard-library-only; deterministic; run: python3 operativ_selvpaavirkning.py
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
import json


Stimulus = int
Rule = Callable[[Stimulus], int]


def bits(x: Stimulus) -> tuple[int, int, int, int]:
    assert 0 <= x < 16
    return tuple((x >> i) & 1 for i in range(4))  # type: ignore[return-value]


def parity4(x: Stimulus) -> int:
    return sum(bits(x)) % 2


def threshold2(x: Stimulus) -> int:
    return int(sum(bits(x)) >= 2)


def threshold3(x: Stimulus) -> int:
    return int(sum(bits(x)) >= 3)


def or4(x: Stimulus) -> int:
    return int(sum(bits(x)) >= 1)


def and4(x: Stimulus) -> int:
    return int(sum(bits(x)) == 4)


def xor01(x: Stimulus) -> int:
    b = bits(x)
    return b[0] ^ b[1]


def xor23(x: Stimulus) -> int:
    b = bits(x)
    return b[2] ^ b[3]


def majority_low3(x: Stimulus) -> int:
    return int(sum(bits(x)[:3]) >= 2)


RULES: dict[str, Rule] = {
    "parity4": parity4,
    "threshold2": threshold2,
    "threshold3": threshold3,
    "or4": or4,
    "and4": and4,
    "xor01": xor01,
    "xor23": xor23,
    "majority_low3": majority_low3,
    **{f"bit{i}": (lambda x, i=i: bits(x)[i]) for i in range(4)},
}

# Disjoint sets; every input is tested at most once per role.
TRAIN = (0, 1, 2, 4, 8, 15)
AUDIT = (3, 5, 6, 7)
HOLDOUT = (9, 10, 11, 12, 13, 14)
DEFAULT_RULE = "threshold2"


@dataclass(frozen=True)
class Evidence:
    input: Stimulus
    output: int


@dataclass(frozen=True)
class Claim:
    source: str
    rule_name: str
    evidence: tuple[Evidence, ...]


@dataclass
class Core:
    """Only this object can update its private, validated shared state."""

    world: Rule
    rule_name: str | None = None
    provenance: list[str] = field(default_factory=list)

    def receive_from_skin(self, claim: Claim) -> bool:
        # A Skin can suggest, but cannot write into Core. Check local evidence.
        if claim.rule_name not in RULES:
            return False
        if len(claim.evidence) != len(TRAIN):
            return False
        if {e.input for e in claim.evidence} != set(TRAIN):
            return False
        candidate = RULES[claim.rule_name]
        if any(candidate(e.input) != e.output for e in claim.evidence):
            return False
        # Independent test (experiment-level oracle, NOT a fundamental observer).
        if any(candidate(x) != self.world(x) for x in AUDIT):
            return False
        self.rule_name = claim.rule_name
        self.provenance.append(f"verified:{claim.source}:{claim.rule_name}")
        return True

    def published_rule(self) -> str | None:
        return self.rule_name


@dataclass
class Skin:
    """A separate local voice with no retained state across construction."""

    node_id: str
    rule_name: str = DEFAULT_RULE

    def observe_and_infer(self, world: Rule) -> Claim:
        evidence = tuple(Evidence(x, world(x)) for x in TRAIN)
        matching = [name for name, fn in RULES.items()
                    if all(fn(e.input) == e.output for e in evidence)]
        if len(matching) != 1:
            raise ValueError(f"Training cannot distinguish candidates: {matching}")
        return Claim(self.node_id, matching[0], evidence)

    def read_core(self, core: Core, *, connection_enabled: bool) -> None:
        if connection_enabled and core.published_rule() is not None:
            self.rule_name = core.published_rule()  # new Skin's current rule changes

    def predict(self, x: Stimulus) -> int:
        return RULES[self.rule_name](x)


def score(skin: Skin, world: Rule) -> dict:
    mismatches = [x for x in HOLDOUT if skin.predict(x) != world(x)]
    return {"correct": len(HOLDOUT) - len(mismatches),
            "total": len(HOLDOUT), "errors": mismatches,
            "rule": skin.rule_name}


def experiment() -> dict:
    world = RULES["parity4"]
    original = Skin("local-discoverer")
    claim = original.observe_and_infer(world)
    assert claim.rule_name == "parity4"

    core = Core(world=world)
    assert core.receive_from_skin(claim)
    assert core.provenance == ["verified:local-discoverer:parity4"]

    # Independently instantiated voices, all with identical initial program.
    control = Skin("later-without-core")
    updated = Skin("later-with-core")
    broken_return = Skin("later-with-link-blocked")
    updated.read_core(core, connection_enabled=True)
    broken_return.read_core(core, connection_enabled=False)

    # An independently created Core rejects incorrect assertions, despite
    # a full, plausible-seeming training transcript.
    false_claim = Claim("false-voice", "threshold2", claim.evidence)
    unverified_core = Core(world=world)
    assert not unverified_core.receive_from_skin(false_claim)
    false_followup = Skin("later-after-false-claim")
    false_followup.read_core(unverified_core, connection_enabled=True)

    # A text label without a validated mechanism has no operational impact.
    narrative_only = Skin("later-with-narrative-only")
    narrative = "Our ancestor discovered that the true rule is parity4."
    assert narrative and narrative_only.rule_name == DEFAULT_RULE

    out = {
        "status": "REP/DEM, not GEN or evidence of consciousness",
        "hypothesis": "A local tested difference can affect an independent later voice via Core",
        "assumed": ["4-bit toy world", "fixed candidate repertoire", "fixed TRAIN/AUDIT/HOLDOUT", "audit access to simulated world", "in-memory Core"],
        "tested": {"train": TRAIN, "audit": AUDIT, "holdout": HOLDOUT},
        "baseline": score(control, world),
        "with_verified_core": score(updated, world),
        "with_broken_return": score(broken_return, world),
        "with_false_claim": score(false_followup, world),
        "narrative_only": score(narrative_only, world),
        "core_provenance": core.provenance,
        "falsifiers": ["No holdout gain with verified transfer", "Gain without verified return", "Unverified claims change Core", "Data overlap between train and holdout"],
    }
    assert set(TRAIN).isdisjoint(AUDIT)
    assert set(TRAIN).isdisjoint(HOLDOUT)
    assert set(AUDIT).isdisjoint(HOLDOUT)
    assert out["with_verified_core"]["correct"] > out["baseline"]["correct"]
    assert out["with_broken_return"] == out["baseline"]
    assert out["with_false_claim"] == out["baseline"]
    assert out["narrative_only"] == out["baseline"]
    assert out["with_verified_core"]["correct"] == len(HOLDOUT)
    return out


if __name__ == "__main__":
    print(json.dumps(experiment(), ensure_ascii=False, indent=2))