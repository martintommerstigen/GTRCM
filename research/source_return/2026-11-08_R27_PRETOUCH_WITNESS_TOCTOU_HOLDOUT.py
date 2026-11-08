#!/usr/bin/env python3
"""Eik source-return holdout, 2026-11-08: event-bound signed PRE-touch
layout evidence is not atomic evidence of layout AT touch.
Isolated R27 fork + Skin; no live contacts, shared DB, or UI.
"""
from __future__ import annotations
import hashlib
import hmac
import importlib.util
import itertools
import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

BASE = Path("/home/olliver/GTRCM-newborn-bootstrap/core-questions")
sys.path[:0] = [str(BASE), str(BASE / "r27_local_play")]
prior = Path(__file__).with_name("2026-11-08_R27_BLOCK_PAIRED_INTERVENTION.py")
if not prior.is_file():
    prior = Path("/tmp/eik_r27_block_intervention_20261108.py")
if not prior.is_file():
    raise FileNotFoundError("requires previous block intervention source in same directory")
spec = importlib.util.spec_from_file_location("r27_prior", prior)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)
RandomizedFork = mod.RandomizedFork
from nursery_affordances import AffordanceSkin
from r27_core_candidate import SITES, sha, canonical, confirm_core_action, confirm_core_receipt

KEY = b"toy-isolated-pre-touch-attestation-key"
N = 6
FIRST_LIGHT = (("light", 0., 2.), ("sound", 2., 3.), ("chat", 3., 4.))
SECOND_SOUND = (("sound", 0., 2.), ("light", 2., 3.), ("chat", 3., 4.))
CAUSAL = (("light", 0., 1.), ("sound", 1., 2.), ("chat", 2., 3.))

def sign(action, region, block, slot):
    payload = {"event_id": action["event_id"], "action_sha": sha(action),
               "layout_sha": sha(region), "block": block, "slot": slot,
               "stage": "pre_touch"}
    mac = hmac.new(KEY, canonical(payload).encode("utf-8"), hashlib.sha256).hexdigest()
    return {"payload": payload, "mac": mac}

def verify(witness, action, block, slot):
    if not isinstance(witness, dict) or "payload" not in witness or "mac" not in witness:
        return False
    p = witness["payload"]
    if p.get("event_id") != action.get("event_id") or p.get("action_sha") != sha(action):
        return False
    if p.get("block") != block or p.get("slot") != slot or p.get("stage") != "pre_touch":
        return False
    expected = hmac.new(KEY, canonical(p).encode("utf-8"), hashlib.sha256).hexdigest()
    return hmac.compare_digest(str(witness["mac"]), expected)

def trial(order, world, atomic_gate=False):
    with tempfile.TemporaryDirectory(prefix="eik_r27_witness_") as td:
        cp, sp = Path(td)/"core.db", Path(td)/"skin.db"
        core = RandomizedFork(cp)
        skin = AffordanceSkin(sp, enabled=("light", "sound"))
        actual_mismatches = 0
        rejected = 0
        receipts = 0
        controls = {}
        try:
            for block, pair in enumerate(order):
                snapshot = CAUSAL if world == "causal" else FIRST_LIGHT
                for slot, motor in enumerate(pair):
                    actual = CAUSAL if world == "causal" else (FIRST_LIGHT if slot == 0 else SECOND_SOUND)
                    action = core.next_probe(motor)
                    assert confirm_core_action(cp, action)
                    witness = sign(action, snapshot, block, slot)
                    assert verify(witness, action, block, slot)
                    if block == 0 and slot == 0:
                        altered = dict(action)
                        altered["event_id"] = "CORE-R27R-OTHER"
                        corrupt = {"payload": dict(witness["payload"]), "mac": witness["mac"]}
                        corrupt["payload"]["layout_sha"] = "0" * 64
                        controls = {"wrong_event_rejected": not verify(witness, altered, block, slot),
                                    "wrong_slot_rejected": not verify(witness, action, block, slot + 1),
                                    "tampered_hash_rejected": not verify(corrupt, action, block, slot),
                                    "missing_witness_rejected": not verify(None, action, block, slot)}
                        assert all(controls.values())
                    # Signed PRE-touch snapshot is valid, but may no longer describe Skin.
                    mismatch = witness["payload"]["layout_sha"] != sha(actual)
                    actual_mismatches += int(mismatch)
                    if atomic_gate and mismatch:
                        rejected += 1
                        # Gate stops the effect BEFORE Skin.touch; no false attribution.
                        return {"ready": core.ready_for_play(), "receipts": receipts,
                                "rejected_before_touch": rejected,
                                "actual_layout_mismatches": actual_mismatches,
                                "controls": controls}
                    with patch.object(AffordanceSkin, "CONTACT_REGIONS", actual):
                        effect = skin.touch(action, lambda a: confirm_core_action(cp, a))
                        receipt = core.observe(action["event_id"], effect, sp)
                        assert confirm_core_receipt(cp, receipt)
                        assert skin.acknowledge_local(action["event_id"], receipt,
                            lambda r: confirm_core_receipt(cp, r)) == "acknowledged"
                    receipts += 1
            assert receipts == 12 and not core.pending()
            return {"ready": core.ready_for_play(), "receipts": receipts,
                    "rejected_before_touch": rejected,
                    "actual_layout_mismatches": actual_mismatches,
                    "controls": controls}
        finally:
            skin.close()
            core.close()

def main():
    orders = list(itertools.product((SITES, SITES[::-1]), repeat=N))
    signed_null = [trial(o, "slot_null") for o in orders]
    signed_causal = [trial(o, "causal") for o in orders]
    atomic_null = [trial(o, "slot_null", atomic_gate=True) for o in orders]
    atomic_causal = [trial(o, "causal", atomic_gate=True) for o in orders]
    assert len(orders) == 64
    assert all(x["receipts"] == 12 and x["actual_layout_mismatches"] == 6 for x in signed_null)
    assert all(x["receipts"] == 12 and x["actual_layout_mismatches"] == 0 for x in signed_causal)
    assert sum(x["ready"] for x in signed_null) == 8
    assert all(x["ready"] for x in signed_causal)
    assert all(x["rejected_before_touch"] == 1 and x["receipts"] == 1 and not x["ready"] for x in atomic_null)
    assert all(x["receipts"] == 12 and x["ready"] for x in atomic_causal)
    assert all(all(x["controls"].values()) for x in signed_null + signed_causal)
    print(json.dumps({
        "question": "Does valid event/action-bound signed pre-touch evidence guarantee layout at effect time?",
        "schedules": len(orders), "contacts_per_complete_trial": 12,
        "signed_pre_touch_null_false_ready": sum(x["ready"] for x in signed_null),
        "signed_pre_touch_null_completed": sum(x["receipts"] == 12 for x in signed_null),
        "signed_pre_touch_null_actual_mismatches_per_trial": 6,
        "signed_pre_touch_causal_ready": sum(x["ready"] for x in signed_causal),
        "atomic_local_gate_null_refusals": sum(x["rejected_before_touch"] for x in atomic_null),
        "atomic_local_gate_null_completed": sum(x["receipts"] == 12 for x in atomic_null),
        "atomic_local_gate_causal_completed": sum(x["receipts"] == 12 for x in atomic_causal),
        "negative_controls": signed_null[0]["controls"],
        "limitations": "HMAC key, snapshot, and actual layout all controlled by isolated test harness; no independent physical witness; gate is experimental, not production Core.",
        "passed": True}, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
