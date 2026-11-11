import unittest
import tempfile
from pathlib import Path
from decimal import Decimal
from egil_r27_witness_gate import EXPECTED, check_raw, original_guard_reproduction, validate_report, witness_in_rows


def row(t, tau, sigma, phi=0):
    return {"t": Decimal(t), "tau": Decimal(tau), "sigma": Decimal(sigma), "phi": Decimal(phi)}


def report(diff=False):
    conditions = []
    for i, (label, (_, md5)) in enumerate(EXPECTED.items()):
        s2 = 2 if diff and i < 2 else 1
        conditions.append({
            "condition": label, "source_md5": md5,
            "tau_steps_by_lab_order": {"positive": 1, "zero": 1, "negative": 0},
            "largest_equal_tau_sigma_discrepancy": {
                "tau": "0", "t_a": 0, "t_b": 1,
                "sigma_a": 1, "sigma_b": s2,
                "sigma_percent_diff_from_min": 100 if s2 == 2 else 0,
                "heuristic_z_5percent": 8.94427190999916 if s2 == 2 else 0,
            },
        })
    return {"status": "PASS", "source_doi": "10.5281/zenodo.19651064", "conditions": conditions}


class R27WitnessGate(unittest.TestCase):
    def test_old_guard_false_positive_for_identical_shapes(self):
        r = report(diff=False)
        self.assertTrue(original_guard_reproduction(r["conditions"]))
        with self.assertRaisesRegex(ValueError, "too weak"):
            validate_report(r)

    def test_positive_synthetic_two_condition_witness(self):
        r = report(diff=True)
        self.assertEqual(validate_report(r), ["V0", "V03"])

    def test_one_condition_not_sufficient(self):
        r = report(diff=True)
        r["conditions"][1]["largest_equal_tau_sigma_discrepancy"]["sigma_b"] = 1
        r["conditions"][1]["largest_equal_tau_sigma_discrepancy"]["sigma_percent_diff_from_min"] = 0
        r["conditions"][1]["largest_equal_tau_sigma_discrepancy"]["heuristic_z_5percent"] = 0
        with self.assertRaisesRegex(ValueError, "too weak"):
            validate_report(r)

    def test_report_hash_metadata_mismatch(self):
        r = report(diff=True)
        r["conditions"][0]["source_md5"] = "0" * 32
        with self.assertRaisesRegex(ValueError, "hash metadata mismatch"):
            validate_report(r)

    def test_fabricated_percentage_rejected(self):
        r = report(diff=True)
        r["conditions"][0]["largest_equal_tau_sigma_discrepancy"]["sigma_percent_diff_from_min"] = 99
        with self.assertRaisesRegex(ValueError, "percentage contradicts"):
            validate_report(r)

    def test_raw_bytes_reject_forged_md5(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / EXPECTED["V0"][0]).write_text("t\\ttau\\tphi\\tsigma\\n0\\t1\\t0\\t1\\n")
            with self.assertRaisesRegex(ValueError, "source MD5 mismatch"):
                check_raw(d)

    def test_equal_tau_requires_distinct_sigma(self):
        same = [row("0", "1", "2"), row("1", "1", "2"), row("2", "2", "2")]
        changed = [row("0", "1", "2"), row("1", "1", "3"), row("2", "2", "2")]
        self.assertEqual(witness_in_rows(same), [])
        self.assertEqual(len(witness_in_rows(changed)), 1)


if __name__ == "__main__":
    unittest.main()
