"""Real Tk widget smoke under a virtual X display (no Greg install claim)."""
from __future__ import annotations

import os
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).parent))
from core_bridge import CoreBridge
from test_desktop import FAKE_CORE


@unittest.skipUnless(os.environ.get("DISPLAY"), "GUI display unavailable")
class GuiSmoke(unittest.TestCase):
    def test_offline_hugin_banner_separates_unverified_and_byte_pinned(self):
        from hugin_v2_viewer import build_window
        from observer_export_v2 import project
        from test_observer_export_v2 import sample

        report = project(sample(), "a" * 64)
        for pinned, expected in (
            (False, "UBEKREFTET KILDE"),
            (True, "EKSTERN SHA-256 PIN MATCHET"),
        ):
            with self.subTest(pinned=pinned):
                root = build_window(report, "b" * 64, pinned=pinned)
                root.withdraw()
                try:
                    root.update_idletasks()
                    labels = [
                        widget.cget("text") for widget in root.winfo_children()
                        if widget.winfo_class() == "TLabel"
                    ]
                    self.assertTrue(
                        any(expected in label for label in labels),
                        f"Missing trust-boundary banner: {expected}",
                    )
                    self.assertTrue(
                        any("ingen Core-/forfatterattest" in label for label in labels)
                        if pinned else
                        any("selvkonsistent forfalsket" in label for label in labels)
                    )
                finally:
                    root.destroy()

    def test_core_to_hugin_to_munin_start_stop(self):
        from app import Observatory
        with tempfile.TemporaryDirectory(dir=str(Path.home())) as root:
            home = Path(root)
            core = home / "fake_core"
            core.write_text(FAKE_CORE.replace("#!PYTHON", "#!" + sys.executable))
            core.chmod(0o700)
            bridge = CoreBridge(core, home / "world")
            bridge.initialize()
            ui = Observatory(bridge)
            ui.withdraw()
            try:
                ui.update_idletasks()
                self.assertEqual(len(ui.nodes.get_children()), 1)
                self.assertIn("Air", ui.regions_text.get("1.0", "end"))
                ui.capture()
                ui.start()  # exactly one Core step, next scheduled
                ui.stop()   # cancel future ticks
                self.assertFalse(ui.auto)
                self.assertEqual(bridge.snapshot()["event_count"], 2)
                self.assertIn("Endret projeksjon: True", ui.munin_text.get("1.0", "end"))
            finally:
                ui.close()


if __name__ == "__main__":
    unittest.main()
