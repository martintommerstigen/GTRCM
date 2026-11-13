import copy
import unittest
from check_routing_fixture import check

A = {"repository": "martintommerstigen/GTRCM", "ref": "main", "path": "README.md", "blob_sha": "a" * 40}
INV = {"repositories": [{"full_name": A["repository"], "branch_count": 1, "branches": [{"name": "main", "head_sha": "c" * 40}]}], "selected_source_file_anchors": [A]}
FIX = {"tasks": [{"id": "S01", "canonical": {"repository": A["repository"], "ref": "main", "path": "README.md", "blob_sha_snapshot": "a" * 40, "url": "https://github.com/martintommerstigen/GTRCM/blob/main/README.md"}}], "grading": {"denominator": 1}}


class TestRouting(unittest.TestCase):
    def test_empty_inventory_and_fixture_fail_closed(self):
        self.assertEqual(check({}, {"tasks": [], "grading": {"denominator": 0}})["status"], "FAIL")

    def test_duplicate_repository_records(self):
        inv = copy.deepcopy(INV)
        inv["repositories"].append(copy.deepcopy(inv["repositories"][0]))
        self.assertEqual(check(inv, FIX)["status"], "FAIL")

    def test_blank_branch_name(self):
        inv = copy.deepcopy(INV)
        inv["repositories"][0]["branches"][0]["name"] = ""
        self.assertEqual(check(inv, FIX)["status"], "FAIL")

    def test_noncanonical_source_path(self):
        x = copy.deepcopy(FIX)
        x["tasks"][0]["canonical"]["path"] = "../README.md"
        x["tasks"][0]["canonical"]["url"] = "https://github.com/martintommerstigen/GTRCM/blob/main/../README.md"
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_positive(self):
        self.assertEqual(check(INV, FIX)["status"], "PASS")

    def test_wrong_url_target(self):
        x = copy.deepcopy(FIX)
        x["tasks"][0]["canonical"]["url"] = "https://github.com/martintommerstigen/GTRCM/blob/main/WRONG.md"
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_external_url(self):
        x = copy.deepcopy(FIX)
        x["tasks"][0]["canonical"]["url"] = "https://example.invalid/martintommerstigen/GTRCM/blob/main/README.md"
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_missing_url(self):
        x = copy.deepcopy(FIX)
        del x["tasks"][0]["canonical"]["url"]
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_wrong_branch(self):
        x = copy.deepcopy(FIX)
        x["tasks"][0]["canonical"]["ref"] = "missing"
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_same_path_existing_branch_is_not_same_source(self):
        inv = copy.deepcopy(INV)
        inv["repositories"][0]["branch_count"] = 2
        inv["repositories"][0]["branches"].append({"name": "other", "head_sha": "d" * 40})
        inv["selected_source_file_anchors"].append({"repository": A["repository"], "ref": "other", "path": A["path"], "blob_sha": "b" * 40})
        task = copy.deepcopy(FIX)
        task["tasks"][0]["canonical"]["ref"] = "other"
        task["tasks"][0]["canonical"]["url"] = "https://github.com/martintommerstigen/GTRCM/blob/other/README.md"
        self.assertEqual(check(inv, task)["status"], "FAIL")

    def test_wrong_sha(self):
        x = copy.deepcopy(FIX)
        x["tasks"][0]["canonical"]["blob_sha_snapshot"] = "b" * 40
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_duplicate_task(self):
        x = copy.deepcopy(FIX)
        x["tasks"].append(copy.deepcopy(x["tasks"][0]))
        x["grading"]["denominator"] = 2
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_negative_control_equal_positive(self):
        x = copy.deepcopy(FIX)
        x["tasks"][0]["negative_control"] = {"repository": A["repository"], "ref": "main", "path": "README.md"}
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_branch_count_mismatch(self):
        x = copy.deepcopy(INV)
        x["repositories"][0]["branch_count"] = 2
        self.assertEqual(check(x, FIX)["status"], "FAIL")

    def test_stale_fixture_summary_branch_count(self):
        x = copy.deepcopy(FIX)
        x["scope"] = {"inventory_snapshot_branch_counts": {"GTRCM": 2}}
        self.assertEqual(check(INV, x)["status"], "FAIL")

    def test_correct_fixture_summary_branch_count(self):
        x = copy.deepcopy(FIX)
        x["scope"] = {"inventory_snapshot_branch_counts": {"GTRCM": 1}}
        self.assertEqual(check(INV, x)["status"], "PASS")

    def test_malformed_tip_sha(self):
        x = copy.deepcopy(INV)
        x["repositories"][0]["branches"][0]["head_sha"] = "not-a-sha"
        self.assertEqual(check(x, FIX)["status"], "FAIL")

    def test_malformed_anchor_sha(self):
        x = copy.deepcopy(INV)
        x["selected_source_file_anchors"][0]["blob_sha"] = "not-a-sha"
        self.assertEqual(check(x, FIX)["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
