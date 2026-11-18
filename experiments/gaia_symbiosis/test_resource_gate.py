import copy,unittest
from resource_gate import assess_run
A={"regime":"toy v1","assumptions":["local A","stationary B"],
   "intervention":"cut one link","observable":"recovery after 3 steps",
   "falsifier":"no effect when link cut"}
H=[dict(A,status="NEG",evidence_url="https://github.com/example/research/commit/abc")]
class ResourceTests(unittest.TestCase):
    def test_identical_requires_review_not_block(self):
        r=assess_run(A,H)
        self.assertEqual(r["status"],"REVIEW_EXISTING_RESULT")
        self.assertFalse(r["automatically_blocked"])
        self.assertIsNone(r["estimated_energy_saved"])
    def test_new_falsifier_not_false_duplicate(self):
        b=dict(A,falsifier="effect occurs after 4 steps")
        r=assess_run(b,H)
        self.assertEqual(r["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
    def test_new_intervention_not_false_duplicate(self):
        b=dict(A,intervention="cut BOTH links")
        self.assertEqual(assess_run(b,H)["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
    def test_missing_evidence_is_not_claimed_duplicate(self):
        h=[dict(A,status="NEG",evidence_url="")]
        r=assess_run(A,h)
        self.assertEqual(r["status"],"POSSIBLY_NEW_TEST_NOT_APPROVED")
        self.assertEqual(r["unverified_history_records"],[0])
    def test_no_unsafe_inference(self):
        self.assertEqual(assess_run(A,[])["exact_signature_matches"],[])
    def test_missing_candidate_rejected(self):
        a=copy.deepcopy(A);a.pop("falsifier")
        with self.assertRaises(ValueError):assess_run(a,H)
    def test_wrong_history_rejected(self):
        with self.assertRaises(ValueError):assess_run(A,{"fake":"archive"})
    def test_signature_order_irrelevant(self):
        b=dict(reversed(list(A.items())))
        self.assertEqual(assess_run(b,H)["status"],"REVIEW_EXISTING_RESULT")
if __name__=="__main__":unittest.main()