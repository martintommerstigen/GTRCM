"""Offline integrity regressions. They are not original-byte nature-data execution."""
import importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location("r38", Path(__file__).with_name("reproduce_zenodo_r27.py"))
r38 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(r38)


class R38Tests(unittest.TestCase):
    def test_git_blob_reference_uses_git_object_framing(self):
        self.assertEqual(r38.git_blob_sha1(b"test\n"), "9daeafb9864cf43055ae93beb0afd6c7d144bfa4")

    def test_download_checks_bytes_before_writing(self):
        import hashlib
        good = b"t\ttau\tphi\tsigma\n1\t2\t3\t4\n"
        expected = {"T": ("tiny.dat", hashlib.md5(good).hexdigest(), 1)}
        with TemporaryDirectory() as tmp:
            out = r38.download_sources(Path(tmp), fetch=lambda url: good, expected=expected)
            self.assertEqual((Path(tmp) / "tiny.dat").read_bytes(), good)
            self.assertEqual(out["T"]["expected_rows"], 1)
            with self.assertRaisesRegex(ValueError, "MD5 mismatch"):
                r38.download_sources(Path(tmp), fetch=lambda url: good + b"!", expected=expected)
            self.assertEqual((Path(tmp) / "tiny.dat").read_bytes(), good)

    def test_fetch_size_and_empty_are_fail_closed(self):
        class Dummy:
            def __init__(self, data): self.data = data
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def read(self, n): return self.data[:n]
        with patch.object(r38, "urlopen", return_value=Dummy(b"12345")):
            with self.assertRaisesRegex(ValueError, "exceeds"):
                r38.fetch_limited("https://example.org", max_bytes=4)
        with patch.object(r38, "urlopen", return_value=Dummy(b"")):
            with self.assertRaisesRegex(ValueError, "empty"):
                r38.fetch_limited("https://example.org")

    def test_report_checks_independently_read_maximum(self):
        conditions = []
        for label, (_, _, n) in r38.FILES.items():
            conditions.append({"condition": label, "n_samples": n, "n_equal_tau_pairs_with_positive_sigma": 1, "largest_equal_tau_sigma_discrepancy": {"tau": "29116.2505519321", "t_a": 40.0, "t_b": 44.0, "heuristic_z_5percent": 7.532817314399966}})
        report = {"status": "PASS", "source_doi": r38.DATA_DOI, "conditions": conditions}
        binding = {"status": "PASS", "conditions_bound": 5}
        self.assertEqual(r38.check_report(report, binding)["status"], "PASS")
        conditions[2]["largest_equal_tau_sigma_discrepancy"]["t_a"] = 42.0
        with self.assertRaisesRegex(ValueError, "largest pair"):
            r38.check_report(report, binding)
        conditions[2]["largest_equal_tau_sigma_discrepancy"]["t_a"] = 40.0
        conditions[2]["largest_equal_tau_sigma_discrepancy"]["heuristic_z_5percent"] = 7.431498599249552
        with self.assertRaisesRegex(ValueError, "largest heuristic"):
            r38.check_report(report, binding)

    def test_report_binding_required(self):
        with self.assertRaisesRegex(ValueError, "binding not established"):
            r38.check_report({"status": "PASS", "source_doi": r38.DATA_DOI}, {"status": "SKIP", "conditions_bound": 5})


if __name__ == "__main__":
    unittest.main()
