import copy
import unittest
from check_routing_fixture import check

A = {"repository": "martintommerstigen/GTRCM", "ref": "main", "path": "README.md", "blob_sha": "a" * 40}
INV = {"repositories": [{"full_name": A["repository"], "branch_count": 1, "branches": [{"name": "main"}]}], "selected_source_file_anchors": [A]}
FIX = {"tasks": [{"id": "S01", "canonical": {"repository": A["repository"], "ref": "main", "path": "README.md", "blob_sha_snapshot": "a" * 40}}], "grading": {"denominator": 1}}


class TestRouting(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(check(INV, FIX)["status"], "PASS")

    def test_wrong_branch(self):
        x = copy.deepcopy(FIX)
        x["tasks"][0]["canonical"]["ref"] = "missing"
        self.assertEqual(check(INV, x)["status"], "FAIL")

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


if __name__ == "__main__":
    unittest.main()
