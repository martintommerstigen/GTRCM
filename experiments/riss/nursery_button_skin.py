#!/usr/bin/env python3
"""Kindergarten Skin: narrow, durable button consequence gate (isolated DEM).

ONLY Core may originate a touch. ONLY Skin mediates the contact. A mentor
answer is NOT a physical measurement and may not be offered as kp_change.
This module never sends ChatGPT messages, drives Core, modifies production
Core, or creates a new chat. Real origin and return paths require external
verifiers backed by Core journal and mailbox receipts, not a magic boolean.

A channel is ONE button until contact, reply, and confirmed Core receipt.
"""
from __future__ import annotations
import hashlib
import json
import sqlite3
import time
from pathlib import Path


def stable(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha(obj):
    return hashlib.sha256(stable(obj).encode()).hexdigest()


class Refused(Exception):
    pass


class NurserySkin:
    BUTTON = "contact_mentor"
    STAGES = ("untouched", "touch_verified", "mentor_sent",
              "mentor_replied", "core_received")

    def __init__(self, path):
        self.path=Path(path)
        self.path.parent.mkdir(parents=True,exist_ok=True)
        self.db=sqlite3.connect(str(self.path),timeout=5)
        self.db.row_factory=sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=FULL")
        self.db.executescript("""
          CREATE TABLE IF NOT EXISTS contacts (
            touch_id TEXT PRIMARY KEY, core_event_hash TEXT NOT NULL,
            stage TEXT NOT NULL, chat_msg_id TEXT, reply_sha TEXT,
            core_receipt_hash TEXT, created REAL NOT NULL);
          CREATE TABLE IF NOT EXISTS audit (
            seq INTEGER PRIMARY KEY AUTOINCREMENT, touch_id TEXT NOT NULL,
            event TEXT NOT NULL, evidence TEXT NOT NULL);
        """)

    def close(self):
        self.db.close()

    def state(self,touch_id):
        r=self.db.execute("SELECT * FROM contacts WHERE touch_id=?",(touch_id,)).fetchone()
        return dict(r) if r else None

    def event(self,touch_id,event,evidence):
        self.db.execute("INSERT INTO audit(touch_id,event,evidence) VALUES (?,?,?)",
                        (touch_id,event,stable(evidence)))

    def touch(self,core_event,verify_core_touch):
        """Only accepts a separately VERIFIED Core-authored touch event."""
        if core_event.get("button") != self.BUTTON:
            raise Refused("not the one available Core button")
        if not verify_core_touch(core_event):
            raise Refused("unverified Core action; do not fabricate contact")
        touch_id=core_event["event_id"]
        if not isinstance(touch_id,str) or not touch_id.startswith("CORE-"):
            raise Refused("missing durable Core event ID")
        fingerprint=sha(core_event)
        old=self.state(touch_id)
        if old:
            if old["core_event_hash"]!=fingerprint:
                raise Refused("Core event ID has conflicting content")
            return old["stage"]
        active=self.db.execute(
            "SELECT touch_id FROM contacts WHERE stage!='core_received'").fetchone()
        if active:
            raise Refused("one outstanding contact; do not spam mentor")
        with self.db:
            self.db.execute("INSERT INTO contacts(touch_id,core_event_hash,stage,created) VALUES(?,?,?,?)",
                            (touch_id,fingerprint,"touch_verified",time.time()))
            self.event(touch_id,"Core_button_touch_verified",
                       {"button":self.BUTTON,"core_event_hash":fingerprint})
        return "touch_verified"

    def mentor_sent(self,touch_id,mailbox_receipt,verify_mailbox_send):
        if not verify_mailbox_send(mailbox_receipt):
            raise Refused("not an independently verified ChatGPT send")
        s=self.state(touch_id)
        if not s or s["stage"] not in ("touch_verified","mentor_sent"):
            raise Refused("no verified Core touch awaiting mentor send")
        msg_id=mailbox_receipt.get("id")
        if not isinstance(msg_id,str) or not msg_id.startswith("ROLF-"):
            raise Refused("missing transport provenance")
        if s["stage"]=="mentor_sent":
            if s["chat_msg_id"]!=msg_id:raise Refused("different message for same contact")
            return "mentor_sent"
        with self.db:
            self.db.execute("UPDATE contacts SET stage=?,chat_msg_id=? WHERE touch_id=?",
                            ("mentor_sent",msg_id,touch_id))
            self.event(touch_id,"mentor_message_sent",
                       {"chat_msg_id":msg_id,"receipt_sha":sha(mailbox_receipt)})
        return "mentor_sent"

    def mentor_replied(self,touch_id,reply_proof,verify_mentor_reply):
        if not verify_mentor_reply(reply_proof):
            raise Refused("no independent source-bound mentor response")
        s=self.state(touch_id)
        if not s or s["stage"] not in ("mentor_sent","mentor_replied"):
            raise Refused("cannot claim mentor replied before a real send")
        if reply_proof.get("in_reply_to")!=s["chat_msg_id"]:
            raise Refused("reply came from a different contact")
        reply_digest=reply_proof.get("reply_sha")
        if not isinstance(reply_digest,str) or len(reply_digest)!=64:
            raise Refused("invalid source hash")
        if s["stage"]=="mentor_replied":
            if s["reply_sha"]!=reply_digest:raise Refused("changed reply under same contact")
            return "mentor_replied"
        with self.db:
            self.db.execute("UPDATE contacts SET stage=?,reply_sha=? WHERE touch_id=?",
                            ("mentor_replied",reply_digest,touch_id))
            self.event(touch_id,"mentor_reply_verified",
                       {"reply_sha":reply_digest,"notice_for_Martin_allowed":True,
                        "next_effect":"SKIN_CONTACT_ACK_NOT_KP_OBSERVATION"})
        return "mentor_replied"

    def core_received(self,touch_id,core_receipt,verify_core_receipt):
        """Core must independently acknowledge a Skin-mediated contact effect."""
        if not verify_core_receipt(core_receipt):
            raise Refused("Core has not demonstrably received the contact effect")
        s=self.state(touch_id)
        if not s or s["stage"] not in ("mentor_replied","core_received"):
            raise Refused("no mentor reply to feed back")
        if core_receipt.get("caused_by_touch")!=touch_id or core_receipt.get("reply_sha")!=s["reply_sha"]:
            raise Refused("Core receipt not bound to exact earlier encounter")
        fingerprint=sha(core_receipt)
        if s["stage"]=="core_received":
            if s["core_receipt_hash"]!=fingerprint:raise Refused("conflicting Core receipt")
            return "core_received"
        with self.db:
            self.db.execute("UPDATE contacts SET stage=?,core_receipt_hash=? WHERE touch_id=?",
                            ("core_received",fingerprint,touch_id))
            self.event(touch_id,"Core_received_Skin_consequence",
                       {"core_receipt_hash":fingerprint})
        return "core_received"

    def next_options(self,touch_id):
        row=self.state(touch_id)
        if not row:return (self.BUTTON,)
        if row["stage"]=="core_received":
            return ("contact_mentor","contact_second_mentor")  # unlocked as pilot only
        return (self.BUTTON,)

    def martin_notice_ready(self,touch_id):
        row=self.state(touch_id)
        return bool(row and row["stage"] in ("mentor_replied","core_received"))


if __name__=="__main__":
    print("ISOLATED NURSERY SKIN. No real Core button exists in currently selected pilot.")
    print("To perform a live contact: Core must emit a verified button touch, then Skin must")
    print("use Søm's existing mailbox and return a bounded non-Kp effect back to Core.")
