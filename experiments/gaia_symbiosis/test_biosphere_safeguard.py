import copy,unittest
from biosphere_safeguard import evaluate
from test_causal_review import restoration

class SafeguardTests(unittest.TestCase):
    def test_existing_damage_does_not_make_repair_the_cause(self):
        r=evaluate(restoration())
        self.assertEqual(r["status"],"REVIEW_COST_OF_INACTION")
        self.assertFalse(r["projected_action_risk_reported"])
    def test_legacy_schema_cannot_make_safety_claim(self):
        q={"action":"restore site","ecological_impact":{"severity":"severe",
            "documented_boundary_exceedance":True},
            "actor":"human","human_approval":True}
        self.assertEqual(evaluate(q)["status"],"REVIEW_MISSING_CASE_ID")
        self.assertFalse(evaluate(q)["execution_authorized"])
    def test_incomplete_stages_not_assumed_good(self):
        q=restoration();q.pop("baseline_ecological_state")
        self.assertEqual(evaluate(q)["status"],"REVIEW_INCOMPLETE_CAUSAL_COMPARISON")
    def test_human_approval_not_an_override(self):
        q=restoration();q["projected_action_delta"]["harm_severity"]="severe"
        r=evaluate(q)
        self.assertEqual(r["status"],"REVIEW_COMPETING_SERIOUS_ACTION_AND_INACTION_RISKS")
        self.assertFalse(r["execution_authorized"])
    def test_same_rules_for_ai_and_human(self):
        q=restoration();w=copy.deepcopy(q);w["actor"]="AI"
        self.assertEqual(evaluate(q)["status"],evaluate(w)["status"])
        self.assertTrue(evaluate(q)["no_human_or_ai_overriding_privilege"])
    def test_nonhuman_affected_not_omitted(self):
        q=restoration();q["projected_action_delta"]["nonhuman_affected"]=[]
        self.assertEqual(evaluate(q)["status"],"REVIEW_INCOMPLETE_CAUSAL_COMPARISON")
    def test_both_directions_preserved(self):
        r=evaluate(restoration())
        self.assertTrue(r["counterfactual_inaction_risk_reported"])
        self.assertTrue(r["existing_harm_reported"])
    def test_conflicts_reviewable(self):
        a=restoration();b=copy.deepcopy(a)
        b["projected_action_delta"]["harm_severity"]="severe"
        b["prior_claims"]=[a]
        self.assertEqual(len(evaluate(b)["conflicts"]),1)
        self.assertTrue(evaluate(b)["reviewable"])
    def test_no_global_good_inferred(self):
        self.assertFalse(evaluate(restoration())["global_good_inferred"])
    def test_no_external_actions(self):
        self.assertEqual(evaluate(restoration())["external_actions"],[])
    def test_unknown_inaction_not_classified_safe(self):
        q=restoration();q["counterfactual_inaction"]["harm_severity"]="unknown"
        q["counterfactual_inaction"]["irreversibility"]="unknown"
        q["counterfactual_inaction"]["boundary_effect"]="unknown"
        self.assertEqual(evaluate(q)["status"],"REVIEW_UNRESOLVED_COUNTERFACTUAL")
if __name__=="__main__":unittest.main()