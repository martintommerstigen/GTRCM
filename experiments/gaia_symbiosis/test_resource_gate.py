import copy,unittest
from resource_gate import assess_run
A={"regime":"toy v1","assumptions":["local A","stationary B"],
 "intervention":"cut one link","observable":"recovery after 3 steps",
 "falsifier":"no effect when link cut"}
H=[dict(A,status="NEG",evidence_stage="verified",evidence_url="https://github.com/example/research/commit/abc")]
class ResourceTests(unittest.TestCase):
    def test_prior_claim_requires_review_not_block(self):
        r=assess_run(A,H)
        self.assertEqual(r["status"],"REVIEW_PRIOR_RESULT_CLAIM")
        self.assertFalse(r["automatically_blocked"])
        self.assertIsNone(r["estimated_energy_saved"])
        self.assertFalse(r["reported_verified_result_claims"][0]["source_verified_by_gate"])
    def test_open_question_with_url_is_not_completed(self):
        h=[dict(A,status="OPEN",evidence_stage="question",evidence_url="https://github.com/example/research/issues/1")]
        r=assess_run(A,h)
        self.assertEqual(r["status"],"KNOWN_OPEN_QUESTION")
        self.assertEqual(r["reported_verified_result_claims"],[])
    def test_open_claiming_verified_is_still_open(self):
        h=[dict(A,status="OPEN",evidence_stage="verified",evidence_url="https://github.com/example/research/issues/1")]
        self.assertEqual(assess_run(A,h)["status"],"KNOWN_OPEN_QUESTION")
    def test_representation_is_not_empirical_result(self):
        h=[dict(A,status="REP",evidence_stage="verified",evidence_url="https://github.com/example/research/commit/1")]
        self.assertEqual(assess_run(A,h)["status"],"REVIEW_PRIOR_ATTEMPT_OR_REPRESENTATION")
    def test_reported_is_not_verified(self):
        h=[dict(A,status="NEG",evidence_stage="reported",evidence_url="https://github.com/example/research/issues/1")]
        self.assertEqual(assess_run(A,h)["status"],"REVIEW_PRIOR_ATTEMPT_OR_REPRESENTATION")
    def test_no_stage_is_not_verified(self):
        h=[dict(A,status="NEG",evidence_url="https://github.com/example/research/commit/1")]
        r=assess_run(A,h)
        self.assertEqual(r["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
        self.assertEqual(r["unverified_history_records"],[0])
    def test_new_falsifier_survives(self):
        b=dict(A,falsifier="effect occurs after 4 steps")
        self.assertEqual(assess_run(b,H)["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
    def test_new_intervention_survives(self):
        b=dict(A,intervention="cut BOTH links")
        self.assertEqual(assess_run(b,H)["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
    def test_no_source_does_not_count(self):
        h=[dict(A,status="NEG",evidence_stage="verified",evidence_url="")]
        r=assess_run(A,h)
        self.assertEqual(r["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
    def test_empty_history(self):
        self.assertEqual(assess_run(A,[])["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
    def test_missing_candidate_rejected(self):
        a=copy.deepcopy(A);a.pop("falsifier")
        with self.assertRaises(ValueError):assess_run(a,H)
    def test_wrong_history_rejected(self):
        with self.assertRaises(ValueError):assess_run(A,{"fake":"archive"})
    def test_signature_order_irrelevant(self):
        b=dict(reversed(list(A.items())))
        self.assertEqual(assess_run(b,H)["status"],"REVIEW_PRIOR_RESULT_CLAIM")
    def test_open_not_suppressed_by_partial_prior(self):
        h=[dict(A,status="OPEN",evidence_stage="question",evidence_url="https://github.com/example/r/issues/3"),
           dict(A,status="NEG",evidence_stage="attempted",evidence_url="https://github.com/example/r/issues/4")]
        r=assess_run(A,h)
        self.assertEqual(r["status"],"KNOWN_OPEN_QUESTION")
    def test_open_question_needs_no_anticipated_answer(self):
        r=assess_run({"intent":"explore","open_question":"What difference have we not noticed yet?"},[])
        self.assertEqual(r["status"],"OPEN_INQUIRY_NOT_SUBJECT_TO_RUN_GATE")
        self.assertTrue(r["investigation_allowed_to_propose"])
        self.assertFalse(r["approval_to_execute"])
    def test_free_play_is_not_spent_energy_claim(self):
        r=assess_run({"intent":"explore","open_question":"Can the snail invent a third possibility?"},H)
        self.assertIsNone(r["estimated_energy_saved"])
        self.assertFalse(r["automatically_blocked"])
    def test_execution_cannot_bypass_gates_as_open_inquiry(self):
        with self.assertRaises(ValueError):
            assess_run({"intent":"execute","open_question":"run experiment without parameters"},H)
    def test_empty_open_question_does_not_bypass(self):
        with self.assertRaises(ValueError):
            assess_run({"intent":"explore","open_question":"   "},H)
    def test_incorrect_string_signature_does_not_match(self):
        x=dict(A,assumptions=["local A","stationary C"])
        self.assertEqual(assess_run(x,H)["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
if __name__=="__main__":unittest.main()