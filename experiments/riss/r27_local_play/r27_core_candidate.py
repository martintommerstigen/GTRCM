#!/usr/bin/env python3
"""R27: isolated, journalled *candidate* Core for safe nursery experiments.

This is NOT the existing RustWorld Core or evidence that it has learned.
It originates its own motor action before Skin sees it, then accepts only a
consequence already committed by Skin to a separate SQLite journal.

It never drives ChatGPT, hardware, the network, or another person's files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import time
from collections import Counter, defaultdict
from pathlib import Path

SITES = (0.5, 1.5)   # motor coordinates, NOT named buttons or rewards
MAX_EXPLORATION_TOUCHES = 12
MAX_PLAY_TOUCHES = 4
MAX_TOUCHES = MAX_EXPLORATION_TOUCHES + MAX_PLAY_TOUCHES
HISTORY_WINDOW = 4
ORIGIN = "r27_isolated_core_candidate"


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def sha(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()


class Refused(ValueError):
    pass


def read_only(db_path):
    return sqlite3.connect(f"file:{Path(db_path).resolve()}?mode=ro", uri=True)


def confirm_core_action(db_path, action):
    """Read-only exact-journal witness for Skin. Not an unforgeable signature."""
    con = read_only(db_path)
    try:
        row = con.execute("SELECT action_json, action_sha FROM actions WHERE id=?",
                          (action.get("event_id"),)).fetchone()
        return bool(row and row[0] == canonical(action) and row[1] == sha(action))
    finally:
        con.close()


def confirm_core_receipt(db_path, receipt):
    con = read_only(db_path)
    try:
        row = con.execute("SELECT effect_sha, receipt_sha FROM actions WHERE id=?",
                          (receipt.get("event_id"),)).fetchone()
        return bool(row and row[0] == receipt.get("effect_sha") and
                    row[1] == sha(receipt))
    finally:
        con.close()


class CoreCandidate:
    """A simple *preprogrammed* uncertainty-based explorer with retained state."""

    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.con = sqlite3.connect(self.path, timeout=10)
        self.con.row_factory = sqlite3.Row
        self.con.execute("PRAGMA journal_mode=WAL")
        self.con.execute("PRAGMA synchronous=FULL")
        self.con.executescript("""
            CREATE TABLE IF NOT EXISTS actions (
              id TEXT PRIMARY KEY,
              action_json TEXT NOT NULL,
              action_sha TEXT NOT NULL,
              effect_json TEXT,
              effect_sha TEXT,
              receipt_sha TEXT,
              created REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS log (
              seq INTEGER PRIMARY KEY AUTOINCREMENT,
              event TEXT NOT NULL,
              detail TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS state (
              key TEXT PRIMARY KEY, value TEXT NOT NULL);
        """)
        with self.con:
            self.con.execute("INSERT OR IGNORE INTO state VALUES ('rest_logged','0')")

    def close(self):
        self.con.close()

    def events(self):
        return [dict(x) for x in self.con.execute("SELECT * FROM actions ORDER BY rowid")]

    def _observed_counts(self):
        totals = Counter()
        for a in self.events():
            if a["effect_json"]:
                action = json.loads(a["action_json"])
                effect = json.loads(a["effect_json"])
                totals[(float(action["motor"]["x"]), effect["type"])] += 1
        return totals

    def samples(self):
        return {x: sum(n for (coordinate, _), n in self._observed_counts().items()
                       if coordinate == x) for x in SITES}

    def pending(self):
        return self.con.execute(
            "SELECT id FROM actions WHERE effect_json IS NULL LIMIT 1"
        ).fetchone()

    def next_action(self, play_target=None):
        if self.pending():
            raise Refused("a previous Core action awaits its Skin consequence")
        rows = self.events()
        if play_target is None and len(rows) >= MAX_EXPLORATION_TOUCHES:
            # Rest is freely allowed after a bounded exploratory session.
            return {"kind": "rest", "reason": "finite_local_exploration_budget",
                    "local_touch_count": len(rows)}
        if play_target is not None:
            if len(rows) < MAX_EXPLORATION_TOUCHES:
                raise Refused("supervised play not available before exploration and test")
            if len(rows) >= MAX_TOUCHES:
                raise Refused("supervised play budget exhausted")
            if play_target not in ("simulated_light_state", "simulated_tone_pulse", "free_play"):
                raise Refused("only bounded safe virtual play is supported")
            if not self.ready_for_play():
                raise Refused("source-contingent predictions not discriminating yet")
            if play_target == "free_play":
                # A turn without a demanded target: Core picks a motor based on
                # how much it has already practiced each path during play.
                # Not a human reward instruction, not an inference of desires.
                played = Counter(
                    json.loads(r["action_json"])["motor"]["x"]
                    for r in rows
                    if json.loads(r["action_json"]).get("mode") == "supervised_virtual_play"
                )
                site = min(SITES, key=lambda x: (played[x], SITES.index(x)))
            else:
                site = self.predict(play_target)["selected_motor_x"]
            mode = "supervised_virtual_play"
        else:
            counts = self.samples()
            # Explore the least tested motor location, without knowing effects.
            site = min(SITES, key=lambda x: (counts[x], (SITES.index(x) + len(rows)) % len(SITES)))
            mode = "bounded_exploration"
        event = {
            "event_id": f"CORE-R27-{len(rows)+1:04d}",
            "source": ORIGIN,
            "action": "reach",
            "motor": {"x": site, "y": 0.5},
            "sequence": len(rows)+1,
            "mode": mode,
        }
        if play_target == "free_play":
            event["invited_play"] = "free_play"
        elif play_target is not None:
            event["invited_effect"] = play_target
        with self.con:
            self.con.execute(
                "INSERT INTO actions(id,action_json,action_sha,created) VALUES(?,?,?,?)",
                (event["event_id"], canonical(event), sha(event), time.time())
            )
            self.con.execute("INSERT INTO log(event,detail) VALUES(?,?)",
                             ("Core_authored_reach", canonical({
                                 "id": event["event_id"], "action_hash": sha(event)
                             })))
        return event

    def observe(self, event_id, effect, skin_db):
        """Core ingests a Skin-stored event (Core-only DB modification)."""
        r = self.con.execute("SELECT * FROM actions WHERE id=?", (event_id,)).fetchone()
        if not r:
            raise Refused("Core did not create this action")
        effect_str, effect_hash = canonical(effect), sha(effect)
        if not Path(skin_db).is_file():
            raise Refused("no Skin journal exists to attest this effect")
        sk = read_only(skin_db)
        try:
            row = sk.execute(
                "SELECT effect_json,effect_sha,core_hash FROM touches WHERE event_id=?",
                (event_id,)
            ).fetchone()
        finally:
            sk.close()
        if not row or row[0] != effect_str or row[1] != effect_hash:
            raise Refused("effect not verifiably committed by Skin")
        if row[2] != r["action_sha"]:
            raise Refused("Skin effect belongs to a different Core action")
        if r["effect_json"]:
            if r["effect_json"] == effect_str:
                return {"event_id": event_id, "effect_sha": effect_hash,
                        "source": "Skin", "status": "already_received"}
            raise Refused("conflicting Skin effect for same Core action")
        receipt = {"event_id": event_id, "effect_sha": effect_hash,
                   "core_channel": "skin_local_consequence"}
        with self.con:
            self.con.execute(
                "UPDATE actions SET effect_json=?,effect_sha=?,receipt_sha=? WHERE id=?",
                (effect_str, effect_hash, sha(receipt), event_id))
            self.con.execute(
                "INSERT INTO log(event,detail) VALUES(?,?)",
                ("Core_received_Skin_consequence",
                 canonical({"event_id": event_id, "effect_sha": effect_hash})))
        return receipt

    def learned_distribution(self, site):
        """Empirical recency distribution: no fixed target or intrinsic reward."""
        samples = []
        for a in self.events():
            if a["effect_json"]:
                e = json.loads(a["action_json"])
                if e["motor"]["x"] == site:
                    samples.append(json.loads(a["effect_json"])["type"])
        return Counter(samples[-HISTORY_WINDOW:])

    def predict(self, target):
        """A read-only play test. It never touches the environment."""
        if not isinstance(target, str) or not target.startswith("simulated_"):
            raise Refused("unsupported effect inquiry")
        options = {}
        for site in SITES:
            obs = self.learned_distribution(site)
            denominator = sum(obs.values()) + 2
            # Two-category Laplace estimate, not a claim of optimal learning.
            options[site] = (obs[target] + 1) / denominator
        best = max(SITES, key=lambda x: (options[x], -SITES.index(x)))
        return {"target": target, "selected_motor_x": best,
                "estimated_p": options[best], "probs_by_motor": options,
                "observations": self.samples(), "no_contact_performed": True}

    def ready_for_play(self):
        counts = self.samples()
        if min(counts.values()) < 4 or self.pending():
            return False
        p_light = self.predict("simulated_light_state")["probs_by_motor"]
        p_sound = self.predict("simulated_tone_pulse")["probs_by_motor"]
        site_light = max(SITES, key=lambda x: p_light[x])
        site_sound = max(SITES, key=lambda x: p_sound[x])
        return (site_light != site_sound and
                p_light[site_light] - p_light[site_sound] >= 0.4 and
                p_sound[site_sound] - p_sound[site_light] >= 0.4)

    def inspect(self):
        rows=self.events()
        explorations=sum(json.loads(r["action_json"]).get("mode")!="supervised_virtual_play" for r in rows)
        plays=len(rows)-explorations
        return {"identity": ORIGIN, "core_db": str(self.path),
                "touch_count": len(rows), "exploration_touches": explorations,
                "supervised_play_touches": plays, "pending": bool(self.pending()),
                "max_exploration_touches": MAX_EXPLORATION_TOUCHES,
                "max_supervised_play_touches": MAX_PLAY_TOUCHES,
                "samples": self.samples(),
                "ready_for_supervised_virtual_play": self.ready_for_play(),
                "status": "rest" if explorations>=MAX_EXPLORATION_TOUCHES else "exploration",
                "chat_enabled": False, "hardware_enabled": False,
                "production_rustworld_modified": False}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=("choose", "observe", "status", "predict", "play"))
    p.add_argument("--db", type=Path, required=True)
    p.add_argument("--event-id")
    p.add_argument("--effect-json")
    p.add_argument("--skin-db", type=Path)
    p.add_argument("--target")
    p.add_argument("--human-present", action="store_true")
    args = p.parse_args()
    core = CoreCandidate(args.db)
    try:
        if args.command == "choose":
            value = core.next_action()
        elif args.command == "play":
            if not args.human_present:
                raise Refused("supervised play requires an explicit operator-present gate")
            value = core.next_action(play_target=args.target)
        elif args.command == "observe":
            if not args.event_id or not args.effect_json or not args.skin_db:
                p.error("observe requires --event-id --effect-json --skin-db")
            value = core.observe(args.event_id, json.loads(args.effect_json),
                                 args.skin_db)
        elif args.command == "status":
            value = core.inspect()
        else:
            value = core.predict(args.target)
        print(canonical(value))
    finally:
        core.close()


if __name__ == "__main__":
    main()
