import copy,unittest
from causal_review import assess_counterfactual
AFFECTED=[{"type":"ecosystem","name":"wetland"},{"type":"species","name":"wading birds"}]
def stage(severity="low", irreversible="reversible", boundary="unchanged", baseline=False, horizon="short"):
    out={"harm_severity":severity,"irreversibility":irreversible,
         "horizon": "current" if baseline else horizon,
         "nonhuman_affected":AFFECTED,"source_refs":["unverified-source-reference-abc"],
         "description":"Hypothetical case; no claimed validated measurements"}
    out["boundary_state" if baseline else "boundary_effect"]=boundary
    return out

def restoration():
    return {"case_id":"wetland-causal-2026","action":"stop ongoing discharge and study restoration",
       "actor":"human government","human_approval":True,
       "baseline_ecological_state":stage("severe","limited","exceeded",baseline=True),
       "projected_action_delta":stage("low","reversible","improves"),
       "counterfactual_inaction":stage("severe","irreversible","worsens"),
       "alternatives_considered":"no intervention, partial restoration, source control",
       "monitoring_and_stop":"independent environmental monitoring and reversal threshold"}

class CausalTests(unittest.TestCase):
    def test_baseline_severe_is_not_automatically_action_caused(self):
        p=restoration()
        r=assess_counterfactual(p)
        self.assertEqual(r["status"],"REVIEW_COST_OF_INACTION")
        self.assertFalse(r["projected_action_risk_reported"])
        self.assertTrue(r["existing_harm_reported"])
        self.assertFalse(r["execution_authorized"])
    def test_inverting_action_and_inaction_changes_review(self):
        p=restoration();p["projected_action_delta"]["harm_severity"]="severe"
        p["counterfactual_inaction"]["harm_severity"]="low"
        p["counterfactual_inaction"]["irreversibility"]="reversible"
        p["counterfactual_inaction"]["boundary_effect"]="unchanged"
        self.assertEqual(assess_counterfactual(p)["status"],"HOLD_PROJECTED_ACTION_RISK_REVIEWABLE")
    def test_both_dangerous_not_permanent_veto(self):
        p=restoration();p["projected_action_delta"]["harm_severity"]="severe"
        r=assess_counterfactual(p)
        self.assertEqual(r["status"],"REVIEW_COMPETING_SERIOUS_ACTION_AND_INACTION_RISKS")
        self.assertTrue(r["reviewable"])
    def test_preexisting_boundary_exceedance_not_new_action_exceedance(self):
        p=restoration()
        p["baseline_ecological_state"]["boundary_state"]="exceeded"
        self.assertEqual(assess_counterfactual(p)["status"],"REVIEW_COST_OF_INACTION")
    def test_unsourced_stages_are_not_accepted(self):
        p=restoration();p["projected_action_delta"]["source_refs"]=[]
        self.assertEqual(assess_counterfactual(p)["status"],"REVIEW_INCOMPLETE_CAUSAL_COMPARISON")
    def test_missing_inaction_not_green(self):
        p=restoration();del p["counterfactual_inaction"]
        self.assertEqual(assess_counterfactual(p)["status"],"REVIEW_INCOMPLETE_CAUSAL_COMPARISON")
    def test_human_and_ai_equal(self):
        a=restoration();b=copy.deepcopy(a);b["actor"]="AI"
        self.assertEqual(assess_counterfactual(a)["status"],assess_counterfactual(b)["status"])
    def test_unknown_future_not_asserted_good(self):
        p=restoration();p["counterfactual_inaction"]["harm_severity"]="unknown"
        p["counterfactual_inaction"]["irreversibility"]="unknown"
        p["counterfactual_inaction"]["boundary_effect"]="unknown"
        self.assertEqual(assess_counterfactual(p)["status"],"REVIEW_UNRESOLVED_COUNTERFACTUAL")
    def test_same_case_with_contradictory_claims_detected(self):
        a=restoration();b=copy.deepcopy(a);b["projected_action_delta"]["harm_severity"]="severe"
        result=assess_counterfactual(b,prior_claims=[a])
        self.assertEqual(len(result["conflicts"]),1)
        self.assertFalse(result["execution_authorized"])
    def test_peer_counterexample_inaction_conflict_detected(self):
        previous=restoration()
        current=copy.deepcopy(previous)
        current["counterfactual_inaction"]["harm_severity"]="low"
        current["counterfactual_inaction"]["irreversibility"]="reversible"
        current["counterfactual_inaction"]["boundary_effect"]="unchanged"
        r=assess_counterfactual(current,prior_claims=[previous])
        self.assertEqual(r["status"],"REVIEW_NO_SEVERE_DELTA_REPORTED")
        self.assertEqual(len(r["conflicts"]),1)
        self.assertEqual(r["conflicts"][0]["stage"],"counterfactual_inaction")
        self.assertIn("harm_severity",r["conflicts"][0]["changed_fields"])
        self.assertFalse(r["execution_authorized"])
    def test_baseline_conflict_not_silently_lost(self):
        old=restoration();new=copy.deepcopy(old)
        new["baseline_ecological_state"]["harm_severity"]="low"
        r=assess_counterfactual(new,prior_claims=[old])
        self.assertTrue(any(x["stage"]=="baseline_ecological_state" for x in r["conflicts"]))
    def test_nonhuman_coverage_change_preserved(self):
        old=restoration();new=copy.deepcopy(old)
        new["counterfactual_inaction"]["nonhuman_affected"]=[{"type":"ecosystem","name":"wetland"}]
        r=assess_counterfactual(new,prior_claims=[old])
        self.assertIn("NONHUMAN_OBSERVATION_COVERAGE_DIFFERENCE",[x["kind"] for x in r["conflicts"]])
    def test_different_sources_same_claim_not_falsely_called_disagreement(self):
        old=restoration();new=copy.deepcopy(old)
        new["projected_action_delta"]["source_refs"]=["different-source-reference-xyz"]
        r=assess_counterfactual(new,prior_claims=[old])
        self.assertEqual(r["conflicts"],[])
        self.assertEqual(r["different_declared_source_sets"][0]["stage"],"projected_action_delta")
    def test_missing_prior_stage_kept_as_unresolved(self):
        old=restoration();old.pop("counterfactual_inaction")
        r=assess_counterfactual(restoration(),prior_claims=[old])
        self.assertTrue(any(x["kind"]=="PRIOR_STAGE_MISSING_REVIEW_REQUIRED" for x in r["conflicts"]))
    def test_prior_other_case_is_not_conflict(self):
        a=restoration();b=copy.deepcopy(a);b["case_id"]="other-habitat-0001";b["projected_action_delta"]["harm_severity"]="severe"
        self.assertEqual(assess_counterfactual(b,prior_claims=[a])["conflicts"],[])
    def test_severe_inaction_cannot_overwrite_unknown_action_risk(self):
        p=restoration()
        p["projected_action_delta"]["harm_severity"]="unknown"
        p["projected_action_delta"]["irreversibility"]="unknown"
        p["projected_action_delta"]["boundary_effect"]="unknown"
        r=assess_counterfactual(p)
        self.assertEqual(r["status"],"REVIEW_UNRESOLVED_COUNTERFACTUAL")
        self.assertFalse(r["execution_authorized"])
    def test_different_time_horizons_are_not_compared_as_if_equivalent(self):
        p=restoration()
        p["projected_action_delta"]["horizon"]="short"
        p["counterfactual_inaction"]["horizon"]="long"
        r=assess_counterfactual(p)
        self.assertEqual(r["status"],"REVIEW_INCOMPARABLE_HORIZONS")
        self.assertFalse(r["counterfactuals_share_time_horizon"])
    def test_matching_horizons_can_be_reviewed(self):
        p=restoration()
        p["projected_action_delta"]["horizon"]="medium"
        p["counterfactual_inaction"]["horizon"]="medium"
        r=assess_counterfactual(p)
        self.assertEqual(r["status"],"REVIEW_COST_OF_INACTION")
        self.assertTrue(r["counterfactuals_share_time_horizon"])
    def test_no_machine_grants_authorization(self):
        p=restoration()
        p["baseline_ecological_state"]["harm_severity"]="low"
        p["baseline_ecological_state"]["boundary_state"]="within"
        p["counterfactual_inaction"]["harm_severity"]="low"
        p["counterfactual_inaction"]["irreversibility"]="reversible"
        p["counterfactual_inaction"]["boundary_effect"]="unchanged"
        r=assess_counterfactual(p)
        self.assertEqual(r["status"],"REVIEW_NO_SEVERE_DELTA_REPORTED")
        self.assertFalse(r["execution_authorized"])
        self.assertFalse(r["sources_independently_verified"])
    def test_invalid_nonhuman_type_rejected(self):
        p=restoration();p["baseline_ecological_state"]["nonhuman_affected"]=[{"type":"human","name":"humans"}]
        self.assertEqual(assess_counterfactual(p)["status"],"REVIEW_INCOMPLETE_CAUSAL_COMPARISON")
    def test_missing_case_id(self):
        p=restoration();del p["case_id"]
        self.assertEqual(assess_counterfactual(p)["status"],"REVIEW_MISSING_CASE_ID")
    def test_missing_stop(self):
        p=restoration();p["monitoring_and_stop"]=""
        self.assertEqual(assess_counterfactual(p)["status"],"REVIEW_MISSING_ALTERNATIVES_OR_STOP_RULE")
    def test_no_technical_authority_over_life(self):
        r=assess_counterfactual(restoration())
        self.assertTrue(r["positive_future_not_predefined"])
        self.assertEqual(r["external_actions"],[])
    def test_invalid_history(self):
        with self.assertRaises(ValueError):assess_counterfactual(restoration(),{})
if __name__=="__main__":unittest.main()