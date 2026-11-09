"""Isolated GTRCM/Baton counterexample: signed sensor readings vs claimed target events.
No production credentials, network calls, or device attestation.
Run: python3 -m unittest -v test_2026_11_09_sensor_relay_binding.py
"""
import hashlib
import hmac
import json
import unittest

KEY = b"synthetic-sensor-key-for-model-only"
SENSOR_ID = "sensor-S"

def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":")).encode()

def sign_reading(nonce, observed, claimed_target="target-A"):
    # Claimed target is text supplied to S; S is not independently bound to target-A.
    body = {"sensor": SENSOR_ID, "nonce": nonce, "local_observed": observed,
            "claimed_target": claimed_target, "kind": "local_reading"}
    signature = hmac.new(KEY, canonical(body), hashlib.sha256).hexdigest()
    return {"body": body, "signature": signature}

def verify(reading, nonce):
    body = reading["body"]
    return (body.get("kind") == "local_reading"
            and body.get("sensor") == SENSOR_ID
            and body.get("nonce") == nonce
            and hmac.compare_digest(reading["signature"],
                hmac.new(KEY, canonical(body), hashlib.sha256).hexdigest()))

def transcript(world, nonce="fresh-challenge-9"):
    # Local sensor stimulus is identical in both worlds; the target's actual event differs.
    assert world in ("direct", "relayed")
    target_event = (world == "direct")
    sensor_stimulus = True
    return target_event, sign_reading(nonce, sensor_stimulus)

def stronger_check(reading, nonce, trusted_binding):
    # The binding is a NEW externally verified assumption, not a signed user-provided label.
    return verify(reading, nonce) and reading["body"]["local_observed"] and trusted_binding

class SensorRelayBinding(unittest.TestCase):
    def test_same_transcript_different_target_truth(self):
        direct, proof1 = transcript("direct")
        remote, proof2 = transcript("relayed")
        self.assertTrue(direct)
        self.assertFalse(remote)
        self.assertEqual(proof1, proof2)
        self.assertTrue(verify(proof1, "fresh-challenge-9"))

    def test_fresh_nonce_blocks_old_replay(self):
        _, proof = transcript("direct", "old")
        self.assertFalse(verify(proof, "new"))

    def test_live_relay_passes_fresh_nonce(self):
        _, proof = transcript("relayed", "new")
        self.assertTrue(verify(proof, "new"))

    def test_tamper_reading_rejected(self):
        _, proof = transcript("direct")
        proof["body"]["local_observed"] = False
        self.assertFalse(verify(proof, "fresh-challenge-9"))

    def test_tamper_target_rejected(self):
        _, proof = transcript("direct")
        proof["body"]["claimed_target"] = "target-B"
        self.assertFalse(verify(proof, "fresh-challenge-9"))

    def test_signed_claimed_target_still_not_binding(self):
        target_truth, proof = transcript("relayed")
        self.assertFalse(target_truth)
        self.assertEqual(proof["body"]["claimed_target"], "target-A")
        self.assertTrue(verify(proof, "fresh-challenge-9"))

    def test_untrusted_binding_does_not_upgrade(self):
        _, proof = transcript("relayed")
        self.assertFalse(stronger_check(proof, "fresh-challenge-9", False))

    def test_trusted_binding_conditional(self):
        truth, proof = transcript("direct")
        self.assertTrue(truth)
        self.assertTrue(stronger_check(proof, "fresh-challenge-9", True))

    def test_signed_sensor_not_external_effect_commit(self):
        _, proof = transcript("direct")
        self.assertTrue(verify(proof, "fresh-challenge-9"))
        external_commit_world_1 = True
        external_commit_world_2 = False
        self.assertNotEqual(external_commit_world_1, external_commit_world_2)
        self.assertTrue(verify(proof, "fresh-challenge-9"))  # same proof in both worlds

    def test_two_relays_do_not_add_sensor_independence(self):
        _, proof = transcript("relayed")
        copies = [dict(proof), dict(proof)]
        self.assertEqual(copies[0], copies[1])
        self.assertEqual({x["body"]["sensor"] for x in copies}, {SENSOR_ID})

    def test_timing_overlap_without_physical_bounds(self):
        honest_rtt = {2, 4, 8}
        relayed_rtt = {4, 6, 10}
        self.assertEqual(honest_rtt & relayed_rtt, {4})
        # A threshold cannot accept the honest 4 and reject the relayed 4.
        self.assertFalse(any(4 <= t and 4 > t for t in range(12)))

    def test_physical_bound_is_extra_assumption(self):
        honest_max, remote_min = 5, 6
        threshold = 5
        self.assertLessEqual(honest_max, threshold)
        self.assertGreater(remote_min, threshold)

if __name__ == "__main__":
    unittest.main()
