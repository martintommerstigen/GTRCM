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
