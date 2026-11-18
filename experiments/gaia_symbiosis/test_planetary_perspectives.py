import copy,unittest
from planetary_perspectives import examine
P={"question":"What different futures could planetary technological organization make possible?",
   "perspectives":[
    {"kind":"human","name":"person","technosphere_relation":"depends",
     "effects":[{"dimension":"communication","direction":"benefit","evidence_status":"hypothesis"}]},
    {"kind":"species","name":"bee","technosphere_relation":"not_required",
     "effects":[{"dimension":"habitat response","direction":"unknown","evidence_status":"unknown"}]},
    {"kind":"planetary_process","name":"Gaia systemic organization","technosphere_relation":"unknown",
     "effects":[{"dimension":"planetary observation","direction":"mixed","evidence_status":"hypothesis"}]}]}
class PerspectiveTests(unittest.TestCase):
    def test_nonhuman_has_own_unforced_perspective(self):
        r=examine(P)
        self.assertEqual(r["status"],"MULTIPLE_PERSPECTIVES_NO_GLOBAL_VERDICT")
        self.assertFalse(r["positive_for_gaia_inferred"])
        self.assertFalse(r["all_participants_need_technosphere_inferred"])
        self.assertEqual(len(r["perspectives"]),3)
    def test_technosphere_enabling_hypothesis_is_not_global_good(self):
        r=examine(P)
        self.assertEqual(r["effects"][0]["direction"],"benefit")
        self.assertEqual(r["effects"][0]["evidence_status"],"hypothesis")
        self.assertFalse(r["positive_for_gaia_inferred"])
    def test_bee_not_assumed_to_need_technosphere(self):
        r=examine(P)
        self.assertEqual(r["perspectives"][1]["technosphere_relation"],"not_required")
        self.assertEqual(r["effects"][1]["direction"],"unknown")
    def test_observed_conflicts_are_not_averaged(self):
        q=copy.deepcopy(P)
        q["perspectives"][0]["effects"]=[{"dimension":"access","direction":"benefit",
           "evidence_status":"observed","source_refs":["verified-reference-0001"]}]
        q["perspectives"][1]["effects"]=[{"dimension":"habitat","direction":"harm",
           "evidence_status":"observed","source_refs":["verified-reference-0002"]}]
        r=examine(q)
        self.assertTrue(r["conflicting_observed_effect_signs"])
        self.assertFalse(r["positive_for_gaia_inferred"])
    def test_unknown_not_silently_bad(self):
        r=examine(P)
        self.assertIn(r["effects"][1],r["uncertain_or_hypothetical_effects"])
        self.assertFalse(r["execution_authorized"])
    def test_missing_source_for_observed_rejected(self):
        q=copy.deepcopy(P);q["perspectives"][1]["effects"][0]["evidence_status"]="observed"
        with self.assertRaises(ValueError):examine(q)
    def test_empty_question_rejected(self):
        q=copy.deepcopy(P);q["question"]=" "
        with self.assertRaises(ValueError):examine(q)
    def test_duplicate_subject_rejected(self):
        q=copy.deepcopy(P);q["perspectives"].append(copy.deepcopy(P["perspectives"][1]))
        with self.assertRaises(ValueError):examine(q)
    def test_unknown_direction_not_an_exception(self):
        self.assertEqual(examine(P)["effects"][1]["direction"],"unknown")
    def test_no_automatic_action(self):
        self.assertFalse(examine(P)["execution_authorized"])
if __name__=="__main__":unittest.main()