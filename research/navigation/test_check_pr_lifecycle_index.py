"""Negative tests for the dated PR lifecycle index validator."""
import copy
import json
import unittest
from pathlib import Path
from check_pr_lifecycle_index import validate

HERE = Path(__file__).resolve().parent


class LifecycleIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = json.loads((HERE / "2026-11-12_EIK_PR_LIFECYCLE_INDEX.json").read_text(encoding="utf-8"))
        cls.inventory = json.loads((HERE / "2026-11-11_EIK_OWNER_REPOS_AND_BRANCH_TIPS.json").read_text(encoding="utf-8"))

    def test_current_snapshot(self):
        self.assertEqual([], validate(self.index, self.inventory))

    def test_duplicate_pr_rejected(self):
        index = copy.deepcopy(self.index)
        index["repositories"][0]["pull_requests"].append(copy.deepcopy(index["repositories"][0]["pull_requests"][0]))
        self.assertTrue(validate(index, self.inventory))

    def test_false_merged_flag_rejected(self):
        index = copy.deepcopy(self.index)
        index["repositories"][0]["pull_requests"][0]["merged"] = True
        self.assertTrue(validate(index, self.inventory))

    def test_wrong_branch_tip_comparison_rejected(self):
        index = copy.deepcopy(self.index)
        p = index["repositories"][0]["pull_requests"][0]
        p["pr_head_matches_branch_tip"] = not p["pr_head_matches_branch_tip"]
        self.assertTrue(validate(index, self.inventory))

    def test_stale_branch_count_rejected(self):
        index = copy.deepcopy(self.index)
        index["repositories"][0]["summary"]["branch_count"] += 1
        self.assertTrue(validate(index, self.inventory))

    def test_private_repo_missing_rejected(self):
        index = copy.deepcopy(self.index)
        index["repositories"] = index["repositories"][1:]
        self.assertTrue(validate(index, self.inventory))

    def test_wrong_pr_url_rejected(self):
        index = copy.deepcopy(self.index)
        index["repositories"][0]["pull_requests"][0]["url"] = "https://example.invalid"
        self.assertTrue(validate(index, self.inventory))


if __name__ == "__main__":
    unittest.main()
