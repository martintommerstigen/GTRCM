import copy
import hashlib
import json
import math
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import sys

from egil_r27_raw_report_binding import verify_binding


def synthetic_fixture(directory, *, no_difference=False):
    expected = {}
    conditions = []
    for label in ("V0", "V03", "V06", "V09", "V1"):
        filename = f"Fig2Fig3{label}.dat"
        # An explicitly synthetic three-contact source, not Zenodo data.
        sigmas = [1, 1 if no_difference else 2, 2]
        content = "t\ttau\tphi\tsigma\n" + "".join(
            f"{t}\t{tau}\t{phi}\t{sigma}\n" for t, tau, phi, sigma in zip([0, 1, 2], [1, 1, 2], [10, 11, 12], sigmas)
        )
        raw = content.encode()
        (Path(directory) / filename).write_bytes(raw)
        digest = hashlib.md5(raw).hexdigest()
        expected[label] = (filename, digest)
        h = abs(sigmas[0] - sigmas[1]) / (0.05 * math.hypot(sigmas[0], sigmas[1]))
        pair = {
            "tau": "1", "t_a": 0.0, "t_b": 1.0,
            "sigma_a": float(sigmas[0]), "sigma_b": float(sigmas[1]),
            "phi_a": 10.0, "phi_b": 11.0,
            "sigma_ratio_max_min": float(max(sigmas[:2]) / min(sigmas[:2])),
            "sigma_percent_diff_from_min": 100 * abs(sigmas[0] - sigmas[1]) / min(sigmas[:2]),
            "heuristic_z_5percent": h,
        }
        conditions.append({
            "condition": label, "source_md5": digest, "n_samples": 3,
            "t_min": 0.0, "t_max": 2.0,
            "tau_min": 1.0, "tau_max": 2.0, "tau_net_change": 1.0,
            "net_clock_rate_tau_per_ms": 0.5,
            "relative_net_clock_rate_to_V0": 1.0,
            "tau_steps_by_lab_order": {"positive": 1, "zero": 1, "negative": 0},
            "n_equal_tau_groups": 1,
            "n_equal_tau_pairs_with_positive_sigma": 1,
            "largest_equal_tau_sigma_discrepancy": pair,
            "largest_three_discrepancies": [copy.deepcopy(pair)],
        })
    return {"status": "PASS", "source_doi": "10.5281/zenodo.19651064", "conditions": conditions}, expected


class BindingRegression(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.report, self.expected = synthetic_fixture(self.tmp.name)

    def verify(self, report=None):
        return verify_binding(self.report if report is None else report, self.tmp.name, self.expected)

    def test_valid_synthetic_report_matches_all_five_raw_files(self):
        self.assertEqual(self.verify()["conditions_bound"], 5)

    def test_fabricated_pair_with_correct_real_raw_hash_rejected(self):
        # Prior R36 validate_report and check_raw were separate, and would both
        # pass this kind of internally consistent false witness.
        r = copy.deepcopy(self.report)
        p = r["conditions"][0]["largest_equal_tau_sigma_discrepancy"]
        p["sigma_b"] = 3.0
        p["sigma_ratio_max_min"] = 3.0
        p["sigma_percent_diff_from_min"] = 200.0
        p["heuristic_z_5percent"] = 2 / (0.05 * math.hypot(1, 3))
        r["conditions"][0]["largest_three_discrepancies"] = [copy.deepcopy(p)]
        with self.assertRaisesRegex(ValueError, "disagrees with hashed raw rows"):
            self.verify(r)

    def test_fabricated_pair_tau_rejected(self):
        r = copy.deepcopy(self.report)
        r["conditions"][0]["largest_equal_tau_sigma_discrepancy"]["tau"] = "0"
        with self.assertRaisesRegex(ValueError, "reported tau"):
            self.verify(r)

    def test_fabricated_tau_step_counts_rejected(self):
        r = copy.deepcopy(self.report)
        r["conditions"][1]["tau_steps_by_lab_order"]["negative"] = 1
        with self.assertRaisesRegex(ValueError, "step histogram"):
            self.verify(r)

    def test_fabricated_relative_rate_rejected(self):
        r = copy.deepcopy(self.report)
        r["conditions"][4]["relative_net_clock_rate_to_V0"] = 1.1
        with self.assertRaisesRegex(ValueError, "relative_net_clock_rate"):
            self.verify(r)

    def test_modified_raw_file_rejected_by_md5(self):
        name = self.expected["V06"][0]
        with (Path(self.tmp.name) / name).open("ab") as f:
            f.write(b"# changed")
        with self.assertRaisesRegex(ValueError, "raw MD5 mismatch"):
            self.verify()

    def test_identical_sigma_raw_cannot_pass_distinct_witness_gate(self):
        report, expected = synthetic_fixture(self.tmp.name, no_difference=True)
        with self.assertRaisesRegex(ValueError, "fewer than two actual"):
            verify_binding(report, self.tmp.name, expected)

    def test_duplicate_condition_label_rejected(self):
        r = copy.deepcopy(self.report)
        r["conditions"][1]["condition"] = "V0"
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.verify(r)

    def test_missing_top_three_rejected(self):
        r = copy.deepcopy(self.report)
        r["conditions"][0].pop("largest_three_discrepancies")
        with self.assertRaisesRegex(ValueError, "top-three"):
            self.verify(r)

    def test_old_r36_independent_gates_accept_mismatched_report_when_available(self):
        # On the actual stacked GitHub branch the unmodified R36 module is present.
        r36_dir = Path(__file__).resolve().parents[1] / "r36"
        if not (r36_dir / "egil_r27_witness_gate.py").exists():
            self.skipTest("R36 sibling unavailable in isolated local source test")
        sys.path.insert(0, str(r36_dir))
        try:
            from egil_r27_witness_gate import EXPECTED as OLD_EXPECTED, validate_report, check_raw
            r = copy.deepcopy(self.report)
            p = r["conditions"][0]["largest_equal_tau_sigma_discrepancy"]
            p["sigma_b"] = 3.0
            p["sigma_percent_diff_from_min"] = 200.0
            p["heuristic_z_5percent"] = 2 / (0.05 * math.hypot(1, 3))
            with patch.dict(OLD_EXPECTED, self.expected, clear=True):
                self.assertEqual(len(validate_report(r)), 5)
                self.assertEqual(len(check_raw(self.tmp.name)), 5)
            with self.assertRaisesRegex(ValueError, "disagrees with hashed raw rows"):
                self.verify(r)
        finally:
            sys.path.remove(str(r36_dir))

    def test_public_v06_text_witness_arithmetic_without_raw_md5(self):
        # Published text lines t=42/44, NOT a raw-byte/source-hash validation.
        from decimal import Decimal
        from egil_r27_raw_report_binding import _audit_raw
        rows = [
            {"t": Decimal("42"), "tau": Decimal("29116.2505519321"),
             "phi": Decimal("2.00518266086353E-5"), "sigma": Decimal("5.75185305869919E-6")},
            {"t": Decimal("44"), "tau": Decimal("29116.2505519321"),
             "phi": Decimal("1.45806943527454E-5"), "sigma": Decimal("3.28973352455199E-6")},
        ]
        p = _audit_raw(rows)["largest_equal_tau_sigma_discrepancy"]
        self.assertAlmostEqual(p["heuristic_z_5percent"], 7.431498599249552, places=10)
        self.assertEqual(p["tau"], "29116.2505519321")

    def test_report_json_roundtrip(self):
        r = json.loads(json.dumps(self.report))
        self.assertEqual(self.verify(r)["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
