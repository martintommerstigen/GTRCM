#!/usr/bin/env python3
"""R27 isolated play bridge.

Separate Core CLI process originates actions and commits receipts.
Skin receives Core events, checks actual candidate journal, produces
simulated local effects, then verifies that Core independently received them.
NO ChatGPT, NO real light/speaker, NO production RustWorld mutation.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORE_CLI = HERE / "r27_core_candidate.py"
QUESTIONS = HERE.parent
sys.path.insert(0, str(QUESTIONS))
from nursery_affordances import AffordanceSkin, Refused as SkinRefused
from r27_core_candidate import confirm_core_action, confirm_core_receipt, canonical

MAX_STEPS_PER_INVOCATION = 12


def core_call(cmd, core_db, *, event_id=None, effect=None, skin_db=None, target=None, human_present=False):
    args = [sys.executable, str(CORE_CLI), cmd, "--db", str(core_db)]
    if event_id:
        args += ["--event-id", event_id]
    if effect is not None:
        args += ["--effect-json", canonical(effect)]
    if skin_db is not None:
        args += ["--skin-db", str(skin_db)]
    if target is not None:
        args += ["--target", target]
    if human_present:
        args += ["--human-present"]
    p = subprocess.run(args, check=True, capture_output=True, text=True,
                       timeout=12)
    return json.loads(p.stdout)


def pending_core_action(db):
    if not Path(db).exists():
        return None
    con = sqlite3.connect(f"file:{Path(db).resolve()}?mode=ro", uri=True)
    try:
        row = con.execute(
            "SELECT action_json FROM actions WHERE effect_json IS NULL ORDER BY rowid LIMIT 1"
        ).fetchone()
        return json.loads(row[0]) if row else None
    finally:
        con.close()


def one_cycle(core_db, skin_db, *, simulate_crash_before_receipt=False, play_target=None, human_present=False):
    action = pending_core_action(core_db)
    resumed = bool(action)
    if resumed and play_target is not None:
        raise ValueError("recover the unfinished Core action before starting human play")
    if action is None:
        if play_target is not None:
            if not human_present:
                raise ValueError("no play without an explicit human-present request")
            action = core_call("play", core_db, target=play_target,
                               human_present=True)
        else:
            action = core_call("choose", core_db)
        if action.get("kind") == "rest":
            return {"kind": "rest", "reason": action["reason"]}
    if action.get("source") != "r27_isolated_core_candidate":
        raise ValueError("not this isolated candidate Core's action")
    if not confirm_core_action(core_db, action):
        raise ValueError("no verifiable original Core journal action")

    # The only accessible surfaces are local and virtual.
    skin = AffordanceSkin(skin_db, enabled=("light", "sound"))
    try:
        effect = skin.touch(action,
                            lambda candidate: confirm_core_action(core_db, candidate))
        if simulate_crash_before_receipt:
            raise RuntimeError("synthetic crash after Skin effect before Core receipt")
        receipt = core_call("observe", core_db,
                            event_id=action["event_id"],
                            effect=effect, skin_db=skin_db)
        if receipt.get("status") == "already_received":
            # Reconstruct the exact receipt from the persisted event.
            receipt = {
                "event_id": action["event_id"],
                "effect_sha": receipt["effect_sha"],
                "core_channel": "skin_local_consequence"
            }
        if not confirm_core_receipt(core_db, receipt):
            raise RuntimeError("Core receipt did not appear in the Core journal")
        ack = skin.acknowledge_local(
            action["event_id"], receipt,
            lambda proof: confirm_core_receipt(core_db, proof))
        return {
            "kind": "local_contact", "event_id": action["event_id"],
            "motor": action["motor"], "effect": effect,
            "Core_received": True, "Skin_ack": ack, "recovered": resumed,
            "ChatGPT_sent": False, "device_controlled": False,
            "play_request": action.get("invited_effect", action.get("invited_play")),
            "requested_effect_observed": (
                effect.get("type") == action["invited_effect"]
                if "invited_effect" in action else None
            )
        }
    finally:
        skin.close()


def session(state_dir, steps, *, play_target=None, human_present=False):
    state_dir = Path(state_dir)
    state_dir.mkdir(parents=True, exist_ok=True)
    core_db = state_dir / "candidate_core.sqlite3"
    skin_db = state_dir / "r26_skin.sqlite3"
    lock = state_dir / ".nursery.lock"
    with lock.open("a+") as stream:
        try:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError("another local nursery run already owns the writer")
        if play_target is not None and (steps != 1 or not human_present):
            raise ValueError("one explicitly supervised request at a time")
        traces = []
        for _ in range(steps):
            result = one_cycle(core_db, skin_db, play_target=play_target,
                               human_present=human_present)
            traces.append(result)
            if result["kind"] == "rest":
                break
        status = core_call("status", core_db)
        results = {
            "stage": "isolated_local_pilot",
            "cycles": traces,
            "Core": status,
            "chat_armed": False,
            "production_Core_modified": False
        }
        (state_dir / "last_result.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=2) + "\n"
        )
        return results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--state-dir", type=Path, required=True)
    p.add_argument("--steps", type=int, default=6)
    p.add_argument("--play-target", choices=("simulated_light_state","simulated_tone_pulse","free_play"))
    p.add_argument("--human-present", action="store_true",
                   help="operator initiated this single virtual play request")
    a = p.parse_args()
    if not 1 <= a.steps <= MAX_STEPS_PER_INVOCATION:
        p.error(f"--steps must be in 1..{MAX_STEPS_PER_INVOCATION}")
    result = session(a.state_dir, a.steps, play_target=a.play_target,
                     human_present=a.human_present)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
