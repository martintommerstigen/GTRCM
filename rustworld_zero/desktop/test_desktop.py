"""Offline integration and negative tests for the RustWorld Zero desktop bridge."""
from __future__ import annotations

import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
from core_bridge import BridgeError, CoreBridge, no_symlink_components
from install import desktop_arg, install, write_once


FAKE_CORE = r'''#!PYTHON
import json, pathlib, sys
action, home, *args = sys.argv[1:]
world = pathlib.Path(home)
state = world / "state.json"
if action == "init-v3":
    world.mkdir()
    state.write_text(json.dumps({"count": 1, "nodes": [{"label": "spire_1", "region": "Air"}]}))
    print("Initialized")
elif not state.exists():
    print("No world", file=sys.stderr)
    sys.exit(2)
elif action in ("step", "step-if-head", "probe", "probe-if-head"):
    x = json.loads(state.read_text())
    if action.endswith("-if-head"):
        expected = args[-1]
        if expected != f"{x['count']:064x}":
            print("stale expected journal head; no event appended", file=sys.stderr)
            sys.exit(2)
    x["count"] += int(args[0]) if action == "step" else 1
    state.write_text(json.dumps(x))
    print("PASS")
elif action == "json":
    x = json.loads(state.read_text())
    print(json.dumps({
        "protocol": "rustworld-zero-observer-v1",
        "nodes": x["nodes"], "regions": ["Air"],
        "event_count": x["count"], "local_cycles": x["count"] - 1,
        "probes": 0, "region_resources": [0], "policy_version": 3
    }))
elif action == "verify":
    x = json.loads(state.read_text())
    print(f"PASS event_replay={x['count']} head={x['count']:064x} learners=2")
elif action == "show":
    print("Core state")
else:
    sys.exit(3)
'''


class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=str(Path.home()))
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        self.core = self.home / "fake_core"
        self.core.write_text(FAKE_CORE.replace("#!PYTHON", "#!" + sys.executable), encoding="utf-8")
        self.core.chmod(0o700)
        self.world = self.home / "world"
        self.bridge = CoreBridge(self.core, self.world)

    def test_init_read_step_and_verify(self):
        self.bridge.initialize()
        before = self.bridge.snapshot()
        self.assertEqual(before["event_count"], 1)
        self.bridge.step()
        self.assertEqual(self.bridge.snapshot()["event_count"], 2)
        self.assertIn("PASS", self.bridge.verify())

    def test_conditional_head_rejects_interleaved_writer_without_append(self):
        self.bridge.initialize()
        before = self.bridge.snapshot()
        head = self.bridge.require_replay_count(before)
        other = CoreBridge(self.core, self.world)
        other.step(1)
        with self.assertRaisesRegex(BridgeError, "stale expected journal head"):
            self.bridge.step_if_head(head)
        with self.assertRaisesRegex(BridgeError, "stale expected journal head"):
            self.bridge.probe_if_head("spire_1", "gentle", head)
        self.assertEqual(self.bridge.snapshot()["event_count"], before["event_count"] + 1)
        current_head = self.bridge.require_replay_count(self.bridge.snapshot())
        self.bridge.step_if_head(current_head)
        self.assertEqual(self.bridge.snapshot()["event_count"], before["event_count"] + 2)

    def test_forged_increased_counter_disagrees_with_replay(self):
        self.bridge.initialize()
        original = self.bridge._invoke

        def forged(action, *args):
            result = original(action, *args)
            if action == "json":
                obj = json.loads(result)
                obj["event_count"] += 3
                return json.dumps(obj)
            return result

        with patch.object(self.bridge, "_invoke", side_effect=forged):
            report = self.bridge.snapshot()
            with self.assertRaisesRegex(BridgeError, "disagrees"):
                self.bridge.require_replay_count(report)
        self.assertEqual(self.bridge.snapshot()["event_count"], 1)

    def test_count_matching_but_forged_projection_disagrees(self):
        self.bridge.initialize()
        original = self.bridge._invoke
        reads = 0

        def forged_first_json(action, *args):
            nonlocal reads
            result = original(action, *args)
            if action == "json":
                reads += 1
                if reads == 1:
                    obj = json.loads(result)
                    obj["nodes"][0]["energy"] = 999
                    return json.dumps(obj)
            return result

        with patch.object(self.bridge, "_invoke", side_effect=forged_first_json):
            report = self.bridge.snapshot()
            self.assertEqual(report["event_count"], 1)
            with self.assertRaisesRegex(BridgeError, "projection disagrees"):
                self.bridge.require_replay_count(report)
        self.assertEqual(self.bridge.snapshot()["event_count"], 1)

    def test_read_only_projection_does_not_change_core(self):
        self.bridge.initialize()
        before = (self.world / "state.json").read_bytes()
        self.bridge.snapshot()
        self.bridge.show()
        self.bridge.verify()
        self.assertEqual(before, (self.world / "state.json").read_bytes())

    def test_no_existing_world_reset(self):
        self.bridge.initialize()
        with self.assertRaises(BridgeError):
            self.bridge.initialize()

    def test_probe_is_explicit_and_validated(self):
        self.bridge.initialize()
        for label in ("../evil", "spire_1;rm", "Spire 1"):
            with self.assertRaises(BridgeError):
                self.bridge.probe(label)
        self.bridge.probe("spire_1")
        self.assertEqual(self.bridge.snapshot()["event_count"], 2)

    def test_step_count_is_bounded(self):
        for n in (0, 251, True, -1, "2"):
            with self.assertRaises(BridgeError):
                self.bridge.step(n)

    def test_parent_symlink_refused(self):
        link = self.home / "link"
        link.symlink_to(self.home, target_is_directory=True)
        with self.assertRaises(BridgeError):
            CoreBridge(self.core, link / "world")

    def test_core_symlink_refused(self):
        link = self.home / "fake_link"
        link.symlink_to(self.core)
        with self.assertRaises(BridgeError):
            CoreBridge(link, self.world)

    def test_world_outside_home_refused(self):
        with self.assertRaises(BridgeError):
            CoreBridge(self.core, Path("/var/tmp/rustworld-world"))

    def test_installer_does_not_overwrite_unrelated_file(self):
        app = self.home / "app.py"
        app.write_text("pass\n")
        with patch("install.sys.executable", sys.executable):
            paths = install(self.core, app, self.home, shortcut=False)
        self.assertEqual(len(paths), 2)
        self.assertTrue(all(x.exists() for x in paths))
        with patch("install.sys.executable", sys.executable):
            self.assertEqual(paths, install(self.core, app, self.home, shortcut=False))
        paths[1].write_text("unrelated")
        with self.assertRaises(BridgeError):
            install(self.core, app, self.home, shortcut=False)

    def test_installer_refuses_symlink_destination(self):
        app = self.home / "app.py"
        app.write_text("pass\n")
        target = self.home / "target"
        target.write_text("untouched")
        icon = self.home / ".local/share/icons/hicolor/scalable/apps/rustworld-zero.svg"
        icon.parent.mkdir(parents=True)
        icon.symlink_to(target)
        with self.assertRaises(BridgeError):
            install(self.core, app, self.home, shortcut=False)
        self.assertEqual(target.read_text(), "untouched")

    def test_desktop_arg_control_char_refused(self):
        with self.assertRaises(BridgeError):
            desktop_arg("evil\nExec=other")
        self.assertIn("%%", desktop_arg("a%b"))


if __name__ == "__main__":
    unittest.main()
