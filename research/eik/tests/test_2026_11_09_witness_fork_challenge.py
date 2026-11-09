"""Isolated GTRCM/Baton witness-fork and causal-challenge counterexamples.
All keys are synthetic HMAC stand-ins; not production signatures or timestamps.
"""
import hashlib
import hmac
import json
import unittest

KEYS = {"W1": b"synthetic-witness-one", "W2": b"synthetic-witness-two",
        "B": b"synthetic-origin-B", "T": b"synthetic-independent-anchor"}

def canon(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":")).encode()

def mac(who, payload):
    return hmac.new(KEYS[who], canon(payload), hashlib.sha256).hexdigest()

def seal(who, seq, prev, kind, payload):
    row = {"who": who, "seq": seq, "prev": prev, "kind": kind, "payload": payload}
    return dict(row, mac=mac(who, row))

def authentic(row):
    return row["who"] in KEYS and hmac.compare_digest(
        row["mac"], mac(row["who"], {k: v for k, v in row.items() if k != "mac"}))

def chain(who, events):
    rows = []
    for e in events:
        rows.append(seal(who, len(rows) + 1,
                         rows[-1]["mac"] if rows else "GENESIS",
                         "receipt", {"event": e}))
    return rows

def valid_chain(rows, who):
    return all(r["who"] == who and r["seq"] == i + 1
               and r["prev"] == (rows[i-1]["mac"] if i else "GENESIS")
               and authentic(r) for i, r in enumerate(rows))

def fork_evidence(a, b):
    return (authentic(a) and authentic(b)
            and a["who"] == b["who"] and a["seq"] == b["seq"]
            and a["prev"] == b["prev"] and a["mac"] != b["mac"])

def response(challenge, event="B"):
    payload = {"event": event, "nonce": challenge["payload"]["nonce"],
               "challenge_mac": challenge["mac"]}
    return dict(payload, mac=mac("B", payload))

def valid_response(rows, r):
    if not rows or not valid_chain(rows, "W1"):
        return False
    challenges = [x for x in rows if x["kind"] == "challenge"
                  and x["mac"] == r["challenge_mac"]
                  and x["payload"]["nonce"] == r["nonce"]]
    if not challenges or not hmac.compare_digest(
            r["mac"], mac("B", {k: v for k, v in r.items() if k != "mac"})):
        return False
    ch = challenges[0]
    return any(x["kind"] == "receipt" and x["seq"] < ch["seq"]
               and x["mac"] == ch["payload"]["receipt_mac"] for x in rows)

def anchored_response(receipt, token, r):
    """Separate honest anchor T: token is only released after actual receipt."""
    return (authentic(receipt) and token["receipt_mac"] == receipt["mac"]
            and token["nonce"] == r["nonce"]
            and hmac.compare_digest(token["mac"],
                mac("T", {k: v for k, v in token.items() if k != "mac"}))
            and r.get("anchor_mac") == token["mac"]
            and hmac.compare_digest(r.get("mac", ""),
                mac("B", {k: v for k, v in r.items() if k != "mac"})))

class Probe(unittest.TestCase):
    def test_honest_opposite_delivery_not_fork(self):
        w1, w2 = chain("W1", "ABC"), chain("W2", "CBA")
        self.assertTrue(valid_chain(w1, "W1") and valid_chain(w2, "W2"))
        self.assertFalse(any(fork_evidence(a, b) for a in w1 for b in w2))

    def test_partition_hides_same_witness_fork_until_merge(self):
        root = chain("W1", "A")
        left = root + [seal("W1", 2, root[-1]["mac"], "receipt", {"event": "B"})]
        right = root + [seal("W1", 2, root[-1]["mac"], "receipt", {"event": "C"})]
        self.assertTrue(valid_chain(left, "W1") and valid_chain(right, "W1"))
        self.assertTrue(fork_evidence(left[-1], right[-1]))

    def test_repeated_delivery_not_fork(self):
        a = chain("W1", "AA")
        self.assertTrue(valid_chain(a, "W1"))
        self.assertFalse(fork_evidence(a[0], a[1]))

    def test_tampering_and_other_witness_not_fork_proof(self):
        a = chain("W1", "A")[0]
        tampered = dict(a, payload={"event": "Z"})
        other = chain("W2", "Z")[0]
        self.assertFalse(authentic(tampered))
        self.assertFalse(fork_evidence(a, tampered))
        self.assertFalse(fork_evidence(a, other))

    def test_ordinary_challenge_chain(self):
        receipt = chain("W1", "A")[0]
        ch = seal("W1", 2, receipt["mac"], "challenge",
                  {"receipt_mac": receipt["mac"], "nonce": "unpredictable-after-A"})
        self.assertTrue(valid_response([receipt, ch], response(ch)))

    def test_preknown_nonce_without_signed_challenge_is_not_causal(self):
        receipt = chain("W1", "A")[0]
        forged = {"event": "B", "nonce": "public", "challenge_mac": "none"}
        forged["mac"] = mac("B", forged)
        self.assertEqual(forged["nonce"], "public")  # naive verifier would accept
        self.assertFalse(valid_response([receipt], forged))

    def test_precomputed_signed_chain_is_false_historical_yes(self):
        # Actual temporal order: B signs first; W1 actually receives A later.
        # W1 knows its own key and can pre-sign BOTH future rows.
        pre_receipt = seal("W1", 1, "GENESIS", "receipt", {"event": "A"})
        pre_ch = seal("W1", 2, pre_receipt["mac"], "challenge",
                      {"receipt_mac": pre_receipt["mac"], "nonce": "early-leak"})
        b_signed_before_a = response(pre_ch)
        actual_log_written_after_b = [pre_receipt, pre_ch]
        self.assertTrue(valid_chain(actual_log_written_after_b, "W1"))
        self.assertTrue(valid_response(actual_log_written_after_b, b_signed_before_a))
        timeline = ["B-signed", "A-received", "log-committed"]
        self.assertLess(timeline.index("B-signed"), timeline.index("A-received"))
        # Positive verification cannot establish temporal A-before-B.

    def test_same_signed_transcript_two_incompatible_histories(self):
        # The verifier sees only signed bytes, not the physical event schedule.
        receipt = seal("W1", 1, "GENESIS", "receipt", {"event": "A"})
        ch = seal("W1", 2, receipt["mac"], "challenge",
                  {"receipt_mac": receipt["mac"], "nonce": "shared-bytes"})
        resp = response(ch)
        transcript_honest = [receipt, ch, resp]
        transcript_precomputed = [receipt, ch, resp]
        honest = ("A-actually-received", "W1-signs", "B-signs")
        precomputed = ("W1-presigns", "B-signs", "A-actually-received")
        self.assertEqual(canon(transcript_honest), canon(transcript_precomputed))
        self.assertTrue(valid_response(transcript_honest[:2], resp))
        self.assertTrue(valid_response(transcript_precomputed[:2], resp))
        self.assertLess(honest.index("A-actually-received"), honest.index("B-signs"))
        self.assertGreater(precomputed.index("A-actually-received"),
                           precomputed.index("B-signs"))

    def test_independent_anchor_rejects_precomputed_challenge(self):
        receipt = chain("W1", "A")[0]
        ch = seal("W1", 2, receipt["mac"], "challenge",
                  {"receipt_mac": receipt["mac"], "nonce": "early-leak"})
        pre = response(ch)
        # T has not issued a token; the valid W1 chain alone is insufficient.
        self.assertFalse(anchored_response(receipt,
            {"receipt_mac": receipt["mac"], "nonce": "early-leak", "mac": "fake"}, pre))
        # Under an explicit honest, post-receipt T issuance assumption:
        token = {"receipt_mac": receipt["mac"], "nonce": "T-issued-after-receipt"}
        token["mac"] = mac("T", token)
        post = {"event": "B", "nonce": token["nonce"], "challenge_mac": ch["mac"],
                "anchor_mac": token["mac"]}
        post["mac"] = mac("B", post)
        self.assertTrue(anchored_response(receipt, token, post))
        self.assertFalse(anchored_response(receipt, token, pre))

if __name__ == "__main__":
    unittest.main(verbosity=2)
