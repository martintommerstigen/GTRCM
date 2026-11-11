"""C31 offline Hugin consumer negatives: no implicit live contact or causal links."""
from __future__ import annotations

import copy
import json
import os
from pathlib import Path
import tempfile
import unittest

from core_bridge import BridgeError
from hugin_v2_viewer import load_pinned
from observer_export_v2 import project
from test_observer_export_v2 import sample

HEAD = "a" * 64


class PinnedViewerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "snapshot.json"

    def write(self, value):
        self.path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")

    def test_accept_pinned_report_and_full_u128(self):
        self.write(project(sample(), HEAD))
        value, digest = load_pinned(self.path)
        self.assertEqual(len(digest), 64)
        self.assertEqual(value["observation"]["nodes"][-1]["node_id"], str((1 << 128) - 1))
        self.assertEqual(value["observation"]["nodes"][-1]["trust"], 350)
        self.assertNotIn("edges", value)

    def test_duplicate_json_keys_are_refused(self):
        raw = json.dumps(project(sample(), HEAD))
        self.path.write_text(raw.replace('"links_status": "not-observed"',
                                         '"links_status": "not-observed", "links_status": "not-observed"'),
                             encoding="utf-8")
        with self.assertRaisesRegex(BridgeError, "Duplicate JSON key"):
            load_pinned(self.path)

    def test_corrupted_or_forged_report_is_refused(self):
        for variant in ("trust", "source", "edges", "version"):
            v = project(sample(), HEAD)
            if variant == "trust":
                v["observation"]["nodes"][0]["trust"] = 999
            elif variant == "source":
                v["source"]["completeness"] = "physical-truth"
            elif variant == "edges":
                v["edges"] = []
            else:
                v["protocol"] = "rw0-hugin-observer-v3"
            self.write(v)
            with self.subTest(variant=variant), self.assertRaises(BridgeError):
                load_pinned(self.path)

    def test_symlink_and_fifo_are_refused(self):
        real = Path(self.tmp.name) / "real.json"
        real.write_text(json.dumps(project(sample(), HEAD)), encoding="utf-8")
        self.path.symlink_to(real)
        with self.assertRaises(BridgeError):
            load_pinned(self.path)
        self.path.unlink()
        if hasattr(os, "mkfifo"):
            os.mkfifo(self.path)
            with self.assertRaises(BridgeError):
                load_pinned(self.path)

    def test_oversized_and_invalid_utf8_are_refused(self):
        self.path.write_bytes(b"x" * 2_000_001)
        with self.assertRaises(BridgeError):
            load_pinned(self.path)
        self.path.write_bytes(b"\xff")
        with self.assertRaises(BridgeError):
            load_pinned(self.path)

    def test_reject_nonfinite_json(self):
        self.path.write_text('{"a": NaN}', encoding="utf-8")
        with self.assertRaises(BridgeError):
            load_pinned(self.path)


if __name__ == "__main__":
    unittest.main()
