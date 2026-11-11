"""Fail-closed O/K controls without a graphical display or real Core journal.

A successful Core step followed by failed readback is an uncertain mutation,
not permission to continue automatic steps. This is a desktop safety regression,
not an O/K/I physics experiment. Historical gate: Eik C16, Rolf O/K/I,
Kaja dynamic observability and Neo's Core-owned journal.
"""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parent))
import ast
from core_bridge import BridgeError

# The first offline CI phase intentionally lacks tkinter. Compile the actual
# Observatory control methods from their source AST, without importing Tk.
# Separate Xvfb smoke tests cover the real Tk class and Rust Core UI path.
source = ast.parse((Path(__file__).parent / "app.py").read_text(encoding="utf-8"))
class_node = next(node for node in source.body if isinstance(node, ast.ClassDef) and node.name == "Observatory")
methods = {"refresh", "step", "start", "_tick", "stop"}
selected = [node for node in class_node.body if isinstance(node, ast.FunctionDef) and node.name in methods]
assert {node.name for node in selected} == methods
namespace = {"BridgeError": BridgeError}
exec(compile(ast.fix_missing_locations(ast.Module(body=selected, type_ignores=[])), str(Path(__file__).parent / "app.py"), "exec"), namespace)

class Observatory:
    refresh = namespace["refresh"]
    step = namespace["step"]
    start = namespace["start"]
    _tick = namespace["_tick"]
    stop = namespace["stop"]


class Status:
    def __init__(self):
        self.value = ""

    def set(self, value):
        self.value = value


class FakeCore:
    world = Path("/tmp/rustworld-test-only-no-file-access")

    def __init__(self):
        self.steps = 0
        self.reads = 0
        self.unreadable = False
        self.fail_after_step = False
        self.stale_after_step = False

    def snapshot(self):
        self.reads += 1
        if self.unreadable:
            raise BridgeError("synthetic observer channel lost")
        reported = self.steps - 1 if self.stale_after_step and self.steps > 0 else self.steps
        return {
            "nodes": [],
            "regions": [],
            "policy_version": 3,
            "event_count": reported,
            "local_cycles": reported,
        }

    def require_replay_count(self, snapshot):
        if snapshot["event_count"] != self.steps:
            raise BridgeError("Observer count disagrees with replayed Core journal")
        return f"{self.steps:064x}"

    def step_if_head(self, expected_head):
        if expected_head != f"{self.steps:064x}":
            raise BridgeError("stale expected journal head; no event appended")
        self.step(1)

    def step(self, count):
        assert count == 1
        self.steps += 1
        if self.fail_after_step:
            self.unreadable = True


class HeadlessHarness:
    """Invoke the actual Observatory control methods with inert Tk adapters."""

    def __init__(self, core):
        self.bridge = core
        self.status = Status()
        self.auto = False
        self.timer = None
        self.last_snapshot = None
        self.scheduled = []
        self.cancelled = []

    def _render(self, snapshot):
        pass

    def _error(self, exc):
        self.status.set("NEI: " + str(exc)[:250])

    def refresh(self):
        return Observatory.refresh(self)

    def step(self):
        return Observatory.step(self)

    def start(self):
        return Observatory.start(self)

    def stop(self):
        return Observatory.stop(self)

    def _tick(self):
        return Observatory._tick(self)

    def after(self, milliseconds, callback):
        self.scheduled.append((milliseconds, callback))
        return "pending"

    def after_cancel(self, token):
        self.cancelled.append(token)


class ObservationFailureGate(unittest.TestCase):
    def test_start_refuses_unreadable_core_before_first_mutation(self):
        core = FakeCore()
        core.unreadable = True
        ui = HeadlessHarness(core)
        ui.start()
        self.assertEqual(core.steps, 0)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertEqual(ui.scheduled, [])
        self.assertIsNone(ui.last_snapshot)
        self.assertIn("NEI:", ui.status.value)

    def test_auto_stops_after_committed_step_with_failed_readback(self):
        core = FakeCore()
        core.fail_after_step = True
        ui = HeadlessHarness(core)
        ui.start()
        self.assertEqual(core.steps, 1)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertEqual(ui.scheduled, [])
        self.assertIsNone(ui.last_snapshot)
        self.assertIn("observer channel lost", ui.status.value)
        # A later tick must not retry a possibly committed Core operation.
        ui._tick()
        self.assertEqual(core.steps, 1)

    def test_manual_step_failure_cancels_existing_auto_timer(self):
        core = FakeCore()
        core.fail_after_step = True
        ui = HeadlessHarness(core)
        ui.auto = True
        ui.timer = "pending"
        ui.last_snapshot = core.snapshot()
        self.assertFalse(ui.step())
        self.assertEqual(core.steps, 1)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertEqual(ui.cancelled, ["pending"])

    def test_successful_start_still_schedules_one_next_tick(self):
        core = FakeCore()
        ui = HeadlessHarness(core)
        ui.start()
        self.assertEqual(core.steps, 1)
        self.assertTrue(ui.auto)
        self.assertEqual(len(ui.scheduled), 1)
        self.assertEqual(ui.scheduled[0][0], 1200)
        self.assertEqual(ui.timer, "pending")
        ui.stop()
        self.assertFalse(ui.auto)
        self.assertEqual(ui.cancelled, ["pending"])


    def test_manual_step_requires_prior_observation(self):
        core = FakeCore()
        ui = HeadlessHarness(core)
        ui.auto = True
        ui.timer = "pending"
        self.assertFalse(ui.step())
        self.assertEqual(core.steps, 0)
        self.assertFalse(ui.auto)
        self.assertEqual(ui.cancelled, ["pending"])
        self.assertIn("ingen gyldig", ui.status.value)

    def test_valid_but_stale_readback_after_commit_stops_auto(self):
        core = FakeCore()
        core.stale_after_step = True
        ui = HeadlessHarness(core)
        ui.start()
        self.assertEqual(core.steps, 1)
        self.assertFalse(ui.auto)
        self.assertIsNone(ui.timer)
        self.assertIsNone(ui.last_snapshot)
        self.assertEqual(ui.scheduled, [])
        self.assertIn("foreldet", ui.status.value)
        ui._tick()
        self.assertEqual(core.steps, 1)

if __name__ == "__main__":
    unittest.main()
