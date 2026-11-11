import unittest
from audit_b203_report import audit, EXPECTED_CLASSES, TARGET


def fixture():
    ladder = {k: {"classes": v, "conflict_classes": 4 if int(k) <= 4 else 0, "conflict_free": int(k) > 4, "max_targets": 2 if int(k) <= 4 else 1} for k, v in EXPECTED_CLASSES.items()}
    details = []
    for i in range(4):
        a = {"exact_counts": {TARGET: 4, "other": i + 1}, "cap2": "same"}
        b = {"exact_counts": {TARGET: 6, "other": i + 1}, "cap2": "same"}
        details.append({"response_groups": {"a": [a], "b": [b]}})
    return {"transitions_le12": 1793, "shell12_cap2_conflict_classes": 4, "cap_ladder_le12": ladder, "selective_cap5_repair_le12": {"classes": 1650, "conflict_classes": 0}, "shell12_conflict_details": details, "epistemic_caution": ["Radius is not physical scale"]}


class B203AuditTests(unittest.TestCase):
    def test_consistent_fixture(self):
        self.assertTrue(all(audit(fixture()).values()))

    def test_detects_false_global_conflict_free(self):
        x = fixture(); x["cap_ladder_le12"]["5"]["conflict_classes"] = 1
        self.assertFalse(audit(x)["cap_ladder_conflicts"])

    def test_detects_wrong_pair(self):
        x = fixture(); x["shell12_conflict_details"][0]["response_groups"]["b"][0]["exact_counts"][TARGET] = 4
        self.assertFalse(audit(x)["target_multiplicities_4_6"])
        self.assertFalse(audit(x)["cap4_alias_cap5_split"])

    def test_detects_other_role_mismatch(self):
        x = fixture(); x["shell12_conflict_details"][1]["response_groups"]["b"][0]["exact_counts"]["other"] = 99
        self.assertFalse(audit(x)["other_role_counts_equal"])


if __name__ == "__main__":
    unittest.main()
