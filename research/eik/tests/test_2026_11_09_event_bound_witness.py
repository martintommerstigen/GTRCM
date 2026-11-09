#!/usr/bin/env python3
"""Isolated GTRCM/Baton counterexample: signed digest receipt != event observation.
Synthetic HMAC keys, deterministic nonces for reproducibility; not production security.
"""
from __future__ import annotations
import hashlib
import hmac
import json
import unittest
from dataclasses import dataclass

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()

def mac(key: bytes, obj) -> str:
    return hmac.new(key, canonical(obj), hashlib.sha256).hexdigest()

def check(key: bytes, obj, signature: str) -> bool:
    return hmac.compare_digest(mac(key, obj), signature)

K_W = b"synthetic-w1-key"
K_T = b"synthetic-independent-witness-key"
K_L = b"synthetic-external-ledger-key"
PAYLOAD = b"event A is claimed to have occurred"
DIGEST = hashlib.sha256(PAYLOAD).hexdigest()
NONCE = "T-issued-after-claim-7f03c9"

@dataclass(frozen=True)
class World:
    actual_event: bool
    w1_observed_event: bool
    external_effect_committed: bool

def digest_receipt(world: World, nonce: str = NONCE):
    """Honest T attests only to seeing a signed digest, not the underlying event."""
    claim = {"digest": DIGEST, "nonce": nonce, "origin": "W1"}
    signed_claim = mac(K_W, claim)
    witnessed = {"kind": "digest_seen", "claim": claim, "claim_sig": signed_claim}
    return {"witnessed": witnessed, "witness_sig": mac(K_T, witnessed)}

def verify_digest_receipt(record, expected_nonce=NONCE):
    try:
        witnessed = record["witnessed"]
        claim = witnessed["claim"]
        return (witnessed["kind"] == "digest_seen"
                and claim["nonce"] == expected_nonce
                and check(K_W, claim, witnessed["claim_sig"])
                and check(K_T, witnessed, record["witness_sig"]))
    except (KeyError, TypeError):
        return False

def direct_observation(world: World, sensor_honest=True):
    """A trusted event-bound sensor, NOT an inference from digest or signatures."""
    if not world.actual_event and sensor_honest:
        return None
    observation = {"kind": "direct_event_observed", "digest": DIGEST, "sensor": "T"}
    return {"observation": observation, "signature": mac(K_T, observation)}

def verify_direct_observation(record):
    if record is None:
        return False
    try:
        return (record["observation"]["kind"] == "direct_event_observed"
                and check(K_T, record["observation"], record["signature"]))
    except (KeyError, TypeError):
        return False

def external_ledger(world: World, ledger_honest=True):
    if not world.external_effect_committed and ledger_honest:
        return None
    effect = {"kind": "effect_committed", "event_digest": DIGEST, "ledger": "L"}
    return {"effect": effect, "signature": mac(K_L, effect)}

def verify_external_effect(record):
    if record is None:
        return False
    try:
        return (record["effect"]["kind"] == "effect_committed"
                and check(K_L, record["effect"], record["signature"]))
    except (KeyError, TypeError):
        return False

class WitnessBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.honest = World(True, True, True)
        self.fabricated = World(False, False, False)

    def test_01_honest_digest_receipt_verifies(self):
        self.assertTrue(verify_digest_receipt(digest_receipt(self.honest)))

    def test_02_fabricated_event_has_same_signed_transcript(self):
        a = digest_receipt(self.honest)
        b = digest_receipt(self.fabricated)
        self.assertEqual(canonical(a), canonical(b))
        self.assertTrue(verify_digest_receipt(b))
        self.assertNotEqual(self.honest.actual_event, self.fabricated.actual_event)

    def test_03_unpredictable_nonce_blocks_prior_guess(self):
        prior = digest_receipt(self.fabricated, nonce="guessed-before-T")
        self.assertFalse(verify_digest_receipt(prior, expected_nonce=NONCE))

    def test_04_fresh_nonce_does_not_block_post_challenge_lie(self):
        forged_story = digest_receipt(self.fabricated, nonce=NONCE)
        self.assertTrue(verify_digest_receipt(forged_story))

    def test_05_external_effect_independent_of_receipt(self):
        no_effect = World(True, True, False)
        self.assertEqual(digest_receipt(self.honest), digest_receipt(no_effect))
        self.assertFalse(no_effect.external_effect_committed)

    def test_06_honest_direct_sensor_rejects_absent_event(self):
        self.assertTrue(verify_direct_observation(direct_observation(self.honest)))
        self.assertFalse(verify_direct_observation(direct_observation(self.fabricated)))

    def test_07_colluding_sensor_forges_observation(self):
        lie = direct_observation(self.fabricated, sensor_honest=False)
        self.assertTrue(verify_direct_observation(lie))
        self.assertFalse(self.fabricated.actual_event)

    def test_08_honest_ledger_separates_external_effect(self):
        self.assertTrue(verify_external_effect(external_ledger(self.honest)))
        self.assertFalse(verify_external_effect(external_ledger(self.fabricated)))

    def test_09_colluding_ledger_forges_effect(self):
        lie = external_ledger(self.fabricated, ledger_honest=False)
        self.assertTrue(verify_external_effect(lie))
        self.assertFalse(self.fabricated.external_effect_committed)

    def test_10_two_independent_receipts_share_same_unverified_source(self):
        record1 = digest_receipt(self.fabricated)
        # Second honest witness uses distinct key but sees only the same signed claim.
        witness2 = {"kind": "digest_seen", "claim": record1["witnessed"]["claim"],
                    "claim_sig": record1["witnessed"]["claim_sig"]}
        second_sig = mac(b"synthetic-independent-T2", witness2)
        self.assertTrue(check(b"synthetic-independent-T2", witness2, second_sig))
        self.assertFalse(self.fabricated.actual_event)

    def test_11_digest_receipt_cannot_substitute_for_direct_observation(self):
        self.assertTrue(verify_digest_receipt(digest_receipt(self.fabricated)))
        self.assertFalse(verify_direct_observation(digest_receipt(self.fabricated)))

if __name__ == "__main__":
    unittest.main(verbosity=2)

