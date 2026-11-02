#!/usr/bin/env python3
"""Falkor R67: restricted, source-labelled, correction-based learning DEM.

It sees only arriving symbols. It does not know the world generator, the
future, or an answer key. Four assumed finite-context hypotheses compete
based on next-observation surprise. New observed contexts are retained.
It has NO network, Core journal, verified sensor, actuator, or GPT weights.
Source labels are claims, not physical attestation. REP/DEM only.
"""
import hashlib
import json
import math
import random
from collections import defaultdict

MAX_DEPTH = 3
DECAY = 0.97
LOSS_DECAY = 0.94
PRIOR = 0.5

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))

class Learner:
    def __init__(self, world):
        if not world:
            raise ValueError("world required")
        self.world = world
        self.streams = {}
        self.journal = []
        self.head = "0" * 64
        self.revisions = 0

    def _state(self, name):
        if name not in self.streams:
            self.streams[name] = {
                "seq": -1, "history": [], "symbols": set(),
                "tables": [defaultdict(dict) for _ in range(MAX_DEPTH + 1)],
                "loss": [0.0] * (MAX_DEPTH + 1), "winner": None,
            }
        return self.streams[name]

    def weights(self, state):
        lo = min(state["loss"])
        values = [math.exp(-0.3 * (x - lo)) for x in state["loss"]]
        return [x / sum(values) for x in values]

    def probability(self, state, depth, symbol):
        ctx = tuple(state["history"][-depth:]) if depth else ()
        cell = state["tables"][depth].get(ctx, {})
        return (cell.get(symbol, 0.0) + PRIOR) / (
            sum(cell.values()) + PRIOR * (len(state["symbols"]) + 1))

    def forecast(self, stream):
        state = self.streams.get(stream)
        if not state or not state["symbols"]:
            return None
        weights = self.weights(state)
        options = sorted(state["symbols"])
        return max(options, key=lambda symbol: (
            sum(weights[d] * self.probability(state, d, symbol)
                for d in range(MAX_DEPTH + 1)), symbol))

    def observe(self, stream, seq, symbol, origin, world):
        if world != self.world:
            raise ValueError("wrong world: no cross-lineage adoption")
        if not all(isinstance(s, str) and 0 < len(s) < 80
                   for s in (stream, symbol, origin)):
            raise ValueError("invalid event field")
        if type(seq) is not int or seq < 0:
            raise ValueError("invalid sequence")
        if stream not in self.streams and seq != 0:
            raise ValueError("invalid initial sequence")
        if stream in self.streams and seq != self.streams[stream]["seq"] + 1:
            raise ValueError("duplicate, skipped or reordered observation")
        state = self._state(stream)
        old = self.forecast(stream)
        probabilities = [self.probability(state, d, symbol)
                         for d in range(MAX_DEPTH + 1)]
        weights = self.weights(state)
        surprise = -math.log(sum(w * p for w, p in zip(weights, probabilities)))
        state["loss"] = [
            LOSS_DECAY * l - math.log(p)
            for l, p in zip(state["loss"], probabilities)]
        winner = min(range(MAX_DEPTH + 1), key=lambda d: state["loss"][d])
        if state["winner"] is not None and state["winner"] != winner:
            self.revisions += 1
        state["winner"] = winner
        for depth, table in enumerate(state["tables"]):
            for ctx in list(table):
                for key in list(table[ctx]):
                    table[ctx][key] *= DECAY
                    if table[ctx][key] < 1e-7:
                        del table[ctx][key]
                if not table[ctx]:
                    del table[ctx]
            ctx = tuple(state["history"][-depth:]) if depth else ()
            cell = table[ctx]
            cell[symbol] = cell.get(symbol, 0.0) + 1.0
        state["history"] = (state["history"] + [symbol])[-MAX_DEPTH:]
        state["symbols"].add(symbol)
        state["seq"] = seq
        event = {
            "world": world, "stream": stream, "seq": seq,
            "origin_claim": origin, "observed": symbol,
            "prediction_before": old,
            "surprise_nats": round(surprise, 8), "preferred_depth": winner,
            "prev_sha256": self.head,
        }
        self.head = hashlib.sha256(canonical(event).encode()).hexdigest()
        self.journal.append(event)
        return event

    def audit(self):
        return {
            "schema": "FALKOR_R67_DEM_V1", "world": self.world,
            "head": self.head, "revisions": self.revisions,
            "events": self.journal,
        }

    @classmethod
    def replay(cls, document):
        if document.get("schema") != "FALKOR_R67_DEM_V1":
            raise ValueError("unexpected audit schema")
        obj = cls(document["world"])
        for old in document["events"]:
            new = obj.observe(old["stream"], old["seq"], old["observed"],
                              old["origin_claim"], old["world"])
            if new != old:
                raise ValueError("tampered or nonreplayable history")
        if obj.head != document["head"] or obj.revisions != document["revisions"]:
            raise ValueError("audit summary mismatch")
        return obj

def test_sequence(core, stream, values, start=0):
    errors = 0
    for i, value in enumerate(values):
        guess = core.forecast(stream)
        if guess is not None and guess != value:
            errors += 1
        core.observe(stream, start + i, value, "synthetic_test_only", core.world)
    return errors

def experiment():
    first = ["a", "b", "b", "a"] * 100
    changed = ["a", "b"] * 100
    # A separate, deterministically generated random-symbol control.
    rng = random.Random(2602)
    noise = [rng.choice(["red", "blue"]) for _ in range(240)]
    core = Learner("R67-ISOLATED-TEST")
    e1 = test_sequence(core, "sequence", first)
    w_before = core.weights(core.streams["sequence"])
    e2 = test_sequence(core, "sequence", changed, len(first))
    w_after = core.weights(core.streams["sequence"])
    control = Learner("R67-ISOLATED-TEST")
    en = test_sequence(control, "noise", noise)
    assert core.revisions > 0
    assert e1 < len(first) * 0.3 and e2 < len(changed) * 0.3
    assert Learner.replay(core.audit()).head == core.head
    assert w_before != w_after
    # Source/recipient mismatch, replay, and tampered history are rejected.
    before = len(core.journal)
    for bad in [
        ("sequence", len(first) + len(changed), "a", "X", "wrong-world"),
        ("sequence", 0, "a", "X", core.world),
    ]:
        try:
            core.observe(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError("inadmissible event was accepted")
    assert len(core.journal) == before
    forged = json.loads(canonical(core.audit()))
    forged["events"][3]["observed"] = "forged"
    try:
        Learner.replay(forged)
    except ValueError:
        pass
    else:
        raise AssertionError("altered history was accepted")
    return {
        "world": core.world, "first_count": len(first),
        "first_errors": e1, "changed_count": len(changed),
        "changed_errors": e2, "random_count": len(noise),
        "random_errors": en, "revisions": core.revisions,
        "weights_before": [round(v, 6) for v in w_before],
        "weights_after": [round(v, 6) for v in w_after],
        "events": before, "sha256_head": core.head,
        "source": "synthetic_only", "no_external_oracle": True,
        "not_general_intelligence": True,
        "tests": "PASS",
    }

if __name__ == "__main__":
    print(json.dumps(experiment(), sort_keys=True, indent=2))
