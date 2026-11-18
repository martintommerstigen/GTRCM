import copy,hashlib,unittest
from gaia_feedback import SourceError,observe,assess
HEAD=b"# Synthetic test only, NOT NOAA observations\n"
COL=b"year,month,decimal,average,average_unc,trend,trend_unc\n"
ROWS=b"2025,7,2025.54,424.0,0.10,423.30,0.10\n2026,7,2026.54,426.10,0.10,427.55,0.06\n"
STAMP="2026-11-18T18:00:00Z"
P={"action":"request local intervention review","decision_owner":"human manager (not authorized)",
   "observation_refs":["sha256:illustrative-fixture"],
   "expected_effect":"hypothesis","measurement_plan":"independent before/after",
   "resource_cost":"must estimate energy/material budget","stop_rule":"stop on damage",
   "reversibility":"unconfirmed","possible_harms":"resource use",
   "alternatives":"no action","limits":"one global CO2 indicator cannot prove local impact",
   "actor":"human", "human_approval":True,
   "ecological_impact":{"scale":"local","severity":"low","irreversibility":"reversible",
       "nonhuman_affected":[{"type":"ecosystem","name":"local wetland"}],
       "source_refs":["illustrative-source-abc123"],
       "documented_boundary_exceedance":False,
       "monitoring_and_stop":"monitor and stop if harm",
       "alternatives_considered":"no action"}}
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
        q=copy.deepcopy(P);q["ecological_impact"]["severity"]="severe"
        result=assess(q)
        self.assertEqual(result["status"],"NEI")
        self.assertEqual(result["ecological_gate"]["status"],"ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK")
    def test_biosphere_assessment_cannot_be_omitted(self):
        q=copy.deepcopy(P);q.pop("ecological_impact")
        self.assertEqual(assess(q)["status"],"NEI")
    def test_same_guard_on_ai_approved_project(self):
        q=copy.deepcopy(P);q["actor"]="AI";q["ecological_impact"]["irreversibility"]="irreversible"
        self.assertEqual(assess(q)["status"],"NEI")
    def test_complete_ecological_review_not_execution_permission(self):
        q=copy.deepcopy(P)
        r=assess(q)
        self.assertEqual(r["status"],"IKKE_NEI")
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
        q["ecological_impact"]["severity"]="severe"
        q["perspective_ledger"]={"question":"What does technosphere enable?",
          "perspectives":[{"kind":"human","name":"human","technosphere_relation":"benefits",
              "effects":[{"dimension":"connectivity","direction":"benefit","evidence_status":"hypothesis"}]}]}
        r=assess(q)
        self.assertEqual(r["status"],"NEI")
        self.assertEqual(r["ecological_gate"]["status"],"ECOLOGICAL_HOLD_CREDIBLE_SEVERE_RISK")
    def test_invalid_perspective_ledger_not_green(self):
        q=copy.deepcopy(P)
        q["perspective_ledger"]={"question":"?","perspectives":[]}
        self.assertEqual(assess(q)["status"],"NEI")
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