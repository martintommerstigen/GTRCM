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


if __name__ == "__main__":
    unittest.main()
