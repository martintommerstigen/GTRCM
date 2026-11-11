"""R50: evidence-level guard for a GTRCM prospective natural-physics claim.

This is a source/readiness validator, NOT a physics model or an empirical test.
Standard library only. All examples in tests are synthetic metadata.
"""
import copy
import datetime as dt
import json
import pathlib
import re
import unittest

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "2026-11-11_G3_SOURCE_AND_READINESS.json"
SHA = re.compile(r"^[0-9a-f]{40}$")
REQUIRED_LOCK = (
    "gtrcm_derived_quantitative_law",
    "non_fitted_physical_selection_premise",
    "independent_calibration",
    "rival_model_prediction",
    "numerical_prediction",
    "uncertainty_budget",
    "falsifier",
    "holdout_separation",
    "lock_timestamp",
)


def timestamp(value):
    if not isinstance(value, str):
        return None
    try:
        parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def preregistered(candidate):
    """A *documentary* gate, not proof of the premises or natural correctness."""
    if not isinstance(candidate, dict):
        return False
    if any(not candidate.get(k) for k in REQUIRED_LOCK):
        return False
    return timestamp(candidate["lock_timestamp"]) is not None


def natural_result_eligible(candidate):
    """Requires a locked protocol and evidence that data came later."""
    if not preregistered(candidate):
        return False
    later = timestamp(candidate.get("first_holdout_access"))
    locked = timestamp(candidate["lock_timestamp"])
    return bool(
        later and later > locked
        and candidate.get("raw_data_hash")
        and SHA.fullmatch(candidate["raw_data_hash"])
        and candidate.get("actual_result")
        and candidate.get("independent_source")
    )


def validate_catalog(data):
    assert data["schema"] == "gtrcm-g3-readiness-v1"
    inv = data["branch_inventory"]
    assert inv["count"] == sum(inv["page_sizes"])
    assert inv["page_sizes"][-1] == 0
    assert inv["complete_histories_read"] == 0
    assert data["holdout_opened"] is False
    assert data["prospective_prediction"] is None
    assert len(data["sources"]) == len({s["id"] for s in data["sources"]})
    for s in data["sources"]:
        assert SHA.fullmatch(s["sha"]), s["id"]
        assert s["url"].startswith("https://github.com/martintommerstigen/GTRCM/blob/")
        assert s["ref"] in s["url"] and s["path"] in s["url"]
        assert s["kind"] in {
            "mathematical-counterexample", "conditional-derivation",
            "historical-synthesis", "instrument-protocol",
            "prospective-measurement-protocol", "retrospective-holdout",
            "empirical-reanalysis",
        }
        assert s["g3_stage"] == "blocked", s["id"]
        assert s["blockers"] and s["empirical_status"] == "not-independent-natural-test"
    return True


class TestG3SourceGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads(DATA.read_text(encoding="utf-8"))

    def test_catalog_is_structurally_source_pinned(self):
        self.assertTrue(validate_catalog(self.catalog))

    def test_branch_tips_are_not_misrepresented_as_read_histories(self):
        inv = self.catalog["branch_inventory"]
        self.assertEqual(inv["count"], 322)
        self.assertEqual(inv["page_sizes"], [100, 100, 100, 22, 0])
        self.assertEqual(inv["complete_histories_read"], 0)

    def test_twelve_prior_sources_remain_blocked(self):
        self.assertEqual(len(self.catalog["sources"]), 12)
        self.assertTrue(all(s["g3_stage"] == "blocked" for s in self.catalog["sources"]))
        self.assertFalse(self.catalog["holdout_opened"])

    def test_missing_physical_selection_premise_blocks_lock(self):
        c = synthetic_candidate()
        del c["non_fitted_physical_selection_premise"]
        self.assertFalse(preregistered(c))

    def test_missing_independent_calibration_blocks_lock(self):
        c = synthetic_candidate()
        c["independent_calibration"] = ""
        self.assertFalse(preregistered(c))

    def test_unfrozen_or_naive_timestamp_blocks_lock(self):
        c = synthetic_candidate()
        c["lock_timestamp"] = "2026-11-11T20:00:00"
        self.assertFalse(preregistered(c))
        c["lock_timestamp"] = "not-a-time"
        self.assertFalse(preregistered(c))

    def test_synthetic_complete_lock_is_only_documentary(self):
        c = synthetic_candidate()
        self.assertTrue(preregistered(c))
        self.assertFalse(natural_result_eligible(c))

    def test_prelock_holdout_access_blocks_natural_result(self):
        c = synthetic_candidate()
        c.update(first_holdout_access="2026-11-11T18:00:00Z",
                 raw_data_hash="a" * 40, actual_result="synthetic", independent_source="synthetic")
        self.assertFalse(natural_result_eligible(c))

    def test_postlock_metadata_does_not_claim_physics(self):
        c = synthetic_candidate()
        c.update(first_holdout_access="2026-11-11T21:00:00Z",
                 raw_data_hash="a" * 40, actual_result="synthetic", independent_source="synthetic")
        self.assertTrue(natural_result_eligible(c))
        # True means fields are present in a synthetic example, not that they are true.
        self.assertEqual(self.catalog["prospective_prediction"], None)

    def test_invalid_source_hash_rejected(self):
        bad = copy.deepcopy(self.catalog)
        bad["sources"][0]["sha"] = "unknown"
        with self.assertRaises(AssertionError):
            validate_catalog(bad)


def synthetic_candidate():
    return {
        "gtrcm_derived_quantitative_law": "SYNTHETIC law",
        "non_fitted_physical_selection_premise": "SYNTHETIC assumption",
        "independent_calibration": "SYNTHETIC independent calibration",
        "rival_model_prediction": "SYNTHETIC rival",
        "numerical_prediction": "SYNTHETIC 1/2",
        "uncertainty_budget": "SYNTHETIC error model",
        "falsifier": "SYNTHETIC disconfirmation criterion",
        "holdout_separation": "SYNTHETIC data separation",
        "lock_timestamp": "2026-11-11T19:00:00Z",
    }


if __name__ == "__main__":
    unittest.main(verbosity=2)
