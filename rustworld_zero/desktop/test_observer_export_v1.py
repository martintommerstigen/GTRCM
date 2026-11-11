"""Offline negatives for a non-authorizing RustWorld Zero -> Hugin projection."""
from __future__ import annotations

import contextlib
import copy
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from core_bridge import BridgeError
from observer_export_v1 import MAX_U128, main, project

HEAD = "a" * 64


def sample() -> dict:
    return {
        "protocol": "rustworld-zero-observer-v1",
        "policy_version": 3,
        "event_count": 2,
        "local_cycles": 1,
        "probes": 0,
        "regions": ["Air", "Ocean"],
        "region_resources": [100, 200],
        "nodes": [
            {"node_id": str(MAX_U128), "label": "spire_1", "region": "Ocean",
             "mature": False, "energy": 200, "coherence": 300},
            {"node_id": "1", "label": "mentor_ro", "region": "Air",
             "mature": True, "energy": 800, "coherence": 700},
        ],
    }


class ExportTests(unittest.TestCase):
    def test_u128_preserved_as_string_and_sorted(self):
        result = project(sample(), HEAD)
        self.assertEqual(result["protocol"], "rw0-hugin-observer-v1")
        self.assertEqual([x["node_id"] for x in result["nodes"]], ["1", str(MAX_U128)])
        self.assertEqual(result["links_status"], "not-observed")
        self.assertNotIn("edges", result)
        self.assertNotIn("connected_rooms", result)
        self.assertEqual(result["source"]["journal_head"], HEAD)

    def test_node_order_does_not_change_serialization(self):
        a = sample()
        b = copy.deepcopy(a)
        b["nodes"].reverse()
        self.assertEqual(project(a, HEAD), project(b, HEAD))

    def test_duplicate_node_id_refused(self):
        s = sample()
        s["nodes"][1]["node_id"] = s["nodes"][0]["node_id"]
        with self.assertRaisesRegex(BridgeError, "Duplicate"):
            project(s, HEAD)

    def test_overflow_and_noncanonical_ids_refused(self):
        for bad in ("0", "-1", "01", "1.0", "1e9", str(MAX_U128 + 1), "9" * 5000):
            s = sample()
            s["nodes"][0]["node_id"] = bad
            with self.subTest(bad=bad), self.assertRaises(BridgeError):
                project(s, HEAD)

    def test_region_ambiguity_and_missing_mapping_refused(self):
        for variant in ("duplicate", "missing", "resources"):
            s = sample()
            if variant == "duplicate":
                s["regions"] = ["Air", "Air"]
            elif variant == "missing":
                s["nodes"][0]["region"] = "Unknown"
            else:
                s["region_resources"] = [100]
            with self.subTest(variant=variant), self.assertRaises(BridgeError):
                project(s, HEAD)

    def test_wrong_protocol_or_head_refused(self):
        s = sample()
        with self.assertRaises(BridgeError):
            project(s, "invalid")
        s["protocol"] = "legacy-rw2"
        with self.assertRaises(BridgeError):
            project(s, HEAD)

    def test_bool_counter_and_missing_node_value_refused(self):
        s = sample()
        s["event_count"] = True
        with self.assertRaises(BridgeError):
            project(s, HEAD)
        s = sample()
        del s["nodes"][0]["coherence"]
        with self.assertRaises(BridgeError):
            project(s, HEAD)

    def test_cli_only_requests_snapshot_and_replay_check(self):
        calls = []

        class FakeBridge:
            def __init__(self, core, world):
                calls.append("init")
            def snapshot(self):
                calls.append("json")
                return sample()
            def require_replay_count(self, snapshot):
                calls.append("verify+second-json")
                return HEAD

        out = io.StringIO()
        with patch("observer_export_v1.CoreBridge", FakeBridge), contextlib.redirect_stdout(out):
            status = main(["--core", "/tmp/fake", "--world", "/tmp/world"])
        self.assertEqual(status, 0)
        self.assertEqual(calls, ["init", "json", "verify+second-json"])
        self.assertEqual(json.loads(out.getvalue())["source"]["journal_head"], HEAD)

    def test_cli_fails_closed_without_json(self):
        class FakeBridge:
            def __init__(self, core, world):
                pass
            def snapshot(self):
                raise BridgeError("No Core projection")
        err = io.StringIO()
        with patch("observer_export_v1.CoreBridge", FakeBridge), contextlib.redirect_stderr(err):
            status = main(["--core", "/tmp/fake", "--world", "/tmp/world"])
        self.assertEqual(status, 2)
        self.assertIn("NEI", err.getvalue())


if __name__ == "__main__":
    unittest.main()
