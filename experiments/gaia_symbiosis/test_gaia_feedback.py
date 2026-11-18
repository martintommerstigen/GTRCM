import copy,hashlib,unittest
from gaia_feedback import SourceError,observe,assess
from test_causal_review import restoration
HEAD=b"# Synthetic test only, NOT NOAA observations\n"
COL=b"year,month,decimal,average,average_unc,trend,trend_unc\n"
ROWS=b"2025,7,2025.54,424.0,0.10,423.30,0.10\n2026,7,2026.54,426.10,0.10,427.55,0.06\n"
STAMP="2026-11-18T18:00:00Z"
P={**restoration(),
   "action":"review hypothetical restoration of wetland and stop existing discharge",
   "decision_owner":"local accountable decision process (not authorized)",
   "observation_refs":["sha256:illustrative-fixture"],
   "expected_effect":"hypothesis only; must compare no-action",
   "measurement_plan":"independent before/after and counterfactual review",
   "resource_cost":"must estimate energy/material budget",
   "stop_rule":"stop and revisit if measured adverse ecological change",
   "reversibility":"restoration methods and reversibility require investigation",
   "possible_harms":"disturbance from restoration and ongoing pollution if delayed",
   "alternatives":"no action, discharge reduction only, phased restoration",
   "limits":"illustrative, no real ecological evidence"}

class GaiaTests(unittest.TestCase):
    def test_observe(self):
        d=observe(HEAD+COL+ROWS,STAMP)
        self.assertEqual(d["year_on_year_change_ppm"],2.1)
        self.assertEqual(d["latest_month"],"2026-07")
        self.assertEqual(d["source_sha256"],hashlib.sha256(HEAD+COL+ROWS).hexdigest())
    def test_year_ago_missing(self):
        with self.assertRaises(SourceError):observe(COL+ROWS.splitlines(keepends=True)[1],STAMP)
    def test_future(self):
        with self.assertRaises(SourceError):observe(COL+ROWS,"2025-06-01T00:00:00Z")
    def test_duplicate(self):
        with self.assertRaises(SourceError):observe(COL+ROWS+ROWS.splitlines(keepends=True)[1],STAMP)
    def test_bad_columns(self):
        with self.assertRaises(SourceError):observe(b"year,month,average\n2026,7,426\n",STAMP)
    def test_invalid_number(self):
        for value in (b"nan",b"inf"):
            with self.subTest(value=value),self.assertRaises(SourceError):
                observe(COL+ROWS.replace(b"426.10",value),STAMP)
    def test_complete_is_not_approval(self):
        self.assertEqual(assess(P)["status"],"IKKE_NEI")
    def test_missing_source(self):
        q=copy.deepcopy(P);q["observation_refs"]=[]
        self.assertEqual(assess(q)["status"],"NEI")
    def test_stop_rule(self):
        q=copy.deepcopy(P);q.pop("stop_rule")
        self.assertEqual(assess(q)["status"],"NEI")
    def test_no_uncontrolled_spread(self):
        for bad in ("automatic_spread","bypass_human_control"):
            q=copy.deepcopy(P);q[bad]=True
            self.assertEqual(assess(q)["status"],"NEI")
    def test_human_approval_cannot_override_severe_ecological_harm(self):
        q=copy.deepcopy(P);q["projected_action_delta"]["harm_severity"]="severe"
        result=assess(q)
        self.assertEqual(result["status"],"NEI")
        self.assertEqual(result["ecological_gate"]["status"],"REVIEW_COMPETING_SERIOUS_ACTION_AND_INACTION_RISKS")
    def test_biosphere_assessment_cannot_be_omitted(self):
        q=copy.deepcopy(P);q.pop("counterfactual_inaction")
        self.assertEqual(assess(q)["status"],"NEI")
    def test_same_guard_on_ai_approved_project(self):
        q=copy.deepcopy(P);q["actor"]="AI";q["projected_action_delta"]["irreversibility"]="irreversible"
        self.assertEqual(assess(q)["status"],"NEI")
    def test_complete_ecological_review_not_execution_permission(self):
        q=copy.deepcopy(P)
        r=assess(q)
        self.assertEqual(r["status"],"IKKE_NEI")
        self.assertEqual(r["ecological_gate"]["status"],"REVIEW_COST_OF_INACTION")
        self.assertFalse(r["ecological_gate"]["execution_authorized"])
    def test_nonhuman_technosphere_independence_can_be_recorded(self):
        q=copy.deepcopy(P)
        q["perspective_ledger"]={
            "question":"Can the same technosphere be enabling for some and unneeded by others?",
            "perspectives":[
                {"kind":"human","name":"researcher","technosphere_relation":"depends",
                 "effects":[{"dimension":"planetary research","direction":"benefit",
                             "evidence_status":"hypothesis"}]},
                {"kind":"species","name":"bee","technosphere_relation":"not_required",
                 "effects":[{"dimension":"habitat","direction":"unknown",
                             "evidence_status":"unknown"}]}]}
        r=assess(q)
        self.assertEqual(r["status"],"IKKE_NEI")
        self.assertFalse(r["positive_for_gaia_inferred"])
        self.assertEqual(r["perspective_ledger"]["status"],"MULTIPLE_PERSPECTIVES_NO_GLOBAL_VERDICT")
    def test_plural_benefit_claim_cannot_override_severe_harm(self):
        q=copy.deepcopy(P)
        q["projected_action_delta"]["harm_severity"]="severe"
        q["perspective_ledger"]={"question":"What does technosphere enable?",
          "perspectives":[{"kind":"human","name":"human","technosphere_relation":"benefits",
              "effects":[{"dimension":"connectivity","direction":"benefit","evidence_status":"hypothesis"}]}]}
        r=assess(q)
        self.assertEqual(r["status"],"NEI")
        self.assertEqual(r["ecological_gate"]["status"],"REVIEW_COMPETING_SERIOUS_ACTION_AND_INACTION_RISKS")
    def test_invalid_perspective_ledger_not_green(self):
        q=copy.deepcopy(P)
        q["perspective_ledger"]={"question":"?","perspectives":[]}
        self.assertEqual(assess(q)["status"],"NEI")
    def test_legacy_severity_cannot_be_called_action_causation(self):
        q=copy.deepcopy(P)
        for key in ("case_id","baseline_ecological_state","projected_action_delta","counterfactual_inaction"):
            q.pop(key)
        q["ecological_impact"]={"severity":"severe","documented_boundary_exceedance":True}
        self.assertEqual(assess(q)["status"],"NEI")
    def test_conflicting_action_reports_require_review(self):
        q=copy.deepcopy(P)
        conflicting=copy.deepcopy(q)
        conflicting["projected_action_delta"]["harm_severity"]="severe"
        q["prior_claims"]=[conflicting]
        self.assertEqual(assess(q)["status"],"NEI")
        self.assertEqual(len(assess(q)["ecological_gate"]["conflicts"]),1)
    def test_incomparable_time_horizons_do_not_pass_review(self):
        q=copy.deepcopy(P);q["counterfactual_inaction"]["horizon"]="long"
        r=assess(q)
        self.assertEqual(r["status"],"NEI")
        self.assertEqual(r["ecological_gate"]["status"],"REVIEW_INCOMPARABLE_HORIZONS")
    def test_unknown_repair_risk_not_overridden_by_severe_inaction(self):
        q=copy.deepcopy(P)
        q["projected_action_delta"]["harm_severity"]="unknown"
        q["projected_action_delta"]["irreversibility"]="unknown"
        q["projected_action_delta"]["boundary_effect"]="unknown"
        r=assess(q)
        self.assertEqual(r["status"],"NEI")
        self.assertEqual(r["ecological_gate"]["status"],"REVIEW_UNRESOLVED_COUNTERFACTUAL")
    def test_disputed_inaction_cost_cannot_be_discarded(self):
        q=copy.deepcopy(P)
        prior=copy.deepcopy(q)
        prior["counterfactual_inaction"]["harm_severity"]="low"
        prior["counterfactual_inaction"]["irreversibility"]="reversible"
        prior["counterfactual_inaction"]["boundary_effect"]="unchanged"
        q["prior_claims"]=[prior]
        r=assess(q)
        self.assertEqual(r["status"],"NEI")
        self.assertTrue(any(x["stage"]=="counterfactual_inaction" for x in r["ecological_gate"]["conflicts"]))
    def test_no_unmeasured_success(self):
        q=copy.deepcopy(P);q["outcome"]={"observed_value":"improvement"}
        self.assertEqual(assess(q)["status"],"NEI")
    def test_outcome_requires_causal_review(self):
        q=copy.deepcopy(P)
        q["outcome"]=dict(observed_value=1,baseline_value=2,unit="unit",
            measured_at=STAMP,independent_source="separate measurement",
            confounders="weather",attribution_method="not established")
        self.assertEqual(assess(q)["status"],"OBSERVED_OUTCOME_REQUIRES_CAUSAL_REVIEW")
if __name__=="__main__":unittest.main()