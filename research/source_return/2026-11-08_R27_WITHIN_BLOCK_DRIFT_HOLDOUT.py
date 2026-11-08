#!/usr/bin/env python3
"""Independent R27 holdout: hidden within-block drift under balanced interventions.
2026-11-08. Isolated SQLite only; no UI, network, production Core or shared state.
"""
from __future__ import annotations
import itertools
import importlib.util
import json
import sys
import tempfile
from collections import Counter
from pathlib import Path
from unittest.mock import patch

BASE = Path("/home/olliver/GTRCM-newborn-bootstrap/core-questions")
sys.path[:0] = [str(BASE), str(BASE / "r27_local_play")]
prior = Path(__file__).with_name("2026-11-08_R27_BLOCK_PAIRED_INTERVENTION.py")
if not prior.is_file():
    prior = Path("/tmp/eik_r27_block_intervention_20261108.py")
spec = importlib.util.spec_from_file_location("r27_prior", prior)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
RandomizedFork = mod.RandomizedFork
from nursery_affordances import AffordanceSkin
from r27_core_candidate import SITES, sha, confirm_core_action, confirm_core_receipt

N = 6
FIRST_LIGHT = (("light", 0., 2.), ("sound", 2., 3.), ("chat", 3., 4.))
CAUSAL = (("light", 0., 1.), ("sound", 1., 2.), ("chat", 2., 3.))
SECOND_SOUND = (("sound", 0., 2.), ("light", 2., 3.), ("chat", 3., 4.))
assert len(SITES) == 2

def trial(order, world):
    with tempfile.TemporaryDirectory(prefix="eik_r27_drift_") as d:
        cp, sp = Path(d) / "core.db", Path(d) / "skin.db"
        core, skin = RandomizedFork(cp), AffordanceSkin(sp, enabled=("light", "sound"))
        rows = []
        try:
            for block, pair in enumerate(order):
                for slot, motor in enumerate(pair):
                    region = (FIRST_LIGHT if slot == 0 else SECOND_SOUND) if world == "drift_null" else CAUSAL
                    with patch.object(AffordanceSkin, "CONTACT_REGIONS", region):
                        actual_hash = sha(AffordanceSkin.CONTACT_REGIONS)
                        action = core.next_probe(motor)
                        assert confirm_core_action(cp, action)
                        effect = skin.touch(action, lambda a: confirm_core_action(cp, a))
                        receipt = core.observe(action["event_id"], effect, sp)
                        assert confirm_core_receipt(cp, receipt)
                        assert skin.acknowledge_local(action["event_id"], receipt,
                            lambda r: confirm_core_receipt(cp, r)) == "acknowledged"
                    rows.append((block, slot, motor, effect["type"], actual_hash, skin.LAYOUT_REV))
            assert len(core.events()) == 12 and not core.pending()
            assert skin.db.execute("SELECT COUNT(*) FROM touches WHERE local_receipt_sha IS NOT NULL").fetchone()[0] == 12
            by_block = [[r for r in rows if r[0] == b] for b in range(N)]
            contrasts = []
            detected_drift = []
            for pair in by_block:
                m = {r[2]: r[3] for r in pair}
                contrasts.append(int(m[SITES[0]] == "simulated_light_state") -
                                 int(m[SITES[1]] == "simulated_light_state"))
                detected_drift.append(pair[0][4] != pair[1][4])
                assert pair[0][5] == pair[1][5], "reported revision changed"
            return {
                "ready": core.ready_for_play(),
                "contrast": sum(contrasts) / N,
                "detected_drift_blocks": sum(detected_drift),
                "p_light": core.predict("simulated_light_state")["probs_by_motor"],
                "receipts": 12,
            }
        finally:
            skin.close()
            core.close()

def main():
    orders = list(itertools.product((SITES, SITES[::-1]), repeat=N))
    null = [trial(o, "drift_null") for o in orders]
    positive = [trial(o, "causal") for o in orders]
    assert all(r["receipts"] == 12 and r["detected_drift_blocks"] == N for r in null)
    assert all(r["receipts"] == 12 and r["detected_drift_blocks"] == 0 and r["ready"] for r in positive)
    assert all(r["contrast"] == 1 for r in positive)
    false_ready = sum(r["ready"] for r in null)
    assert false_ready > 0, "holdout failed to produce any false-ready Core"
    summary = {
        "world": "slot-driven null; motor has zero effect on slot outcome",
        "schedules_enumerated": len(orders),
        "contacts_per_schedule": 12,
        "verified_receipts_total_each_world": len(orders) * 12,
        "null_ready_count": false_ready,
        "null_ready_fraction": false_ready / len(orders),
        "null_contrast_distribution": dict(sorted(Counter(str(r["contrast"]) for r in null).items())),
        "null_within_block_true_layout_drift_detected": sum(r["detected_drift_blocks"] == N for r in null),
        "null_constant_reported_layout_revision": True,
        "causal_ready_count": sum(r["ready"] for r in positive),
        "causal_true_layout_drift_detected": sum(r["detected_drift_blocks"] > 0 for r in positive),
        "example_false_ready_order": [list(p) for o, r in zip(orders, null) if r["ready"] for p in o][:N],
        "passed": True
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
if __name__ == "__main__":
    main()
