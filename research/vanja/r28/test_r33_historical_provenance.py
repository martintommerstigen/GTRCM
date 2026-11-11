"""R33 historical provenance regression gate (metadata only, NOT physics verification)."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAIMS = ROOT / "r28" / "claims.json"
INVENTORY = ROOT / "r33" / "2026-11-11_GTRCM_BRANCH_INVENTORY_293.json"


class R33HistoricalProvenance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.claims = json.loads(CLAIMS.read_text(encoding="utf-8"))["claims"]
        cls.by_id = {x["id"]: x for x in cls.claims}
        cls.inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))

    def test_vilde_zip_recovery_supersedes_stale_r29(self):
        self.assertNotIn("R29-C25-VILDE-ZIP-ARTIFACT-GAP", self.by_id)
        entry = self.by_id["R32-C25-VILDE-ZIP-REPRODUCED"]
        self.assertEqual(entry["state"], "tested-simulated")
        self.assertTrue(any("R32D_VILDE_ORIGINAL_ZIP_REPRODUKSJON" in s["path"]
                            for s in entry["sources"]))
        self.assertTrue(any("not uploaded" in s.lower() or "not mirrored" in s.lower()
                            for s in entry["limitations"]))

    def test_cfs_regular_no_go_stays_sector_limited(self):
        entry = self.by_id["R33-C31-CFS-REGULARITY-NOT-TIME-SELECTOR"]
        self.assertEqual(entry["kind"], "historical-math")
        self.assertEqual(entry["state"], "research")
        self.assertTrue(any("R47_REGULARITET" in s["path"] for s in entry["sources"]))
        self.assertTrue(any("not a no-go for full cfs" in s.lower()
                            for s in entry["limitations"]))
        self.assertTrue(any("causal-structure" in s["url"]
                            for s in entry["external_prior_art"]))

    def test_no_first_claim_preserves_october_10_and_13_priority(self):
        entry = self.by_id["R33-C32-STATIC-NO-FIRST-REPERTOIRE-BOUNDARY"]
        paths = [s["path"] for s in entry["sources"]]
        self.assertIn("reconstruction/GTRCM_2026-10-10_MINA_SAMLET.md", paths)
        self.assertIn("reconstruction/GTRCM_2026-10-10_H1_KORRIGERING.md", paths)
        self.assertIn("GTRCM_HELHET/00_GTRCM_SOM_HELHET.md", paths)
        self.assertTrue(any("not verified May/June" in s for s in entry["limitations"]))

    def test_branch_inventory_is_paged_and_not_misreported_as_read(self):
        data = self.inventory
        self.assertEqual(data["branch_count"], 293)
        self.assertEqual([p["count"] for p in data["pages"]], [100, 100, 93, 0])
        self.assertEqual(len(data["branches"]), 293)
        self.assertEqual(data["complete_branch_histories_read"], 0)
        names = [b["name"] for b in data["branches"]]
        self.assertEqual(len(set(names)), 293)
        for b in data["branches"]:
            self.assertRegex(b["sha"], r"^[0-9a-f]{40}$")
        self.assertEqual(data["baseline_inventory"]["branch_count"], 291)

    def test_changed_tips_have_sha_pinned_tree_metadata(self):
        data = self.inventory
        self.assertEqual(len(data["deltas"]), 3)
        self.assertEqual(data["delta_tree_refreshed_count"], 3)
        changed = {x["name"] for x in data["deltas"]}
        by_name = {x["name"]: x for x in data["branches"]}
        for name in changed:
            entry = by_name[name]
            self.assertTrue(entry["tree_indexed"])
            self.assertFalse(entry["tree_truncated"])
            self.assertGreater(entry["files_total"], 0)
            self.assertRegex(entry["tree_sha"], r"^[0-9a-f]{40}$")
            self.assertTrue(entry["relevant_paths"])
        self.assertIn("integration/eik-rustworld-zero-desktop-2026-11-10", changed)


if __name__ == "__main__":
    unittest.main()
