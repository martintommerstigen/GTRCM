#!/usr/bin/env python3
"""Eik R11 Instrument Lab — constructed instruments vs new physical access.

Purpose
-------
Test a RustWorld-compatible distinction without modifying RustWorld Zero:

1. Primitive physical/digital contacts are a finite current alphabet Gamma_phys.
2. Core may discover a useful *composition* of those contacts from response
   differences, without receiving a catalogue of long probe sequences.
3. A discovered composition may be compiled into a first-class instrument
   descriptor, but its primitive contact cost is preserved.
4. A frozen holdout is checked once before the descriptor is admitted.
5. A Skin-like external offer cannot directly install an instrument.
6. A genuinely new channel that is outside the closure of Gamma_phys is
   classified as PHYSICAL_ACCESS_EXPANSION, not as a learned macro.

This is REP / DER / DEM / NEG. It is standard finite-state / automata logic,
not a model of ChatGPT internals and not a fundamental GTRCM micro-law.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, asdict
import hashlib
import json
from pathlib import Path
from typing import Iterable

ALPHABET = ("a", "b")


@dataclass(frozen=True)
class Machine:
    output: tuple[int, ...]
    trans: dict[str, tuple[int, ...]]

    def run_state(self, state: int, word: str) -> int:
        for letter in word:
            state = self.trans[letter][state]
        return state

    def response(self, state: int, word: str) -> int:
        return self.output[self.run_state(state, word)]


@dataclass(frozen=True)
class Pair:
    left: int
    right: int
    label: str


@dataclass(frozen=True)
class InstrumentDescriptor:
    name: str
    expansion: str
    primitive_alphabet: tuple[str, ...]
    primitive_contacts: int
    high_level_calls: int
    training_pair: str
    training_split: bool
    holdout_pair: str
    holdout_split: bool
    provenance_sha256: str
    classification: str


class CoreLab:
    """Minimal Core-like authority boundary for the experiment."""

    def __init__(self) -> None:
        self.compiled: dict[str, InstrumentDescriptor] = {}
        self.journal: list[dict] = []

    def skin_offer_install(self, descriptor: InstrumentDescriptor) -> bool:
        """External proposal is recorded but has no mutation authority."""
        before = dict(self.compiled)
        self.journal.append(
            {
                "event": "SKIN_OFFER",
                "instrument": descriptor.name,
                "effect": "NO_CORE_MUTATION",
            }
        )
        assert self.compiled == before
        return False

    def core_consider(self, descriptor: InstrumentDescriptor) -> bool:
        """Core admits only a source-preserving, holdout-surviving composition."""
        accepted = (
            descriptor.training_split
            and descriptor.holdout_split
            and descriptor.primitive_contacts == len(descriptor.expansion)
            and descriptor.high_level_calls == 1
            and descriptor.classification == "COMPILED_COMPOSITE"
        )
        self.journal.append(
            {
                "event": "CORE_CONSIDER",
                "instrument": descriptor.name,
                "accepted": accepted,
                "holdout_split": descriptor.holdout_split,
                "primitive_contacts": descriptor.primitive_contacts,
            }
        )
        if accepted:
            self.compiled[descriptor.name] = descriptor
        return accepted

    def invoke(
        self, machine: Machine, name: str, state: int
    ) -> tuple[int, int, int]:
        """Return (response, high-level call cost, primitive physical contacts)."""
        descriptor = self.compiled[name]
        response = machine.response(state, descriptor.expansion)
        return response, 1, descriptor.primitive_contacts


def shortest_distinguishing_word(
    machine: Machine,
    pair: Pair,
    alphabet: Iterable[str],
) -> str | None:
    """Exact BFS in product state space; does not inspect hidden state labels."""
    alphabet = tuple(alphabet)
    queue = deque([(pair.left, pair.right, "")])
    seen = {(pair.left, pair.right)}

    while queue:
        left, right, word = queue.popleft()
        if machine.output[left] != machine.output[right]:
            return word

        for action in alphabet:
            nxt = (
                machine.trans[action][left],
                machine.trans[action][right],
            )
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt[0], nxt[1], word + action))

    return None


def deep_pair_machine(k: int, holdout_mode: str) -> tuple[Machine, Pair, Pair]:
    """Build two independent hidden pairs.

    Training pair:
        shortest witness = a^k b.

    Holdout pair:
        aligned -> also a^k b
        flipped -> shortest witness = b^k a

    Holdout states are never queried by the discovery function.
    """
    if holdout_mode not in {"aligned", "flipped"}:
        raise ValueError("holdout_mode must be aligned or flipped")

    # group(0=train,1=holdout), latent z(0/1), phase(0..k)
    chain_states = 2 * 2 * (k + 1)
    sink0 = chain_states
    sink1 = chain_states + 1
    n = chain_states + 2

    output = [0] * n
    output[sink1] = 1

    a = list(range(n))
    b = list(range(n))

    def idx(group: int, z: int, phase: int) -> int:
        return (group * 2 + z) * (k + 1) + phase

    for group in (0, 1):
        for z in (0, 1):
            for phase in range(k + 1):
                s = idx(group, z, phase)

                if group == 0 or holdout_mode == "aligned":
                    # a advances, b reveals only at terminal phase.
                    a[s] = idx(group, z, min(k, phase + 1))
                    b[s] = sink1 if (z == 1 and phase == k) else sink0
                else:
                    # Semantic reversal: b advances, a reveals.
                    b[s] = idx(group, z, min(k, phase + 1))
                    a[s] = sink1 if (z == 1 and phase == k) else sink0

    for sink in (sink0, sink1):
        a[sink] = sink
        b[sink] = sink

    machine = Machine(tuple(output), {"a": tuple(a), "b": tuple(b)})
    train = Pair(idx(0, 0, 0), idx(0, 1, 0), "train")
    holdout = Pair(idx(1, 0, 0), idx(1, 1, 0), "frozen_holdout")
    return machine, train, holdout


def sealed_machine() -> tuple[Machine, Pair]:
    """Old a,b closure can never expose the hidden difference; c can."""
    output = (0, 0, 0, 1)
    a = (0, 1, 2, 3)
    b = (0, 1, 2, 3)
    c = (2, 3, 2, 3)
    return Machine(output, {"a": a, "b": b, "c": c}), Pair(0, 1, "sealed")


def split(machine: Machine, pair: Pair, word: str) -> bool:
    return machine.response(pair.left, word) != machine.response(pair.right, word)


def descriptor_for(
    machine: Machine,
    train: Pair,
    holdout: Pair,
    word: str,
    name: str,
) -> InstrumentDescriptor:
    payload = {
        "name": name,
        "expansion": word,
        "alphabet": ALPHABET,
        "training_pair": train.label,
        "holdout_pair": holdout.label,
        "training_responses": [
            machine.response(train.left, word),
            machine.response(train.right, word),
        ],
        "holdout_responses": [
            machine.response(holdout.left, word),
            machine.response(holdout.right, word),
        ],
    }
    provenance = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()

    return InstrumentDescriptor(
        name=name,
        expansion=word,
        primitive_alphabet=ALPHABET,
        primitive_contacts=len(word),
        high_level_calls=1,
        training_pair=train.label,
        training_split=split(machine, train, word),
        holdout_pair=holdout.label,
        holdout_split=split(machine, holdout, word),
        provenance_sha256=provenance,
        classification="COMPILED_COMPOSITE",
    )


def run_case(k: int, holdout_mode: str) -> dict:
    machine, train, holdout = deep_pair_machine(k, holdout_mode)

    # DISCOVERY PHASE: only the training pair is passed to the learner.
    word = shortest_distinguishing_word(machine, train, ALPHABET)
    assert word == "a" * k + "b"

    descriptor = descriptor_for(
        machine,
        train,
        holdout,
        word,
        name=f"derived_{holdout_mode}_{k}",
    )

    core = CoreLab()

    # Negative authority control: Skin cannot install even a valid descriptor.
    skin_changed_core = core.skin_offer_install(descriptor)
    assert skin_changed_core is False
    assert not core.compiled

    # Core evaluates frozen holdout.
    accepted = core.core_consider(descriptor)

    if holdout_mode == "aligned":
        assert descriptor.holdout_split
        assert accepted
        assert descriptor.name in core.compiled

        l_resp, hi_cost, physical_cost = core.invoke(
            machine, descriptor.name, holdout.left
        )
        r_resp, hi_cost_r, physical_cost_r = core.invoke(
            machine, descriptor.name, holdout.right
        )
        assert l_resp != r_resp
        assert hi_cost == hi_cost_r == 1
        assert physical_cost == physical_cost_r == len(word)
    else:
        assert not descriptor.holdout_split
        assert not accepted
        assert descriptor.name not in core.compiled

    return {
        "holdout_mode": holdout_mode,
        "discovered_word": word,
        "primitive_contacts": len(word),
        "compiled_high_level_calls": 1,
        "holdout_split": descriptor.holdout_split,
        "core_accepted": accepted,
        "skin_direct_install": False,
        "provenance_sha256": descriptor.provenance_sha256,
        "journal": core.journal,
    }


def verify() -> dict:
    aligned = run_case(k=5, holdout_mode="aligned")
    flipped = run_case(k=5, holdout_mode="flipped")

    # Physical-access expansion control.
    sealed, pair = sealed_machine()
    old_witness = shortest_distinguishing_word(sealed, pair, ("a", "b"))
    new_witness = shortest_distinguishing_word(sealed, pair, ("a", "b", "c"))

    assert old_witness is None
    assert new_witness == "c"

    result = {
        "status": "PASS",
        "aligned_holdout": aligned,
        "semantic_shift_negative_control": flipped,
        "sealed_access_control": {
            "old_alphabet": ["a", "b"],
            "old_witness": old_witness,
            "expanded_alphabet": ["a", "b", "c"],
            "new_witness": new_witness,
            "classification": "PHYSICAL_ACCESS_EXPANSION",
        },
        "claims": [
            "Core can discover a useful composite probe without a catalogue of long probes.",
            "Compilation reduces high-level control depth but preserves primitive contact cost.",
            "A frozen holdout can reject a historically useful probe after semantics change.",
            "Skin-like proposal authority is distinct from Core admission authority.",
            "A new physical channel can refine equivalence beyond every composition of the old alphabet.",
        ],
        "not_claimed": [
            "new fundamental physical channel generated from nothing",
            "autonomous discovery of arbitrary sensor hardware",
            "phenomenal curiosity",
            "GTRCM microevent law",
        ],
    }
    return result


def main() -> None:
    result = verify()
    print(json.dumps(result, indent=2, sort_keys=True))

    out = Path(__file__).with_name("result.json")
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"WROTE {out}")


if __name__ == "__main__":
    main()