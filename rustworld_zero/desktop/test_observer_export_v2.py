"""C31 negatives: a visual projection must not erase Core-reported distinctions."""
from __future__ import annotations

import contextlib
import copy
import io
import json
import unittest
from unittest.mock import patch

from core_bridge import BridgeError
from observer_export_v1 import project as old_project
from observer_export_v2 import (
    MAX_U128, canonical_bytes, main, normalize_observation, project, validate_export,
)

HEAD = "a" * 64


def sample():
    return {
        "protocol": "rustworld-zero-observer-v1",
        "policy_version": 3, "event_count": 2, "local_cycles": 1,
        "births": 0, "probes": 0, "external_field": -12,
        "external_energy_in": 0, "dissipated_energy": 2, "rest_events": 0,
        "regions": ["Air", "Ocean"], "region_resources": [100, 200],
        "nodes": [
            {"node_id": str(MAX_U128), "label": "spire_1", "region": "Ocean",
             "mature": False, "energy": 200, "coherence": 300, "trust": 350,
             "curiosity": 650, "senses": 2, "accepts": 0, "declines": 1,
             "memory": [12, 30], "visits": [1, 2]},
            {"node_id": "1", "label": "mentor_ro", "region": "Air",
             "mature": True, "energy": 800, "coherence": 700, "trust": 750,
             "curiosity": 350, "senses": 4, "accepts": 2, "declines": 0,
             "memory": [90, 30], "visits": [2, 3]},
        ],
    }


class FullObservationTests(unittest.TestCase):
    def test_c30_field_loss_is_real_but_not_a_sha_collision(self):
        a = sample()
        b = copy.deepcopy(a)
        b["nodes"][0]["trust"] += 1
        b["nodes"][0]["memory"][0] += 1
        b["policy_version"] = 2
        # Same synthetic head isolates the projection; it is NOT a claim that
        # distinct authentic Core journals can share a cryptographic head.
        self.assertEqual(old_project(a, HEAD), old_project(b, HEAD))
        self.assertNotEqual(project(a, HEAD), project(b, HEAD))
        self.assertNotEqual(
            project(a, HEAD)["source"]["observer_sha256"],
            project(b, HEAD)["source"]["observer_sha256"],
        )

    def test_full_reported_fields_and_u128_are_preserved(self):
        value = project(sample(), HEAD)
        observation = validate_export(value)
        self.assertEqual(set(observation), set(sample()))
        self.assertEqual(observation["external_field"], -12)
        self.assertEqual(observation["policy_version"], 3)
        self.assertEqual([n["node_id"] for n in observation["nodes"]],
                         ["1", str(MAX_U128)])
        self.assertEqual(observation["nodes"][1]["memory"], [12, 30])
        self.assertNotIn("edges", value)
        self.assertEqual(value["links_status"], "not-observed")

    def test_input_order_independent_but_canonical(self):
        a = sample()
        b = copy.deepcopy(a)
        b["nodes"].reverse()
        self.assertEqual(canonical_bytes(project(a, HEAD)), canonical_bytes(project(b, HEAD)))
        c = project(a, HEAD)
        c["observation"]["nodes"].reverse()
        with self.assertRaisesRegex(BridgeError, "noncanonical"):
            validate_export(c)

    def test_mutated_observation_or_source_fails(self):
        for part in ("trust", "memory", "policy", "digest", "count", "head"):
            v = project(sample(), HEAD)
            if part == "trust":
                v["observation"]["nodes"][0]["trust"] += 1
            elif part == "memory":
                v["observation"]["nodes"][0]["memory"][0] += 1
            elif part == "policy":
                v["observation"]["policy_version"] = 2
            elif part == "digest":
                v["source"]["observer_sha256"] = "b" * 64
            elif part == "count":
                v["source"]["event_count"] = 999
            else:
                v["source"]["journal_head"] = "broken"
            with self.subTest(part=part), self.assertRaises(BridgeError):
                validate_export(v)

    def test_unknown_or_missing_field_fails_closed(self):
        for part in ("top-extra", "top-missing", "node-extra", "node-missing"):
            s = sample()
            if part == "top-extra":
                s["new_core_field"] = 123
            elif part == "top-missing":
                del s["external_field"]
            elif part == "node-extra":
                s["nodes"][0]["new_core_field"] = 123
            else:
                del s["nodes"][0]["memory"]
            with self.subTest(part=part), self.assertRaises(BridgeError):
                normalize_observation(s)

    def test_invalid_identity_and_structure_fails(self):
        for bad in ("0", "01", "-1", str(MAX_U128 + 1), "9" * 1000, "1"):
            s = sample()
            s["nodes"][0]["node_id"] = bad
            with self.subTest(bad=bad), self.assertRaises(BridgeError):
                normalize_observation(s)
        for field, value in (("policy_version", True), ("event_count", True),
                             ("external_field", "0"), ("regions", ["Air", "Air"])):
            s = sample()
            s[field] = value
            with self.subTest(field=field), self.assertRaises(BridgeError):
                normalize_observation(s)
        s = sample()
        s["nodes"][0]["visits"] = [1]
        with self.assertRaises(BridgeError):
            normalize_observation(s)

    def test_reject_invented_links_and_false_evidence(self):
        v = project(sample(), HEAD)
        v["edges"] = [{"source": "1", "target": str(MAX_U128)}]
        with self.assertRaises(BridgeError):
            validate_export(v)
        v = project(sample(), HEAD)
        v["source"]["completeness"] = "complete-physical-world"
        with self.assertRaises(BridgeError):
            validate_export(v)

    def test_cli_only_uses_read_and_replay(self):
        calls = []
        class FakeBridge:
            def __init__(self, core, world):
                calls.append("init")
            def snapshot(self):
                calls.append("json")
                return sample()
            def require_replay_count(self, value):
                calls.append("replay-and-second-read")
                return HEAD
        output = io.StringIO()
        with patch("observer_export_v2.CoreBridge", FakeBridge), contextlib.redirect_stdout(output):
            self.assertEqual(main(["--core", "/tmp/fake", "--world", "/tmp/world"]), 0)
        self.assertEqual(calls, ["init", "json", "replay-and-second-read"])
        self.assertEqual(validate_export(json.loads(output.getvalue()))["policy_version"], 3)

    def test_cli_fails_closed_on_source_change(self):
        class FakeBridge:
            def __init__(self, core, world):
                pass
            def snapshot(self):
                return sample()
            def require_replay_count(self, value):
                raise BridgeError("changed during observation")
        error = io.StringIO()
        with patch("observer_export_v2.CoreBridge", FakeBridge), contextlib.redirect_stderr(error):
            self.assertEqual(main(["--core", "/tmp/fake", "--world", "/tmp/world"]), 2)
        self.assertIn("NEI", error.getvalue())


if __name__ == "__main__":
    unittest.main()
