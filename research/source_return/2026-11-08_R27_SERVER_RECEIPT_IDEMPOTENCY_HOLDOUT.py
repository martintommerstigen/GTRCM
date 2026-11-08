#!/usr/bin/env python3
"""R27 holdout: server receipt, finite visibility, idempotency and provenance.
Pure isolated deterministic model; no browser, queue, network or real message.
"""
import hashlib
import json
from pathlib import Path

def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

class PayloadConflict(Exception):
    pass

class MockServer:
    def __init__(self, visibility_delay=0, retention=None, strict=True, delivered=False):
        self.visibility_delay = visibility_delay
        self.retention = retention
        self.strict = strict
        self.delivered = delivered
        self.ledger = {}
        self.effects = []

    def accept(self, key, payload, at=0):
        if key in self.ledger:
            old = self.ledger[key]
            if self.strict and old["digest"] != digest(payload):
                raise PayloadConflict("same idempotency key, different payload")
            return old["receipt"]
        receipt = {"effect_id": "effect-%03d" % (len(self.effects) + 1),
                   "key": key, "payload_digest": digest(payload),
                   "status": "accepted"}
        self.effects.append({"key": key, "payload": payload,
                             "receipt": receipt, "delivered": self.delivered})
        self.ledger[key] = {"digest": digest(payload), "receipt": receipt,
                            "visible_at": None if self.visibility_delay is None
                            else at + self.visibility_delay,
                            "expires_at": None if self.retention is None
                            else at + self.retention}
        return receipt

    def query(self, key, at):
        entry = self.ledger.get(key)
        if entry is None:
            return None
        if entry["visible_at"] is None or at < entry["visible_at"]:
            return None
        if entry["expires_at"] is not None and at >= entry["expires_at"]:
            return None
        return entry["receipt"]

    def expire(self, at):
        for key in list(self.ledger):
            expiry = self.ledger[key]["expires_at"]
            if expiry is not None and at >= expiry:
                del self.ledger[key]

def run():
    key = "ROLF-SYNTHETIC-KEY-01"
    payload = "synthetic-author-A -> recipient-B: content-v1"
    no_effect = MockServer(visibility_delay=3)
    accepted = MockServer(visibility_delay=3)
    accepted.accept(key, payload, at=0)
    pre = [{"t": t, "H0": no_effect.query(key, t), "H1": accepted.query(key, t)}
           for t in range(3)]
    assert all(x["H0"] == x["H1"] is None for x in pre)
    post = {"t": 3, "H0": no_effect.query(key, 3),
            "H1": accepted.query(key, 3)}
    assert post["H0"] is None and post["H1"]["payload_digest"] == digest(payload)

    never = MockServer(visibility_delay=None)
    never.accept(key, payload)
    assert all(never.query(key, t) == no_effect.query(key, t)
               for t in range(101))

    # Crash before accept vs after accept: a replay with the SAME key+payload
    # produces exactly one accepted effect if server deduplication is permanent.
    before = MockServer()
    after = MockServer()
    after.accept(key, payload)
    rb = before.accept(key, payload, at=5)
    ra = after.accept(key, payload, at=5)
    assert len(before.effects) == len(after.effects) == 1
    assert rb == ra
    assert rb["payload_digest"] == digest(payload)

    # A receipt must bind the payload; a key by itself does not identify content.
    strict = MockServer()
    strict.accept(key, payload)
    conflict_rejected = False
    try:
        strict.accept(key, payload + "-CHANGED")
    except PayloadConflict:
        conflict_rejected = True
    assert conflict_rejected and len(strict.effects) == 1
    lax = MockServer(strict=False)
    lax.accept(key, payload)
    misleading = lax.accept(key, payload + "-CHANGED")
    assert misleading["payload_digest"] != digest(payload + "-CHANGED")
    assert len(lax.effects) == 1

    # Retention is a hidden dependency of any at-most-once claim.
    expiring = MockServer(retention=4)
    expiring.accept(key, payload, at=0)
    expiring.expire(at=5)
    expiring.accept(key, payload, at=5)
    assert len(expiring.effects) == 2

    # A server acceptance receipt is not proof of rendering/recipient reading.
    unseen = MockServer(delivered=False)
    seen = MockServer(delivered=True)
    assert unseen.accept(key, payload) == seen.accept(key, payload)
    assert unseen.effects[0]["delivered"] is False
    assert seen.effects[0]["delivered"] is True

    result = {
        "date": "2026-11-08",
        "classification": ["REP", "DEM", "NEG", "OPEN"],
        "question": "When can a queryable server effect receipt resolve crash ambiguity without duplicates?",
        "bounded_visibility": {"bound": 3, "observations_before_bound": pre,
                               "at_bound": post,
                               "assumptions": "authoritative query, known completeness bound, durable receipt, key/payload binding"},
        "unbounded_or_lost_receipt": {
            "indistinguishable_queries": 101,
            "different_actual_effect_counts": [0, 1],
            "answer": "No finite negative lookup proves no prior acceptance without a completeness guarantee"},
        "idempotent_replay": {
            "effects_if_crash_before": len(before.effects),
            "effects_if_crash_after": len(after.effects),
            "same_receipt": rb == ra,
            "assumptions": "same key and same payload, durable server-side deduplication"},
        "key_collision": {
            "strict_conflict_rejected": conflict_rejected,
            "lax_receipt_matches_new_payload": misleading["payload_digest"] == digest(payload + "-CHANGED"),
            "effects_lax": len(lax.effects)},
        "retention_expiry": {"effects_after_retry": len(expiring.effects)},
        "receipt_scope": {"same_receipt_for_delivered_and_undelivered": True,
                          "status": "accepted", "not_proven": "rendered, read, understood"},
        "actual_chat_messages_sent": 0,
        "active_mailbox_modified": False,
        "production_core_modified": False,
        "real_chatgpt_server_idempotency_verified": False,
        "test_assertions": 13
    }
    output = Path(__file__).with_name("2026-11-08_R27_SERVER_RECEIPT_IDEMPOTENCY_RESULT.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "pre_bound_indistinguishable": len(pre),
                      "permanent_ambiguity_queries": 101,
                      "replay_effects": [len(before.effects), len(after.effects)],
                      "expired_replay_effects": len(expiring.effects),
                      "payload_conflict_rejected": conflict_rejected,
                      "result": str(output)}, ensure_ascii=False))

if __name__ == "__main__":
    run()
