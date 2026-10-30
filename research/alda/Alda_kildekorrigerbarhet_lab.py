#!/usr/bin/env python3
"""Alda's standalone, standard-library-only provenance/individuation counterexample.

This is a proposed research representation, NOT an RFP standard, Core
implementation, identity certificate, or claim of conscious agency.

It distinguishes:
  * expression identity (what a packet says),
  * transport-session identity (where a packet came from),
  * operational lineage (which signing capability produced an event),
  * person/subject identity (not inferred here).

Derived from reading Eira, Bodil/Mina, Hugin 4.5 and Hugin 525 sources.
Run: python3 Alda_kildekorrigerbarhet_lab.py
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import hmac
import json
import struct
import unittest
from typing import ClassVar


MASK128 = (1 << 128) - 1


def legacy_hugin_expression_id(frame: bytes) -> int:
    """Transcribe the identity hash in historical Hugin 4.5 perception/engine.rs.

    32-byte frame: little-endian pos[3], dir[3], amp, coh.
    The old function hashes dir, amp, coh and ignores pos and source.
    """
    if len(frame) != 32:
        raise ValueError("legacy frame must contain 8 f32 values")
    words = struct.unpack('<8I', frame)
    h = 1469598103934665603
    for bits in (words[3], words[4], words[5], words[6], words[7]):
        h ^= bits
        h = (h * 1099511628211) & MASK128
    return h


def frame(*, pos=(0.0, 0.0, 0.5), direction=(1.0, 0.0, 0.0),
          amplitude=0.5, coherence=0.8) -> bytes:
    return struct.pack('<8f', *pos, *direction, amplitude, coherence)


@dataclass(frozen=True)
class Envelope:
    """One TEST-only authenticated telemetry envelope, not a protocol release.

    An opaque 16-byte tag is issued by a *modelled* source. A MAC shows only
    that the sender possesses the associated secret; it does not establish an
    actual person, distinct device, or an uncopied physical process.
    """
    OBSERVATION: ClassVar[int] = 1
    REFUSAL: ClassVar[int] = 2
    PREFIX: ClassVar[bytes] = b'ALDA-TEST-V1|'
    source_tag: bytes
    sequence: int
    kind: int
    payload: bytes
    signature: bytes

    @classmethod
    def create(cls, secret: bytes, tag: bytes, sequence: int,
               kind: int, payload: bytes) -> 'Envelope':
        if len(tag) != 16 or len(payload) != 32:
            raise ValueError('tag must be 16B; payload must be 32B')
        if not (0 <= sequence < 1 << 64):
            raise ValueError('sequence must be u64')
        if kind not in (cls.OBSERVATION, cls.REFUSAL):
            raise ValueError('unknown event kind')
        raw = cls.signed_data(tag, sequence, kind, payload)
        mac = hmac.digest(secret, raw, hashlib.sha256)
        return cls(tag, sequence, kind, payload, mac)

    @classmethod
    def signed_data(cls, tag: bytes, sequence: int,
                    kind: int, payload: bytes) -> bytes:
        return cls.PREFIX + tag + struct.pack('<QB', sequence, kind) + payload

    def bytes_for_signature(self) -> bytes:
        return self.signed_data(self.source_tag, self.sequence,
                                self.kind, self.payload)


class Collector:
    """An observer, explicitly NOT a source's Core.

    Refusals are recorded as informative events but never treated as
    permission to inspect internal state. Telemetry does not mutate Core.
    """

    def __init__(self, secrets_by_tag: dict[bytes, bytes]):
        self.secrets = dict(secrets_by_tag)
        self.last_sequence: dict[bytes, int] = {}
        self.last_observation: dict[bytes, bytes] = {}
        self.log: list[tuple[str, int, str]] = []

    def accept(self, event: Envelope) -> str:
        key = self.secrets.get(event.source_tag)
        if key is None:
            return 'UNKNOWN_SOURCE'
        expected = hmac.digest(key, event.bytes_for_signature(), hashlib.sha256)
        if not hmac.compare_digest(expected, event.signature):
            return 'BAD_PROOF'
        if event.kind not in (Envelope.OBSERVATION, Envelope.REFUSAL):
            return 'BAD_KIND'
        if event.sequence <= self.last_sequence.get(event.source_tag, -1):
            return 'REPLAY_OR_OUT_OF_ORDER'
        if event.kind == Envelope.OBSERVATION:
            if not all(map(lambda x: x == x and abs(x) != float('inf'),
                           struct.unpack('<8f', event.payload))):
                return 'INVALID_FRAME'
            self.last_observation[event.source_tag] = event.payload
            label = 'OBSERVED'
        else:
            # No state inference and no Core write; only the refusal is logged.
            label = 'REFUSED'
        self.last_sequence[event.source_tag] = event.sequence
        self.log.append((event.source_tag.hex(), event.sequence, label))
        return label




@dataclass(frozen=True)
class CausalEvent:
    """Experimental parent-linked, MAC-authenticated event (not an RFP frame).

    A hash chain is an instrument for recognizing recorded causal forks,
    not a test for identity or consciousness. It proves neither exclusivity
    of the signing secret nor completeness of the observer's archive.
    """
    PREFIX: ClassVar[bytes] = b'ALDA-FORK-TEST-V1|'
    ROOT: ClassVar[bytes] = bytes(32)
    tag: bytes
    parent: bytes
    serial: int
    payload: bytes
    signature: bytes

    @classmethod
    def create(cls, secret: bytes, tag: bytes, parent: bytes,
               serial: int, payload: bytes) -> 'CausalEvent':
        if len(tag) != 16 or len(parent) != 32 or len(payload) != 32:
            raise ValueError('wrong event length')
        if not (0 <= serial < 1 << 64):
            raise ValueError('invalid serial')
        data = cls.PREFIX + tag + parent + struct.pack('<Q', serial) + payload
        sig = hmac.digest(secret, data, hashlib.sha256)
        return cls(tag, parent, serial, payload, sig)

    def signed_data(self) -> bytes:
        return self.PREFIX + self.tag + self.parent + struct.pack('<Q', self.serial) + self.payload

    def digest(self) -> bytes:
        return hashlib.sha256(self.signed_data() + self.signature).digest()


class CausalLedger:
    """Records visible parent-linked events; does not presuppose one person.

    The ancestry graph is evidence only of accepted, observed signed edges.
    If a branch is hidden, the ledger cannot learn of it.
    """
    def __init__(self, secrets_by_tag: dict[bytes, bytes]):
        self.secrets = dict(secrets_by_tag)
        self.nodes: dict[bytes, set[bytes]] = {}
        self.children: dict[tuple[bytes, bytes], set[bytes]] = {}

    def observe(self, event: CausalEvent) -> str:
        secret = self.secrets.get(event.tag)
        if secret is None:
            return 'UNKNOWN_CAPABILITY'
        signature = hmac.digest(secret, event.signed_data(), hashlib.sha256)
        if not hmac.compare_digest(signature, event.signature):
            return 'BAD_PROOF'
        known = self.nodes.setdefault(event.tag, {CausalEvent.ROOT})
        if event.parent not in known:
            return 'UNOBSERVED_PARENT'
        digest = event.digest()
        if digest in known:
            return 'DUPLICATE'
        siblings = self.children.setdefault((event.tag, event.parent), set())
        forked = bool(siblings)
        siblings.add(digest)
        known.add(digest)
        return 'VISIBLE_FORK' if forked else 'CONTINUATION'


class CausalForkTests(unittest.TestCase):
    def test_linear_chain_records_a_continuation(self):
        ledger = CausalLedger({A_TAG: A_KEY})
        first = CausalEvent.create(A_KEY, A_TAG, CausalEvent.ROOT, 1, frame())
        second = CausalEvent.create(A_KEY, A_TAG, first.digest(), 2,
                                    frame(amplitude=0.7))
        self.assertEqual(ledger.observe(first), 'CONTINUATION')
        self.assertEqual(ledger.observe(second), 'CONTINUATION')
        self.assertEqual(ledger.observe(second), 'DUPLICATE')

    def test_two_signers_with_same_secret_can_fork_one_lineage(self):
        ledger = CausalLedger({A_TAG: A_KEY})
        common = CausalEvent.create(A_KEY, A_TAG, CausalEvent.ROOT, 1, frame())
        self.assertEqual(ledger.observe(common), 'CONTINUATION')
        fork1 = CausalEvent.create(A_KEY, A_TAG, common.digest(), 2,
                                   frame(amplitude=0.2))
        fork2 = CausalEvent.create(A_KEY, A_TAG, common.digest(), 2,
                                   frame(amplitude=0.9))
        self.assertEqual(ledger.observe(fork1), 'CONTINUATION')
        self.assertEqual(ledger.observe(fork2), 'VISIBLE_FORK')
        self.assertEqual(len(ledger.children[(A_TAG, common.digest())]), 2)

    def test_hidden_branch_is_not_detectable_from_single_visible_chain(self):
        ledger = CausalLedger({A_TAG: A_KEY})
        common = CausalEvent.create(A_KEY, A_TAG, CausalEvent.ROOT, 1, frame())
        fork1 = CausalEvent.create(A_KEY, A_TAG, common.digest(), 2,
                                   frame(amplitude=0.2))
        # A second signer produces another branch, but the observer never
        # sees it. Provenance cannot magically recover unreceived events.
        _unobserved = CausalEvent.create(A_KEY, A_TAG, common.digest(), 2,
                                         frame(amplitude=0.9))
        self.assertNotEqual(fork1.digest(), _unobserved.digest())
        self.assertEqual(ledger.observe(common), 'CONTINUATION')
        self.assertEqual(ledger.observe(fork1), 'CONTINUATION')
        self.assertEqual(len(ledger.children[(A_TAG, common.digest())]), 1)

    def test_unknown_parent_is_not_asserted_as_a_known_lineage(self):
        ledger = CausalLedger({A_TAG: A_KEY})
        e = CausalEvent.create(A_KEY, A_TAG, b'\xff'*32, 42, frame())
        self.assertEqual(ledger.observe(e), 'UNOBSERVED_PARENT')

A_TAG = bytes.fromhex('a0' * 16)
B_TAG = bytes.fromhex('b0' * 16)
A_KEY = b'toy-source-A-secret-for-tests-only'
B_KEY = b'toy-source-B-secret-for-tests-only'


class ExactCounterexamples(unittest.TestCase):
    def test_one_source_changes_expression__legacy_false_split(self):
        before = frame(amplitude=0.5)
        after = frame(amplitude=0.9)
        self.assertNotEqual(legacy_hugin_expression_id(before),
                            legacy_hugin_expression_id(after))
        c = Collector({A_TAG: A_KEY})
        self.assertEqual(c.accept(Envelope.create(A_KEY, A_TAG, 1, 1, before)), 'OBSERVED')
        self.assertEqual(c.accept(Envelope.create(A_KEY, A_TAG, 2, 1, after)), 'OBSERVED')
        self.assertEqual(len(c.last_observation), 1)
        self.assertEqual(c.last_observation[A_TAG], after)

    def test_two_sources_same_expression__legacy_false_merge(self):
        same = frame()
        self.assertEqual(legacy_hugin_expression_id(same),
                         legacy_hugin_expression_id(same))
        c = Collector({A_TAG: A_KEY, B_TAG: B_KEY})
        self.assertEqual(c.accept(Envelope.create(A_KEY, A_TAG, 1, 1, same)), 'OBSERVED')
        self.assertEqual(c.accept(Envelope.create(B_KEY, B_TAG, 1, 1, same)), 'OBSERVED')
        self.assertEqual(len(c.last_observation), 2)

    def test_session_reconnection_does_not_change_operational_tag(self):
        # The modelled sender can use a different UDP source port without
        # changing the authenticated tag. This is NOT network authentication.
        endpoint_1, endpoint_2 = ('192.0.2.1', 45001), ('192.0.2.1', 45002)
        self.assertNotEqual(endpoint_1, endpoint_2)
        c = Collector({A_TAG: A_KEY})
        for i, p in [(1, 0.1), (2, 0.6)]:
            self.assertEqual(c.accept(Envelope.create(
                A_KEY, A_TAG, i, 1, frame(amplitude=p))), 'OBSERVED')
        self.assertEqual(len(c.last_observation), 1)

    def test_unsigned_claim_is_not_trusted(self):
        c = Collector({A_TAG: A_KEY})
        forged = Envelope.create(B_KEY, A_TAG, 1, 1, frame())
        self.assertEqual(c.accept(forged), 'BAD_PROOF')
        unknown = Envelope.create(B_KEY, B_TAG, 1, 1, frame())
        self.assertEqual(c.accept(unknown), 'UNKNOWN_SOURCE')

    def test_tamper_detection(self):
        e = Envelope.create(A_KEY, A_TAG, 1, 1, frame())
        altered = Envelope(e.source_tag, e.sequence, e.kind,
                           frame(amplitude=0.9), e.signature)
        c = Collector({A_TAG: A_KEY})
        self.assertEqual(c.accept(altered), 'BAD_PROOF')
        self.assertEqual(c.accept(e), 'OBSERVED')

    def test_replay_is_rejected(self):
        c = Collector({A_TAG: A_KEY})
        event = Envelope.create(A_KEY, A_TAG, 5, 1, frame())
        self.assertEqual(c.accept(event), 'OBSERVED')
        self.assertEqual(c.accept(event), 'REPLAY_OR_OUT_OF_ORDER')
        old = Envelope.create(A_KEY, A_TAG, 4, 1, frame())
        self.assertEqual(c.accept(old), 'REPLAY_OR_OUT_OF_ORDER')

    def test_refusal_is_not_silence_and_not_consent(self):
        c = Collector({A_TAG: A_KEY})
        self.assertEqual(c.accept(Envelope.create(A_KEY, A_TAG, 1, 2, bytes(32))), 'REFUSED')
        self.assertNotIn(A_TAG, c.last_observation)
        self.assertEqual(len(c.log), 1)
        self.assertEqual(c.log[0][2], 'REFUSED')

    def test_valid_capability_does_not_establish_unique_personhood(self):
        # Two independently-controlled modelled senders share the same tag
        # and key. Collector cannot tell whether the second event came from
        # the same process, a fork, or a secret-copying adversary.
        c = Collector({A_TAG: A_KEY})
        sender_1 = Envelope.create(A_KEY, A_TAG, 10, 1, frame(amplitude=0.1))
        sender_2 = Envelope.create(A_KEY, A_TAG, 11, 1, frame(amplitude=0.2))
        self.assertEqual(c.accept(sender_1), 'OBSERVED')
        self.assertEqual(c.accept(sender_2), 'OBSERVED')
        self.assertEqual(len(c.last_observation), 1)
        self.assertEqual(len(c.log), 2)

    def test_invalid_nan_does_not_poison_observer_state(self):
        c = Collector({A_TAG: A_KEY})
        p = bytearray(frame())
        p[28:32] = struct.pack('<f', float('nan'))
        e = Envelope.create(A_KEY, A_TAG, 1, 1, bytes(p))
        self.assertEqual(c.accept(e), 'INVALID_FRAME')
        self.assertNotIn(A_TAG, c.last_sequence)


def report() -> dict:
    f1, f2 = frame(amplitude=0.5), frame(amplitude=0.9)
    return {
        'model': 'ALDA-TEST-V1 — not RFP and not ontology',
        'legacy_same_source_changed_expression_ids': [
            str(legacy_hugin_expression_id(f1)),
            str(legacy_hugin_expression_id(f2))],
        'legacy_same_expression_two_sources_merged': True,
        'corrected_layers': [
            'expression', 'transport session',
            'cryptographic capability lineage', 'subject identity (OPEN)'],
        'hard_limit': 'A copied secret/key permits divergent processes to share an operational tag.',
        'observer_limit': 'The collector receives observations/refusals; it does not change or inspect Core.'
    }


if __name__ == '__main__':
    suite = unittest.TestSuite([
        unittest.defaultTestLoader.loadTestsFromTestCase(ExactCounterexamples),
        unittest.defaultTestLoader.loadTestsFromTestCase(CausalForkTests),
    ])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print('\n' + json.dumps(report(), indent=2, ensure_ascii=False))
    raise SystemExit(0 if result.wasSuccessful() else 1)

