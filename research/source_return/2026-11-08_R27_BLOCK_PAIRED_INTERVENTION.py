#!/usr/bin/env python3
"""R27 independent block-paired intervention, 2026-11-08.
An isolated experimental fork randomizes Core-authored motor actions.
No live UI, network, hardware, production Core, or shared DB is used.
"""
from __future__ import annotations
import hashlib
import json
import random
import sqlite3
import sys
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

BASE = Path("/home/olliver/GTRCM-newborn-bootstrap/core-questions")
sys.path[:0] = [str(BASE), str(BASE / "r27_local_play")]
from nursery_affordances import AffordanceSkin
from r27_core_candidate import (CoreCandidate, Refused, SITES, canonical, sha,
    confirm_core_action, confirm_core_receipt)

N_BLOCKS = 6
SEED = 20261108
A = (("light", 0., 1.), ("sound", 1., 2.), ("chat", 2., 3.))

def schedule():
    rng = random.Random(SEED)
    return [tuple(rng.sample(SITES, 2)) for _ in range(N_BLOCKS)]

class RandomizedFork(CoreCandidate):
    def next_probe(self, x):
        if self.pending() or len(self.events()) >= 12 or x not in SITES:
            raise Refused("invalid experimental Core probe")
        n = len(self.events()) + 1
        event = {
            "event_id": f"CORE-R27R-{n:04d}",
            "source": "r27_randomized_experimental_fork",
            "action": "reach", "motor": {"x": x, "y": 0.5},
            "sequence": n, "mode": "block_paired_randomized_probe",
        }
        with self.con:
            self.con.execute(
                "INSERT INTO actions(id,action_json,action_sha,created) VALUES(?,?,?,?)",
                (event["event_id"], canonical(event), sha(event), time.time()))
            self.con.execute("INSERT INTO log(event,detail) VALUES(?,?)",
                ("Core_authored_randomized_reach", canonical({"id": event["event_id"],
                                                                "action_hash": sha(event)})))
        return event

def layout(world, block):
    if world == "causal":
        return A
    effect = "light" if block % 2 == 0 else "sound"
    other = "sound" if effect == "light" else "light"
    return ((effect, 0., 2.), (other, 2., 3.), ("chat", 3., 4.))

def run(world, order):
    with tempfile.TemporaryDirectory(prefix="eik_r27_intervention_") as d:
        core_path, skin_path = Path(d)/"core.sqlite3", Path(d)/"skin.sqlite3"
        core = RandomizedFork(core_path)
        skin = AffordanceSkin(skin_path, enabled=("light", "sound"))
        rows = []
        try:
            for block, pair in enumerate(order):
                region = layout(world, block)
                layout_hash = sha(region)
                for x in pair:
                    with patch.object(AffordanceSkin, "CONTACT_REGIONS", region):
                        assert sha(AffordanceSkin.CONTACT_REGIONS) == layout_hash
                        action = core.next_probe(x)
                        assert confirm_core_action(core_path, action)
                        effect = skin.touch(action, lambda a: confirm_core_action(core_path, a))
                        receipt = core.observe(action["event_id"], effect, skin_path)
                        assert confirm_core_receipt(core_path, receipt)
                        assert skin.acknowledge_local(action["event_id"], receipt,
                            lambda r: confirm_core_receipt(core_path, r)) == "acknowledged"
                        assert sha(AffordanceSkin.CONTACT_REGIONS) == layout_hash
                    rows.append({"block": block, "motor": x, "effect": effect["type"],
                                 "layout_hash": layout_hash, "event": action["event_id"]})
            paired = []
            for block in range(N_BLOCKS):
                pair_rows = [r for r in rows if r["block"] == block]
                assert sorted(r["motor"] for r in pair_rows) == sorted(SITES)
                assert len({r["layout_hash"] for r in pair_rows}) == 1
                by_motor = {r["motor"]: r["effect"] for r in pair_rows}
                paired.append(int(by_motor[0.5] == "simulated_light_state")
                              - int(by_motor[1.5] == "simulated_light_state"))
            assert len(core.events()) == 12
            assert not core.pending()
            assert skin.db.execute("SELECT COUNT(*) FROM touches WHERE local_receipt_sha IS NOT NULL").fetchone()[0] == 12
            return {"world": world, "order": order, "paired_light_contrasts": paired,
                    "mean_contrast": sum(paired)/len(paired),
                    "readiness": core.ready_for_play(),
                    "light_predictions": core.predict("simulated_light_state")["probs_by_motor"],
                    "layout_hashes": [rows[2*b]["layout_hash"] for b in range(N_BLOCKS)],
                    "all_12_receipts": True}
        finally:
            skin.close()
            core.close()

def main():
    order = schedule()
    assert len({pair for pair in order}) == 2, "both random orders must occur"
    a, b = run("causal", order), run("time_yoked_block_null", order)
    assert a["paired_light_contrasts"] == [1]*N_BLOCKS
    assert b["paired_light_contrasts"] == [0]*N_BLOCKS
    assert a["mean_contrast"] == 1 and b["mean_contrast"] == 0
    assert len(set(a["layout_hashes"])) == 1
    assert len(set(b["layout_hashes"])) == 2
    print(json.dumps({"seed": SEED, "n_blocks": N_BLOCKS,
                      "core_variant": "isolated_randomized_experimental_fork",
                      "worlds": [a,b], "passed": True}, indent=2, ensure_ascii=False))
if __name__ == "__main__":
    main()
