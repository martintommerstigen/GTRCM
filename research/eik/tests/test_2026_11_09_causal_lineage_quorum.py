"""GTRCM Kilde-retur: source diversity versus signature diversity.
Isolated deterministic model; no production keys, sensors, or transport.
Run: python3 -m unittest -v test_2026_11_09_causal_lineage_quorum.py
"""
import hashlib
import hmac
import itertools
import json
import unittest

SENSORS = ("s0", "s1", "s2")
KEYS = {s: ("synthetic-key-" + s).encode() for s in SENSORS}
NONCE = "fresh-2026-11-09"


def partitions(items):
    """All set partitions, each physical root represented by a block."""
    if not items:
        yield ()
        return
    first, *rest = items
    for p in partitions(rest):
        yield ((first,),) + p
        for i in range(len(p)):
            q = list(p)
            q[i] = (first,) + q[i]
            yield tuple(q)


def root_map(partition):
    return {s: f"root-{i}" for i, block in enumerate(partition) for s in block}


def sign(sensor, reading, nonce=NONCE):
    # port label is distinct even when the upstream physical root is shared.
    body = {"sensor": sensor, "port": "port-" + sensor, "nonce": nonce,
            "local_reading": bool(reading), "claimed_target": "target-A"}
    payload = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    return body, hmac.new(KEYS[sensor], payload, hashlib.sha256).hexdigest()


def verify(attestation, nonce=NONCE):
    body, signature = attestation
    sensor = body.get("sensor")
    if sensor not in KEYS or body.get("nonce") != nonce:
        return False
    payload = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    return hmac.compare_digest(signature, hmac.new(KEYS[sensor], payload, hashlib.sha256).hexdigest())


def evidence(partition, corrupted_roots, target_occurred=False):
    roots = root_map(partition)
    return [sign(s, target_occurred or roots[s] in corrupted_roots) for s in SENSORS]


def quorum(attestations, trusted_roots=None, q=2):
    positive = [a[0]["sensor"] for a in attestations if verify(a) and a[0]["local_reading"]]
    if trusted_roots is None:
        return len(set(positive)) >= q  # signatures, not independent observations
    return len({trusted_roots[s] for s in positive}) >= q


def minimum_attack(partition, trusted_roots=None, q=2):
    roots = sorted(set(root_map(partition).values()))
    for k in range(len(roots) + 1):
        for subset in itertools.combinations(roots, k):
            if quorum(evidence(partition, set(subset)), trusted_roots, q):
                return k
    return None


class CausalLineageQuorum(unittest.TestCase):
    def test_all_five_partitions(self):
        self.assertEqual(len(list(partitions(SENSORS))), 5)

    def test_signature_quorum_single_root_attack_four_of_five(self):
        costs = [minimum_attack(p) for p in partitions(SENSORS)]
        self.assertEqual(sorted(costs), [1, 1, 1, 1, 2])

    def test_independent_sources_require_two_corruptions(self):
        p = (("s0",), ("s1",), ("s2",))
        self.assertEqual(minimum_attack(p), 2)
        self.assertEqual(minimum_attack(p, root_map(p)), 2)

    def test_shared_source_one_corruption_fools_three_signatures(self):
        p = (SENSORS,)
        roots = root_map(p)
        ev = evidence(p, {"root-0"})
        self.assertTrue(all(verify(x) for x in ev))
        self.assertTrue(quorum(ev))
        self.assertFalse(quorum(ev, roots))
        self.assertEqual({x[0]["port"] for x in ev}, {"port-s0", "port-s1", "port-s2"})

    def test_two_plus_one_topology_fools_signature_quorum(self):
        p = (("s0", "s1"), ("s2",))
        ev = evidence(p, {"root-0"})
        self.assertTrue(quorum(ev))
        self.assertFalse(quorum(ev, root_map(p)))

    def test_lineage_aware_quorum_needs_two_roots(self):
        for p in partitions(SENSORS):
            cost = minimum_attack(p, root_map(p))
            self.assertEqual(cost, 2 if len(p) >= 2 else None)

    def test_lineage_aware_quorum_loses_true_positive_when_one_root(self):
        p = (SENSORS,)
        ev = evidence(p, set(), target_occurred=True)
        self.assertTrue(quorum(ev))
        self.assertFalse(quorum(ev, root_map(p)))

    def test_replay_and_tampering_rejected(self):
        p = (SENSORS,)
        ev = evidence(p, {"root-0"})
        self.assertFalse(verify(ev[0], "other-nonce"))
        ev[0][0]["local_reading"] = False
        self.assertFalse(verify(ev[0]))

    def test_same_signed_port_names_do_not_attest_true_roots(self):
        p_shared = (SENSORS,)
        p_independent = (("s0",), ("s1",), ("s2",))
        a = evidence(p_shared, {"root-0"})
        b = evidence(p_independent, {"root-0", "root-1", "root-2"})
        self.assertEqual(a, b)  # different causal source topology, identical signatures
        self.assertNotEqual(root_map(p_shared), root_map(p_independent))

    def test_no_corruption_no_false_quorum(self):
        for p in partitions(SENSORS):
            self.assertFalse(quorum(evidence(p, set()))


if __name__ == "__main__":
    unittest.main()
