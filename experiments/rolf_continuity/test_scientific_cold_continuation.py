"""Independent cold re-run of Brytning-Vev's constructed SCM counterexample.

This is a mathematical toy-model result, not a peer-authenticated ChatGPT
handoff and not evidence of actual military, political or AI threat behavior.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

CASE = Path(__file__).resolve().parent / "research_cases"
SOURCE = CASE / "threat_mediation_20261123.py"
FIXTURE = CASE / "threat_mediation_20261123_result.json"
EXPECTED_CODE_SHA = "8e1e0d2a5f1bad6561a2fcfeccb9ba2782c48ee91fd1951a7779bde39edf32f0"
EXPECTED_RESULT_SHA = "6aacfe5a70f8879a9cbd26e2b8c8edb8eff0a21410ed432d2751f219b37f9a1d"


def load_science_module():
    spec = importlib.util.spec_from_file_location("threat_mediation", SOURCE)
    module = importlib.util.module_from_spec(spec)
    sys.modules["threat_mediation"] = module
    spec.loader.exec_module(module)
    return module


class ResearchContinuationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_science_module()

    def test_original_science_program_sha_preserved(self):
        self.assertEqual(hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                         EXPECTED_CODE_SHA)

    def test_original_result_sha_preserved(self):
        self.assertEqual(hashlib.sha256(FIXTURE.read_bytes()).hexdigest(),
                         EXPECTED_RESULT_SHA)

    def test_fresh_interpreter_reproduces_original_output_exactly(self):
        result = subprocess.run([sys.executable, str(SOURCE)], check=True,
                                capture_output=True, timeout=15)
        self.assertEqual(result.stdout, FIXTURE.read_bytes())

    def test_five_original_results_report_pass(self):
        result = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(len(result["tests"]), 5)
        self.assertTrue(all(t["status"] == "PASS"
                            for t in result["tests"].values()))

    def test_action_only_observation_does_not_identify_mediation(self):
        for a in (-5.0, 0.0, 0.5, 2.0, 100.0):
            for eps in (-0.2, 0.0, 0.7):
                with self.subTest(action=a, noise=eps):
                    t = self.model.scm("T", a, action_noise=eps)
                    r = self.model.scm("R", a, action_noise=eps)
                    self.assertEqual(t, r)

    def test_true_mediator_intervention_separates_models(self):
        t = self.model.scm("T", 2.0, surgical_do_belief=0.0)
        r = self.model.scm("R", 2.0, surgical_do_belief=0.0)
        self.assertAlmostEqual(t.observed_response, 0.0)
        self.assertAlmostEqual(r.observed_response, 1.2)

    def test_intervening_on_report_does_not_change_actual_action(self):
        for kind in ("T", "R"):
            base = self.model.scm(kind, 2.0)
            changed = self.model.scm(
                kind, 2.0, reported_belief_override=-3.0)
            self.assertNotEqual(base.reported_belief,
                                changed.reported_belief)
            self.assertEqual(base.observed_response,
                             changed.observed_response)

    def test_belief_shock_separates_models_under_exclusion_assumption(self):
        t = self.model.scm("T", 2.0, belief_shock=0.37)
        r = self.model.scm("R", 2.0, belief_shock=0.37)
        self.assertAlmostEqual(t.observed_response-r.observed_response, 0.37)

    def test_direct_policy_spillover_is_a_counterexample(self):
        t = self.model.scm("T", 2.0, surgical_do_belief=0.0)
        r = self.model.scm("R", 2.0, surgical_do_belief=0.0,
                           non_surgical_spillover=-1.2)
        self.assertAlmostEqual(t.observed_response, r.observed_response)

    def test_science_source_does_not_claim_to_be_peer_ratified(self):
        result = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertIn("NOT_PEER_RATIFIED", result["status"])
        self.assertTrue(any("surgical" in v.lower()
                            for v in result["limits"]))

    def test_only_explicitly_specified_model_types_allowed(self):
        with self.assertRaisesRegex(ValueError, "kind must"):
            self.model.scm("UNKNOWN", 2.0)


if __name__ == "__main__":
    unittest.main()
