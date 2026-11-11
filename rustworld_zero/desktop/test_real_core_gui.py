"""Actual RustWorld Zero Core -> Tk observatory -> Core journal integration smoke.

Requires a built RustWorld Zero binary and virtual X display; never touches
existing worlds or opens a network port.
"""
from __future__ import annotations

import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
from core_bridge import CoreBridge


@unittest.skipUnless(
    os.environ.get("DISPLAY") and os.environ.get("RUSTWORLD_BIN"),
    "Real Core GUI requires DISPLAY and RUSTWORLD_BIN",
)
class RealCoreGuiSmoke(unittest.TestCase):
    def test_real_core_gui_roundtrip(self):
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "new-g3-world")
            bridge.initialize()
            initial = bridge.snapshot()
            self.assertEqual(initial["policy_version"], 3)
            self.assertGreaterEqual(len(initial["nodes"]), 4)
            ui = Observatory(bridge)
            ui.withdraw()
            try:
                ui.update_idletasks()
                self.assertEqual(len(ui.nodes.get_children()), len(initial["nodes"]))
                ui.capture()
                ui.step()
                after = bridge.snapshot()
                self.assertEqual(after["local_cycles"], initial["local_cycles"] + 1)
                self.assertIn("Endret projeksjon: True", ui.munin_text.get("1.0", "end"))
                ui.verify()
                self.assertIn("PASS", ui.status.get())
                ui.stop()
            finally:
                ui.close()
            self.assertIn("PASS", bridge.verify())



    def test_gui_o_is_read_only_k_is_core_mutation_cancel_is_neither(self):
        """O/K negative control: real GUI actions, real Rust Core, disposable G3 journal.

        The probe has a known Core energy cost. This is not evidence of I.
        """
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "oki-g3-world")
            bridge.initialize()
            before = bridge.snapshot()
            initial_verify = bridge.verify()
            ui = Observatory(bridge)
            ui.withdraw()
            try:
                ui.update_idletasks()
                ui.refresh()
                ui.verify()
                ui.capture()
                self.assertEqual(bridge.snapshot(), before)
                self.assertEqual(bridge.verify(), initial_verify)
                selected = ui.nodes.get_children()[0]
                target = str(ui.nodes.item(selected, "values")[0])
                ui.nodes.selection_set(selected)
                with patch("app.messagebox.askyesno", return_value=False):
                    ui.probe()
                self.assertEqual(bridge.verify(), initial_verify)
                self.assertEqual(bridge.snapshot(), before)
                with patch("app.messagebox.askyesno", return_value=True):
                    ui.probe()
                after = bridge.snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertEqual(after["probes"], before["probes"] + 1)
                self.assertEqual(after["local_cycles"], before["local_cycles"])
                self.assertEqual(after["dissipated_energy"], before["dissipated_energy"] + 1)
                old_energy = next(x["energy"] for x in before["nodes"] if x["label"] == target)
                new_energy = next(x["energy"] for x in after["nodes"] if x["label"] == target)
                self.assertEqual(new_energy, old_energy - 1)
                self.assertNotEqual(bridge.verify(), initial_verify)
                self.assertIn("PASS", bridge.verify())
            finally:
                ui.close()

    def test_real_core_auto_stops_when_readback_fails_after_commit(self):
        """Real G3 Core commits one step, then the UI loses O/readback.

        A failure to observe must not schedule another irreversible step.
        This injects a read failure, not a fake Core write or a physics result.
        """
        from app import Observatory
        from core_bridge import BridgeError

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "readback-loss-g3-world")
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            original_snapshot = bridge.snapshot
            reads = 0

            def interrupted_snapshot():
                nonlocal reads
                reads += 1
                if reads == 2:
                    raise BridgeError("synthetic O/readback channel unavailable")
                return original_snapshot()

            try:
                with patch.object(bridge, "snapshot", side_effect=interrupted_snapshot):
                    ui.start()
                after = bridge.snapshot()
                self.assertEqual(after["local_cycles"], before["local_cycles"] + 1)
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("O/readback channel unavailable", ui.status.get())
                self.assertIn("PASS", bridge.verify())
                ui.update_idletasks()
                self.assertEqual(bridge.snapshot(), after)
            finally:
                ui.close()


    def test_real_core_probe_readback_loss_cancels_pending_auto(self):
        """A committed K must not leave an automatic Core step scheduled.

        This uses a real Rust G3 journal and Tk widgets; only the readback
        failure is injected. It does not simulate the Core mutation.
        """
        from app import Observatory
        from core_bridge import BridgeError

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "probe-readback-g3-world")
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            try:
                selected = ui.nodes.get_children()[0]
                ui.nodes.selection_set(selected)
                ui.auto = True
                ui.timer = ui.after(60000, lambda: None)
                with patch("app.messagebox.askyesno", return_value=True):
                    with patch.object(
                        bridge, "snapshot",
                        side_effect=BridgeError("synthetic probe readback lost"),
                    ):
                        ui.probe()
                after = bridge.snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertEqual(after["probes"], before["probes"] + 1)
                self.assertEqual(after["local_cycles"], before["local_cycles"])
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("probe readback lost", ui.status.get())
                ui.update_idletasks()
                self.assertEqual(bridge.snapshot(), after)
                self.assertIn("PASS", bridge.verify())
            finally:
                ui.close()
            # A failed observer readback is not permission to replay K on
            # reopen. A new UI instance must see the already committed event.
            reopened_bridge = CoreBridge(binary, Path(root) / "probe-readback-g3-world")
            reopened_ui = Observatory(reopened_bridge)
            reopened_ui.withdraw()
            try:
                self.assertEqual(reopened_ui.last_snapshot, after)
                self.assertFalse(reopened_ui.auto)
                head_before_read_only = reopened_bridge.verify()
                reopened_ui.refresh()
                reopened_ui.capture()
                self.assertEqual(reopened_bridge.snapshot(), after)
                self.assertEqual(reopened_bridge.verify(), head_before_read_only)
            finally:
                reopened_ui.close()


    def test_modal_probe_cancel_cannot_run_pending_auto_tick(self):
        """A nested Tk event loop during K consent must not execute an auto T."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "modal-auto-g3-world")
            bridge.initialize()
            before = bridge.snapshot()
            original_head = bridge.verify()
            ui = Observatory(bridge)
            ui.withdraw()
            try:
                selected = ui.nodes.get_children()[0]
                ui.nodes.selection_set(selected)
                ui.auto = True
                # This pending callback would mutate Core if the modal dialog
                # re-entered Tk before the timer was canceled.
                ui.timer = ui.after(0, lambda: ui.step())

                def nested_modal(*_args):
                    ui.update()  # run the nested Tk loop as a real dialog can
                    self.assertFalse(ui.auto)
                    self.assertIsNone(ui.timer)
                    return False

                with patch("app.messagebox.askyesno", side_effect=nested_modal):
                    ui.probe()
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertEqual(bridge.snapshot(), before)
                self.assertEqual(bridge.verify(), original_head)
                self.assertIn("forblir stoppet", ui.status.get())
            finally:
                ui.close()



    def test_modal_initialize_cancel_cannot_run_pending_auto_tick(self):
        """A new-world dialog cannot allow an old world's pending Core step."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "existing-g3-world")
            bridge.initialize()
            before = bridge.snapshot()
            head_before = bridge.verify()
            ui = Observatory(bridge)
            ui.withdraw()
            try:
                ui.auto = True
                ui.timer = ui.after(0, lambda: ui.step())

                def nested_modal(*_args):
                    ui.update()
                    self.assertFalse(ui.auto)
                    self.assertIsNone(ui.timer)
                    return False

                with patch("app.messagebox.askyesno", side_effect=nested_modal):
                    ui.initialize()
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertEqual(bridge.snapshot(), before)
                self.assertEqual(bridge.verify(), head_before)
                self.assertIn("forblir stoppet", ui.status.get())
            finally:
                ui.close()

    def test_confirmed_initialize_existing_world_refuses_reset(self):
        """Refused init must not reuse a potentially stale observer projection."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "existing-g3-world")
            bridge.initialize()
            before = bridge.snapshot()
            head_before = bridge.verify()
            ui = Observatory(bridge)
            ui.withdraw()
            try:
                with patch("app.messagebox.askyesno", return_value=True):
                    ui.initialize()
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("NEI:", ui.status.get())
                self.assertEqual(bridge.snapshot(), before)
                self.assertEqual(bridge.verify(), head_before)
            finally:
                ui.close()

    def test_real_core_stale_successful_json_cannot_authorize_next_step(self):
        """A syntactically valid cached observer response is not fresh O."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "stale-readback-g3-world")
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            original_snapshot = bridge.snapshot
            try:
                # Both reads look successful and protocol-correct, but are
                # cached from before the real Rust Core journal mutation.
                with patch.object(bridge, "snapshot", return_value=before):
                    ui.start()
                after = original_snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertEqual(after["local_cycles"], before["local_cycles"] + 1)
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("foreldet", ui.status.get())
                ui.update_idletasks()
                self.assertEqual(original_snapshot(), after)
                self.assertIn("PASS", bridge.verify())
            finally:
                ui.close()

    def test_real_core_k_stale_successful_json_is_not_verified_o(self):
        """One actual K may commit while an old valid JSON is returned."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "stale-k-g3-world")
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            original_snapshot = bridge.snapshot
            try:
                selected = ui.nodes.get_children()[0]
                ui.nodes.selection_set(selected)
                ui.auto = True
                ui.timer = ui.after(60000, lambda: None)
                with patch("app.messagebox.askyesno", return_value=True):
                    with patch.object(bridge, "snapshot", return_value=before):
                        ui.probe()
                after = original_snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertEqual(after["probes"], before["probes"] + 1)
                self.assertEqual(after["local_cycles"], before["local_cycles"])
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("foreldet", ui.status.get())
                self.assertIn("PASS", bridge.verify())
                ui.update_idletasks()
                self.assertEqual(original_snapshot(), after)
            finally:
                ui.close()

    def test_real_core_inflated_t_counter_rejected_by_replay(self):
        """Forged preflight T count must fail before any new Core event."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "forged-t-counter-g3")
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            actual_snapshot = bridge.snapshot

            def forged_snapshot():
                obj = actual_snapshot()
                obj["event_count"] += 3
                return obj

            try:
                with patch.object(bridge, "snapshot", side_effect=forged_snapshot):
                    ui.start()
                after = actual_snapshot()
                self.assertEqual(after["event_count"], before["event_count"])
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("disagrees", ui.status.get())
                self.assertIn("PASS", bridge.verify())
                ui.update_idletasks()
                self.assertEqual(actual_snapshot(), after)
            finally:
                ui.close()

    def test_real_core_inflated_k_counter_rejected_by_exact_delta(self):
        """A real K commits once, but an inflated observer count is refused."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "forged-k-counter-g3")
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            actual_snapshot = bridge.snapshot

            def forged_snapshot():
                obj = actual_snapshot()
                obj["event_count"] += 3
                return obj

            try:
                selected = ui.nodes.get_children()[0]
                ui.nodes.selection_set(selected)
                with patch("app.messagebox.askyesno", return_value=True):
                    with patch.object(bridge, "snapshot", side_effect=forged_snapshot):
                        ui.probe()
                after = actual_snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertEqual(after["probes"], before["probes"] + 1)
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("foreldet", ui.status.get())
                self.assertIn("PASS", bridge.verify())
                self.assertEqual(actual_snapshot(), after)
            finally:
                ui.close()

    def test_real_core_matching_count_but_forged_t_content_is_not_o(self):
        """Forged preflight node energy must fail before any Core event."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "forged-t-content-g3")
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            actual_snapshot = bridge.snapshot

            def forged_snapshot():
                obj = actual_snapshot()
                obj["nodes"][0]["energy"] += 7
                return obj

            try:
                with patch.object(bridge, "snapshot", side_effect=forged_snapshot):
                    ui.start()
                after = actual_snapshot()
                self.assertEqual(after["event_count"], before["event_count"])
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("disagrees", ui.status.get())
                self.assertIn("PASS", bridge.verify())
                self.assertEqual(actual_snapshot(), after)
            finally:
                ui.close()

    def test_real_core_matching_count_but_forged_k_content_is_not_o(self):
        """A real single K with fabricated post-K energy is not verified O."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            bridge = CoreBridge(binary, Path(root) / "forged-k-content-g3")
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            actual_snapshot = bridge.snapshot

            def forged_snapshot():
                obj = actual_snapshot()
                obj["nodes"][0]["energy"] += 7
                return obj

            try:
                selected = ui.nodes.get_children()[0]
                ui.nodes.selection_set(selected)
                with patch("app.messagebox.askyesno", return_value=True):
                    with patch.object(bridge, "snapshot", side_effect=forged_snapshot):
                        ui.probe()
                after = actual_snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertEqual(after["probes"], before["probes"] + 1)
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("disagrees", ui.status.get())
                self.assertIn("PASS", bridge.verify())
                self.assertEqual(actual_snapshot(), after)
            finally:
                ui.close()

    def test_real_core_interleaved_second_writer_t_cannot_be_attributed_to_ui(self):
        """One GUI T plus another writer's T is not one GUI-owned event."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            world = Path(root) / "interleaved-t-g3"
            bridge = CoreBridge(binary, world)
            other = CoreBridge(binary, world)
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            actual_step = bridge.step_if_head

            def interleaved_step(expected_head):
                actual_step(expected_head)
                other.step(1)

            try:
                with patch.object(bridge, "step_if_head", side_effect=interleaved_step):
                    ui.start()
                after = bridge.snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 2)
                self.assertEqual(after["local_cycles"], before["local_cycles"] + 2)
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("foreldet", ui.status.get())
                self.assertIn("PASS", bridge.verify())
            finally:
                ui.close()

    def test_real_core_interleaved_second_writer_k_cannot_be_attributed_to_ui(self):
        """One GUI K plus another writer's T must not be a verified single K."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            world = Path(root) / "interleaved-k-g3"
            bridge = CoreBridge(binary, world)
            other = CoreBridge(binary, world)
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            actual_probe = bridge.probe_if_head

            def interleaved_probe(target, strength, expected_head):
                actual_probe(target, strength, expected_head)
                other.step(1)

            try:
                selected = ui.nodes.get_children()[0]
                ui.nodes.selection_set(selected)
                with patch("app.messagebox.askyesno", return_value=True):
                    with patch.object(bridge, "probe_if_head", side_effect=interleaved_probe):
                        ui.probe()
                after = bridge.snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 2)
                self.assertEqual(after["probes"], before["probes"] + 1)
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.timer)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("foreldet", ui.status.get())
                self.assertIn("PASS", bridge.verify())
            finally:
                ui.close()

    def test_c26_other_writer_after_preflight_before_t_is_rejected_by_core(self):
        """A second writer wins after preflight; GUI must commit zero T."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            world = Path(root) / "c26-preflight-t"
            bridge, other = CoreBridge(binary, world), CoreBridge(binary, world)
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            actual = bridge.step_if_head

            def raced(expected_head):
                other.step(1)  # deterministic barrier after GUI preflight
                return actual(expected_head)

            try:
                with patch.object(bridge, "step_if_head", side_effect=raced):
                    ui.start()
                after = bridge.snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertEqual(after["local_cycles"], before["local_cycles"] + 1)
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("stale expected journal head", ui.status.get())
                self.assertIn("PASS", bridge.verify())
            finally:
                ui.close()

    def test_c26_other_writer_after_preflight_before_k_is_rejected_by_core(self):
        """K consent and preflight do not permit a stale conditional probe."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            world = Path(root) / "c26-preflight-k"
            bridge, other = CoreBridge(binary, world), CoreBridge(binary, world)
            bridge.initialize()
            before = bridge.snapshot()
            ui = Observatory(bridge)
            ui.withdraw()
            actual = bridge.probe_if_head

            def raced(target, strength, expected_head):
                other.step(1)
                return actual(target, strength, expected_head)

            try:
                selected = ui.nodes.get_children()[0]
                ui.nodes.selection_set(selected)
                with patch("app.messagebox.askyesno", return_value=True):
                    with patch.object(bridge, "probe_if_head", side_effect=raced):
                        ui.probe()
                after = bridge.snapshot()
                self.assertEqual(after["event_count"], before["event_count"] + 1)
                self.assertEqual(after["probes"], before["probes"])
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("stale expected journal head", ui.status.get())
                self.assertIn("PASS", bridge.verify())
            finally:
                ui.close()

    def test_c26_other_writer_between_auto_ticks_cannot_trigger_extra_gui_t(self):
        """Previously verified O becomes stale while an auto timer is pending."""
        from app import Observatory

        binary = Path(os.environ["RUSTWORLD_BIN"])
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            world = Path(root) / "c26-auto-gap"
            bridge, other = CoreBridge(binary, world), CoreBridge(binary, world)
            bridge.initialize()
            ui = Observatory(bridge)
            ui.withdraw()
            try:
                ui.start()
                self.assertTrue(ui.auto)
                after_first = bridge.snapshot()
                other.step(1)
                ui._tick()  # emulate pending scheduled timer deterministically
                after = bridge.snapshot()
                self.assertEqual(after["event_count"], after_first["event_count"] + 1)
                self.assertFalse(ui.auto)
                self.assertIsNone(ui.last_snapshot)
                self.assertIn("disagrees", ui.status.get())
                self.assertIn("PASS", bridge.verify())
            finally:
                ui.close()

if __name__ == "__main__":
    unittest.main()
