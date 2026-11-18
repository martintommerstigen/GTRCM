import copy,json,unittest
from gaia_projection import project
CO2={"kind":"OBSERVATION","status":"MEASURED_SOURCE_DATA_NOT_ACTION_IMPACT",
     "indicator":"global_marine_surface_co2_monthly_mean","source_sha256":"sha256someco2",
     "value_ppm":426.10,"latest_month":"2026-07"}
GBIF={"kind":"OCCURRENCE_DATABASE_RECORD_COUNT","status":"OBSERVED_DATABASE_RESPONSE_NOT_ECOLOGICAL_POPULATION_TREND",
      "taxon":"Bombus","gbif_taxon_key":1340278,"raw_count_sha256":"sha256somegbif",
      "record_count":7391,"record_year":2025}
def raw(x):return json.dumps(x).encode()
class ProjectionTests(unittest.TestCase):
    def test_two_distinct_sources_preserved(self):
        r=project(raw(CO2),raw(GBIF))
        self.assertEqual([x["id"] for x in r["values"]],["atmospheric_co2","bombus_occurrence_records"])
        self.assertEqual(r["values"][0]["unit"],"ppm")
        self.assertEqual(r["values"][1]["unit"],"database_records_not_individuals")
    def test_no_global_score_or_automatic_action(self):
        r=project(raw(CO2),raw(GBIF))
        self.assertIsNone(r["common_good_score"])
        self.assertFalse(r["permission_to_act"])
        self.assertEqual(r["model_actions_triggered"],[])
        self.assertFalse(r["ecological_benefit_inferred"])
    def test_wrong_gbif_class_rejected(self):
        q=copy.deepcopy(GBIF);q["status"]="POPULATION_TREND"
        with self.assertRaises(ValueError):project(raw(CO2),raw(q))
    def test_wrong_co2_source_rejected(self):
        q=copy.deepcopy(CO2);q["kind"]="SIMULATION"
        with self.assertRaises(ValueError):project(raw(q),raw(GBIF))
    def test_missing_provenance_rejected(self):
        q=copy.deepcopy(GBIF);q["raw_count_sha256"]=None
        with self.assertRaises(ValueError):project(raw(CO2),raw(q))
    def test_no_relabel_bee_taxon(self):
        q=copy.deepcopy(GBIF);q["taxon"]="Apis"
        with self.assertRaises(ValueError):project(raw(CO2),raw(q))
    def test_negative_bee_count_rejected(self):
        q=copy.deepcopy(GBIF);q["record_count"]=-1
        with self.assertRaises(ValueError):project(raw(CO2),raw(q))
    def test_false_bee_boolean_count_rejected(self):
        q=copy.deepcopy(GBIF);q["record_count"]=True
        with self.assertRaises(ValueError):project(raw(CO2),raw(q))
    def test_no_core_mutation(self):
        self.assertEqual(project(raw(CO2),raw(GBIF))["boundary"],"SKIN_READ_ONLY_FILE; CORE_UNCHANGED")
    def test_open_question_retained(self):
        self.assertIn("cannot yet observe",project(raw(CO2),raw(GBIF))["open_question"])
if __name__=="__main__":unittest.main()