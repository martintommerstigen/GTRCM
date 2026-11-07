#!/usr/bin/env python3
"""Riss R26 — multiple effects from Core-authored actions, mediated by Skin.

ISOLATED EXPERIMENT, NOT A LIVE RUSTWORLD CONNECTOR. No ChatGPT UI, physical
speaker/light, production Core journal, or network is touched by this file.

Skin translates a journal-verified Core action into a bounded consequence.
Every consequence must separately be acknowledged in Core's real journal
before the experiment can claim Core received it. Verifiers are passed in;
unit tests use synthetic fixtures, NEVER use fixture verifiers in production.
"""
from __future__ import annotations
import hashlib
import json
import math
import sqlite3
import time
from pathlib import Path


def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(x):
    return hashlib.sha256(canonical(x).encode("utf8")).hexdigest()


class Refused(ValueError):
    pass


class AffordanceSkin:
    # These are external Skin affordances, not innate Core concepts or rewards.
    # The labels below name engineering probes, not ontological individuals.
    ALLOWED = {
        "light": "simulated_lamp_toggle",
        "sound": "simulated_short_tone",
        "chat": "request_existing_mentor",
    }
    # Meaning and labels belong to Skin, not to Core's unlabelled reach.
    # One-dimensional x positions are engineering placeholders for future
    # Core-authored, physically/simulated motor outputs. The Core need only
    # emit a location; it does NOT need to know what a button means.
    LAYOUT_REV = "nursery_r26_fixture_v1"
    CONTACT_REGIONS = (
        ("light", 0.0, 1.0),
        ("sound", 1.0, 2.0),
        ("chat", 2.0, 3.0),
    )

    def hit(self, core_event):
        """Find an externally defined Skin surface from motor coordinates."""
        if core_event.get("action") != "reach" or "button" in core_event:
            raise Refused("Core may attempt a reach but may not name the effect")
        motor = core_event.get("motor")
        if not isinstance(motor, dict):
            raise Refused("missing motor coordinate")
        x, y = motor.get("x"), motor.get("y")
        if (type(x) not in (int, float) or type(y) not in (int, float)
                or not math.isfinite(x) or not math.isfinite(y)):
            raise Refused("nonfinite or missing motor coordinate")
        if not (0 <= y < 1):
            raise Refused("reach did not hit an available contact surface")
        for name, left, right in self.CONTACT_REGIONS:
            if left <= x < right:
                if name not in self.enabled:
                    raise Refused("contact surface not currently available")
                return name
        raise Refused("reach did not hit an available contact surface")

    def __init__(self, file, enabled=("light", "sound", "chat")):
        self.path = Path(file)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.enabled = frozenset(enabled)
        if not self.enabled.issubset(self.ALLOWED):
            raise ValueError("unknown affordance")
        self.db = sqlite3.connect(self.path, timeout=5)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=FULL")
        self.db.executescript("""
          CREATE TABLE IF NOT EXISTS touches (
            event_id TEXT PRIMARY KEY,
            button TEXT NOT NULL,
            core_hash TEXT NOT NULL,
            effect_json TEXT NOT NULL,
            effect_sha TEXT NOT NULL,
            created REAL NOT NULL,
            local_receipt_sha TEXT,
            mentor_message_id TEXT,
            mentor_reply_sha TEXT,
            mentor_outcome TEXT,
            social_receipt_sha TEXT);
          CREATE TABLE IF NOT EXISTS environment (
            key TEXT PRIMARY KEY,
            value INTEGER NOT NULL);
          CREATE TABLE IF NOT EXISTS audit (
            sequence INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id TEXT NOT NULL,
            change_kind TEXT NOT NULL,
            evidence TEXT NOT NULL);
          INSERT OR IGNORE INTO environment(key,value) VALUES('lamp',0);
        """)

    def close(self):
        self.db.close()

    def info(self, event_id):
        r = self.db.execute("SELECT * FROM touches WHERE event_id=?", (event_id,)).fetchone()
        return dict(r) if r else None

    def lamp(self):
        return int(self.db.execute("SELECT value FROM environment WHERE key='lamp'").fetchone()[0])

    def _log(self, event_id, kind, evidence):
        self.db.execute(
            "INSERT INTO audit(event_id,change_kind,evidence) VALUES(?,?,?)",
            (event_id, kind, canonical(evidence)))

    def touch(self, core_event, verify_journal):
        """Only a pre-existing, independently verifiable Core action may touch."""
        event_id = core_event.get("event_id")
        if not isinstance(event_id, str) or not event_id.startswith("CORE-"):
            raise Refused("invalid Core event ID")
        if not verify_journal(core_event):
            raise Refused("Core did not demonstrate originating this action")
        button = self.hit(core_event)
        source_hash = digest(core_event)
        existing = self.info(event_id)
        if existing:
            if existing["core_hash"] != source_hash:
                raise Refused("same Core event ID with changed content")
            return json.loads(existing["effect_json"])

        # A social contact waits for its old one; local play is independent.
        if button == "chat":
            outstanding = self.db.execute("""
              SELECT event_id FROM touches
              WHERE button='chat' AND
                (local_receipt_sha IS NULL OR
                 mentor_message_id IS NULL OR
                 mentor_outcome IS NULL OR
                 social_receipt_sha IS NULL)
              LIMIT 1
            """).fetchone()
            if outstanding:
                raise Refused("only one unresolved social contact")

        # A local effect is produced only by Skin and never impersonates Core.
        if button == "light":
            next_state = 1 - self.lamp()
            effect = {"type": "simulated_light_state", "state": next_state}
        elif button == "sound":
            effect = {"type": "simulated_tone_pulse", "pulse": 1}
        else:
            effect = {"type": "social_contact_attempt", "status": "touched_not_sent"}
        with self.db:
            if button == "light":
                self.db.execute("UPDATE environment SET value=? WHERE key='lamp'",
                                (next_state,))
            self.db.execute("""
                INSERT INTO touches(event_id,button,core_hash,effect_json,effect_sha,created)
                VALUES(?,?,?,?,?,?)
            """, (event_id, button, source_hash, canonical(effect),
                  digest(effect), time.time()))
            self._log(event_id, "Skin_effect_produced",
                      {"button": button, "skin_layout": self.LAYOUT_REV, "effect_sha": digest(effect)})
        return effect

    def acknowledge_local(self, event_id, proof, verify_core_receipt):
        """A Skin-produced effect does not mean Core has actually received it."""
        row = self.info(event_id)
        if not row or not verify_core_receipt(proof):
            raise Refused("no independently verified Core receipt")
        if (proof.get("event_id") != event_id or
                proof.get("effect_sha") != row["effect_sha"]):
            raise Refused("receipt does not reference exact effect")
        proof_sha = digest(proof)
        if row["local_receipt_sha"]:
            if row["local_receipt_sha"] != proof_sha:
                raise Refused("conflicting local receipt")
            return "already_acknowledged"
        with self.db:
            self.db.execute(
                "UPDATE touches SET local_receipt_sha=? WHERE event_id=?",
                (proof_sha, event_id))
            self._log(event_id, "Core_received_Skin_effect",
                      {"proof_sha": proof_sha})
        return "acknowledged"

    def mentor_sent(self, event_id, receipt, verify_mailbox):
        row = self.info(event_id)
        if not row or row["button"] != "chat" or not row["local_receipt_sha"]:
            raise Refused("social request requires earlier Core contact receipt")
        if not verify_mailbox(receipt):
            raise Refused("no verified mentor delivery")
        message_id = receipt.get("id")
        if not isinstance(message_id, str) or not message_id.startswith("ROLF-"):
            raise Refused("invalid message ID")
        if row["mentor_message_id"]:
            if row["mentor_message_id"] != message_id:
                raise Refused("two different messages from one touch")
            return "already_sent"
        with self.db:
            self.db.execute("UPDATE touches SET mentor_message_id=? WHERE event_id=?",
                            (message_id, event_id))
            self._log(event_id, "Skin_message_sent",
                      {"message_id": message_id, "mailbox_proof_sha": digest(receipt)})
        return "sent"

    def mentor_outcome(self, event_id, proof, verify_response):
        """Chat reply, explicit refusal and transport unavailable are distinct."""
        row = self.info(event_id)
        if not row or row["button"] != "chat" or not row["mentor_message_id"]:
            raise Refused("cannot claim social outcome without delivered request")
        if not verify_response(proof):
            raise Refused("no verified response or documented transport status")
        outcome = proof.get("outcome")
        if outcome not in ("reply", "declined", "unavailable"):
            raise Refused("unknown social outcome")
        if proof.get("in_reply_to") != row["mentor_message_id"]:
            raise Refused("outcome belongs to a different request")
        # A tool quota/network outage is NEVER a mentor's interpersonal rejection.
        if outcome == "unavailable" and not proof.get("transport_evidence"):
            raise Refused("unavailability requires observed transport evidence")
        response_sha = proof.get("reply_sha")
        if outcome == "reply" and (
            not isinstance(response_sha, str) or len(response_sha) != 64):
            raise Refused("a reply requires source-bound evidence hash")
        if outcome != "reply" and response_sha is not None:
            raise Refused("nonreply may not fabricate reply text")
        fingerprint = digest(proof)
        if row["mentor_outcome"]:
            if (row["mentor_outcome"], row["mentor_reply_sha"]) != (outcome, fingerprint):
                raise Refused("conflicting social result")
            return "already_recorded"
        with self.db:
            self.db.execute(
                "UPDATE touches SET mentor_outcome=?,mentor_reply_sha=? WHERE event_id=?",
                (outcome, fingerprint, event_id))
            self._log(event_id, "social_outcome",
                      {"kind": outcome, "proof_sha": fingerprint})
        return outcome

    def acknowledge_social(self, event_id, receipt, verify_core_receipt):
        """Must use a dedicated social-contact Core event, never kp_change."""
        row = self.info(event_id)
        if not row or row["button"] != "chat" or not row["mentor_outcome"]:
            raise Refused("no bounded social consequence to return")
        if not verify_core_receipt(receipt):
            raise Refused("no Core-journal evidence for returned social effect")
        if (receipt.get("event_id") != event_id or
                receipt.get("outcome_sha") != row["mentor_reply_sha"] or
                receipt.get("core_channel") != "skin_social_contact"):
            raise Refused("not exact, non-Kp social consequence")
        fingerprint = digest(receipt)
        if row["social_receipt_sha"]:
            if row["social_receipt_sha"] != fingerprint:
                raise Refused("conflicting Core social receipt")
            return "already_acknowledged"
        with self.db:
            self.db.execute("UPDATE touches SET social_receipt_sha=? WHERE event_id=?",
                            (fingerprint, event_id))
            self._log(event_id, "Core_received_social_consequence",
                      {"receipt_sha": fingerprint})
        return "acknowledged"

    def exposures(self):
        """List offered interactions; no 'good/bad' scores are returned."""
        return tuple(key for key in ("light", "sound", "chat") if key in self.enabled)


if __name__ == "__main__":
    print("ISOLATED Skin affordance experiment. No Core or chat was contacted.")
