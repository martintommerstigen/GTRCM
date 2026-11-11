"""C19: independent negative controls for manual O, verify and K while auto is pending.

Source gate: Kaja 19 Oct dynamic observability, Roger R35, Rolf O/K/I,
Eik C16 and C18. This tests a RustWorld desktop safety gap, not new physics.
AST methods are compiled from the real app.py because the offline CI phase
intentionally does not install tkinter. Xvfb tests cover the actual Tk UI.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
from core_bridge import BridgeError, CoreBridge

class Consent:
    decision = True
    on_prompt = None

    @classmethod
    def askyesno(cls, *_args):
        if cls.on_prompt:
            cls.on_prompt()
        return cls.decision

source = ast.parse((Path(__file__).parent / "app.py").read_text(encoding="utf-8"))
cls = next(x for x in source.body if isinstance(x, ast.ClassDef) and x.name == "Observatory")
names = {"refresh", "probe", "verify", "stop", "initialize"}
methods = [x for x in cls.body if isinstance(x, ast.FunctionDef) and x.name in names]
assert {x.name for x in methods} == names
namespace = {"BridgeError": BridgeError, "messagebox": Consent}
exec(compile(ast.fix_missing_locations(ast.Module(body=methods, type_ignores=[])),
             str(Path(__file__).parent / "app.py"), "exec"), namespace)

class ActualMethods:
    refresh = namespace["refresh"]
    probe = namespace["probe"]
    verify = namespace["verify"]
    stop = namespace["stop"]
    initialize = namespace["initialize"]

class Status:
    def __init__(self):
        self.value = ""

    def set(self, value):
        self.value = value

class Nodes:
    def selection(self):
        return ["selected"]

    def item(self, _selected, _key):
        return ("spire_1", "Air")

class Core:
    world = Path("/tmp/only-a-fake-no-world-access")

    def __init__(self):
        self.probes = 0
        self.reads = 0
        self.unreadable = False
        self.fail_after_probe = False
        self.fail_after_commit = False
        self.fail_verify = False
        self.on_probe = None
        self.init_calls = 0
        self.fail_init_after_commit = False
        self.stale_after_probe = False

    def snapshot(self):
        self.reads += 1
        if self.unreadable:
            raise BridgeError("synthetic observation lost")
        reported_probes = self.probes - 1 if self.stale_after_probe and self.probes > 0 else self.probes
        return {"nodes": [{"label": "spire_1", "region": "Air"}],
                "regions": ["Air"], "event_count": 1 + reported_probes,
                "local_cycles": 0, "probes": reported_probes,
                "policy_version": 3}

    def probe_if_head(self, target, strength, expected_head):
        if expected_head != f"{1 + self.probes:064x}":
            raise BridgeError("stale expected journal head; no event appended")
        self.probe(target, strength)

    def probe(self, target, strength):
        assert (target, strength) == ("spire_1", "gentle")
        if self.on_probe:
            self.on_probe()
        self.probes += 1
        if self.fail_after_probe:
            self.unreadable = True
        if self.fail_after_commit:
            raise BridgeError("synthetic CLI error after commit")

    def require_replay_count(self, snapshot):
        if snapshot["event_count"] != 1 + self.probes:
            raise BridgeError("Observer count disagrees with replayed Core journal")
        return f"{1 + self.probes:064x}"

    def verify(self):
        if self.fail_verify:
            raise BridgeError("synthetic journal verify failed")
        return "PASS"

    def initialize(self):
        self.init_calls += 1
        if self.fail_init_after_commit:
            raise BridgeError("synthetic uncertain init after commit")

class Harness:
    def __init__(self, core):
        self.bridge = core
        self.nodes = Nodes()
        self.status = Status()
        self.auto = True
        self.timer = "pending"
        self.last_snapshot = {"event_count": 1, "probes": 0, "policy_version": 3}
        self.cancelled = []

    def _render(self, snapshot):
        pass

    def _error(self, exc):
        self.status.set("NEI: " + str(exc)[:250])

    def after_cancel(self, token):
        self.cancelled.append(token)

    def refresh(self):
        return ActualMethods.refresh(self)

    def probe(self):
        return ActualMethods.probe(self)

    def verify(self):
        return ActualMethods.verify(self)

    def stop(self):
        return ActualMethods.stop(self)

    def initialize(self):
        return ActualMethods.initialize(self)

class InterventionGate(unittest.TestCase):
    def setUp(self):
        Consent.decision = True
        Consent.on_prompt = None

    def test_manual_o_failure_cancels_pending_auto(self):
        core = Core()
        core.unreadable = True
        ui = Harness(core)
        self.assertFalse(ui.refresh())
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertIsNone(ui.last_snapshot)
        self.assertEqual(ui.cancelled, ["pending"])
        self.assertEqual(core.probes, 0)

    def test_confirmed_k_pauses_auto_before_mutation(self):
        core = Core()
        ui = Harness(core)
        core.on_probe = lambda: self.assertFalse(ui.auto)
        Consent.on_prompt = lambda: (self.assertFalse(ui.auto), self.assertIsNone(ui.timer))
        ui.probe()
        self.assertEqual(core.probes, 1)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertEqual(ui.cancelled, ["pending"])
        self.assertEqual(ui.last_snapshot["event_count"], 2)

    def test_cancelled_k_pauses_before_modal_without_mutation(self):
        Consent.decision = False
        core = Core()
        ui = Harness(core)
        Consent.on_prompt = lambda: (self.assertFalse(ui.auto), self.assertIsNone(ui.timer))
        ui.probe()
        self.assertEqual(core.probes, 0)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertEqual(ui.cancelled, ["pending"])
        self.assertIn("forblir stoppet", ui.status.value)

    def test_k_readback_loss_stops_and_invalidates(self):
        core = Core()
        core.fail_after_probe = True
        ui = Harness(core)
        ui.probe()
        self.assertEqual(core.probes, 1)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertIsNone(ui.last_snapshot)
        self.assertIn("observation lost", ui.status.value)

    def test_k_cli_failure_after_commit_invalidates(self):
        core = Core()
        core.fail_after_commit = True
        ui = Harness(core)
        ui.probe()
        self.assertEqual(core.probes, 1)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.last_snapshot)
        self.assertIn("CLI error after commit", ui.status.value)

    def test_verify_failure_stops_auto(self):
        core = Core()
        core.fail_verify = True
        ui = Harness(core)
        ui.verify()
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertIsNone(ui.last_snapshot)
        self.assertEqual(ui.cancelled, ["pending"])

    def test_protocol_tag_cannot_hide_malformed_nodes(self):
        obj = {"protocol": "rustworld-zero-observer-v1",
               "nodes": [17], "regions": ["Air"]}
        with patch.object(CoreBridge, "_invoke", return_value=json.dumps(obj)):
            with self.assertRaisesRegex(BridgeError, "Malformed"):
                CoreBridge.__new__(CoreBridge).snapshot()

    def test_protocol_tag_cannot_hide_malformed_resources(self):
        obj = {"protocol": "rustworld-zero-observer-v1",
               "nodes": [{"label": "spire_1", "region": "Air"}],
               "regions": ["Air"], "region_resources": None}
        with patch.object(CoreBridge, "_invoke", return_value=json.dumps(obj)):
            with self.assertRaisesRegex(BridgeError, "Malformed"):
                CoreBridge.__new__(CoreBridge).snapshot()


    def test_cancelled_initialize_pauses_auto_before_modal(self):
        Consent.decision = False
        core = Core()
        ui = Harness(core)
        Consent.on_prompt = lambda: (self.assertFalse(ui.auto), self.assertIsNone(ui.timer))
        ui.initialize()
        self.assertEqual(core.init_calls, 0)
        self.assertEqual(ui.cancelled, ["pending"])
        self.assertIn("forblir stoppet", ui.status.value)

    def test_confirmed_initialize_does_not_run_auto_during_consent(self):
        core = Core()
        ui = Harness(core)
        Consent.on_prompt = lambda: (self.assertFalse(ui.auto), self.assertIsNone(ui.timer))
        ui.initialize()
        self.assertEqual(core.init_calls, 1)
        self.assertFalse(ui.auto)
        self.assertEqual(ui.last_snapshot["policy_version"], 3)

    def test_uncertain_initialize_invalidates_previous_projection(self):
        core = Core()
        core.fail_init_after_commit = True
        ui = Harness(core)
        ui.initialize()
        self.assertEqual(core.init_calls, 1)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.last_snapshot)
        self.assertIn("uncertain init after commit", ui.status.value)

    def test_protocol_tag_cannot_hide_missing_or_forged_counters(self):
        valid = {
            "protocol": "rustworld-zero-observer-v1",
            "policy_version": 3, "event_count": 1,
            "local_cycles": 0, "probes": 0,
            "regions": ["Air"], "region_resources": [4000],
            "nodes": [{"label": "spire_1", "region": "Air"}],
        }
        for changes in (
            {"event_count": None},
            {"event_count": True},
            {"local_cycles": "0"},
            {"probes": -1},
            {"region_resources": [4000, 5000]},
            {"region_resources": ["4000"]},
            {"nodes": [{"label": "spire_1", "region": "Unknown"}]},
        ):
            with self.subTest(changes=changes):
                payload = dict(valid, **changes)
                with patch.object(CoreBridge, "_invoke", return_value=json.dumps(payload)):
                    with self.assertRaisesRegex(BridgeError, "Malformed"):
                        CoreBridge.__new__(CoreBridge).snapshot()
        with patch.object(CoreBridge, "_invoke", return_value=json.dumps(valid)):
            self.assertEqual(CoreBridge.__new__(CoreBridge).snapshot(), valid)

    def test_protocol_tag_cannot_hide_absent_resource_list(self):
        payload = {
            "protocol": "rustworld-zero-observer-v1",
            "policy_version": 3, "event_count": 1,
            "local_cycles": 0, "probes": 0,
            "regions": ["Air"], "nodes": [],
        }
        with patch.object(CoreBridge, "_invoke", return_value=json.dumps(payload)):
            with self.assertRaisesRegex(BridgeError, "Malformed"):
                CoreBridge.__new__(CoreBridge).snapshot()

    def test_probe_without_pre_o_refuses_before_consent(self):
        core = Core()
        ui = Harness(core)
        ui.last_snapshot = None
        Consent.on_prompt = lambda: self.fail("Consent must not open without O")
        ui.probe()
        self.assertEqual(core.probes, 0)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertIn("ingen gyldig", ui.status.value)

    def test_successful_probe_with_stale_valid_json_is_not_verified_o(self):
        core = Core()
        core.stale_after_probe = True
        ui = Harness(core)
        ui.probe()
        self.assertEqual(core.probes, 1)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertIsNone(ui.last_snapshot)
        self.assertIn("foreldet", ui.status.value)

if __name__ == "__main__":
    unittest.main()
