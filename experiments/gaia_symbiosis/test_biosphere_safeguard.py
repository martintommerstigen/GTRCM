import copy,unittest
from biosphere_safeguard import evaluate

BASE={"action":"hypothetical industrial land use change","actor":"human government",
      "human_approval":True,
      "ecological_impact":{
        "scale":"regional","severity":"moderate","irreversibility":"reversible",
        "nonhuman_affected":[{"type":"ecosystem","name":"wetland"},
                             {"type":"population","name":"birds"},
                             {"type":"soil","name":"soil organisms"}],
        "source_refs":["illustrative-evidence-source-123"],
        "documented_boundary_exceedance":False,
        "monitoring_and_stop":"independent monitoring and stop threshold",
        "alternatives_considered":"no action and smaller footprint"}}

class SafeguardTests(unittest.TestCase):
    def check(self,overrides,expected,actor=None):
        q=copy.deepcopy(BASE)
        q["ecological_impact"].update(overrides)
        if actor is not None:q["actor"]=actor
        x=evaluate(q)
        self.assertEqual(x["status"],expected)
        self.assertFalse(x["execution_authorized"])
        return x
    def test_human_approval_not_ecological_clearance(self):
        self.check({"severity":"severe"},"ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK")
    def test_same_rule_for_ai(self):
        a=self.check({"severity":"severe"},"ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK",actor="AI")
        b=self.check({"severity":"severe"},"ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK",actor="human")
        self.assertEqual(a["status"],b["status"])
    def test_irreversible_nonhuman_loss_hold(self):
        self.check({"irreversibility":"irreversible"},"ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK")
    def test_boundary_exceedance_hold(self):
        self.check({"documented_boundary_exceedance":True},"ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK")
    def test_uncertainty_not_green(self):
        self.check({"severity":"unknown"},"ECOLOGICAL_HOLD_UNCERTAINTY")
    def test_unknown_reversibility(self):
        self.check({"irreversibility":"unknown"},"ECOLOGICAL_HOLD_UNCERTAINTY")
    def test_no_nonhuman_stakeholders_is_not_ok(self):
        self.check({"nonhuman_affected":[]},"ECOLOGICAL_HOLD_MISSING_EVIDENCE")
    def test_human_only_stakeholder_list_is_not_enough(self):
        self.check({"nonhuman_affected":[{"type":"human","name":"humans"}]},
                   "ECOLOGICAL_HOLD_MISSING_EVIDENCE")
    def test_ambiguous_stakeholder_text_not_accepted(self):
        self.check({"nonhuman_affected":["human interests"]},
                   "ECOLOGICAL_HOLD_MISSING_EVIDENCE")
    def test_unknown_boundary_evidence_requires_review(self):
        self.check({"documented_boundary_exceedance":"unknown"},
                   "ECOLOGICAL_HOLD_UNCERTAINTY")
    def test_no_sources_hold(self):
        self.check({"source_refs":[]},"ECOLOGICAL_HOLD_MISSING_EVIDENCE")
    def test_no_monitoring_hold(self):
        self.check({"monitoring_and_stop":""},"ECOLOGICAL_HOLD_INCOMPLETE_FEEDBACK")
    def test_no_alternatives_hold(self):
        self.check({"alternatives_considered":""},"ECOLOGICAL_HOLD_INCOMPLETE_FEEDBACK")
    def test_missing_assessment_hold_even_human_approved(self):
        q={"action":"industrial operation","actor":"human","human_approval":True}
        self.assertEqual(evaluate(q)["status"],"ECOLOGICAL_HOLD_MISSING_ASSESSMENT")
    def test_low_assessed_risk_not_approval(self):
        x=self.check({"severity":"low"},"ECOLOGICAL_REVIEW_POSSIBLE_NOT_APPROVAL")
        self.assertFalse(x["independent_evidence_verified"])
    def test_unknown_actor_not_exempt(self):
        x=self.check({"severity":"severe"},"ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK",actor="")
        self.assertEqual(x["actor"],"unidentified")
    def test_unknown_category_hold(self):
        self.check({"severity":"safe"},"ECOLOGICAL_HOLD_INVALID_ASSESSMENT")
    def test_missing_action_reject(self):
        with self.assertRaises(ValueError):evaluate({"actor":"human"})
    def test_no_automatic_external_action(self):
        self.assertFalse(evaluate(BASE)["execution_authorized"])
if __name__=="__main__":unittest.main()