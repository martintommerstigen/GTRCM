import copy,hashlib,json,unittest
from gbif_bombus import parse,ObservationError
MATCH={"usageKey":1340278,"genusKey":1340278,"rank":"GENUS",
       "status":"ACCEPTED","matchType":"EXACT","genus":"Bombus","kingdom":"Animalia"}
COUNT={"count":7391,"limit":0,"offset":0,"results":[]}
def payload(value):return json.dumps(value).encode()
STAMP="2026-11-18T19:45:00Z"
class GBIFTests(unittest.TestCase):
    def test_bounded_record_count_not_bee_abundance(self):
        r=parse(payload(MATCH),payload(COUNT),year=2025,retrieved_at=STAMP)
        self.assertEqual(r["record_count"],7391)
        self.assertEqual(r["status"],"OBSERVED_DATABASE_RESPONSE_NOT_ECOLOGICAL_POPULATION_TREND")
        self.assertTrue(r["database_record_count_is_not_population_abundance"])
        self.assertFalse(r["sampling_effort_available"])
        self.assertEqual(r["taxon"],"Bombus")
        self.assertIn("year=2025",r["count_query_url_claim"])
    def test_wrong_taxon_rejected(self):
        q=copy.deepcopy(MATCH);q["genus"]="Apis"
        with self.assertRaises(ObservationError):parse(payload(q),payload(COUNT),year=2025,retrieved_at=STAMP)
    def test_wrong_key_rejected(self):
        q=copy.deepcopy(MATCH);q["usageKey"]=123
        with self.assertRaises(ObservationError):parse(payload(q),payload(COUNT),year=2025,retrieved_at=STAMP)
    def test_ambiguous_taxonomic_match_rejected(self):
        q=copy.deepcopy(MATCH);q["matchType"]="HIGHERRANK"
        with self.assertRaises(ObservationError):parse(payload(q),payload(COUNT),year=2025,retrieved_at=STAMP)
    def test_negative_count_rejected(self):
        q={"count":-1,"limit":0,"offset":0}
        with self.assertRaises(ObservationError):parse(payload(MATCH),payload(q),year=2025,retrieved_at=STAMP)
    def test_boolean_count_rejected(self):
        q={"count":True,"limit":0,"offset":0}
        with self.assertRaises(ObservationError):parse(payload(MATCH),payload(q),year=2025,retrieved_at=STAMP)
    def test_unexpected_query_limit_rejected(self):
        q={"count":7391,"limit":10,"offset":0}
        with self.assertRaises(ObservationError):parse(payload(MATCH),payload(q),year=2025,retrieved_at=STAMP)
    def test_future_year_rejected(self):
        with self.assertRaises(ObservationError):parse(payload(MATCH),payload(COUNT),year=2027,retrieved_at=STAMP)
    def test_no_inferred_tech_benefit(self):
        r=parse(payload(MATCH),payload(COUNT),year=2025,retrieved_at=STAMP)
        self.assertIn("effect of technosphere on Bombus",r["not_inferred"])
        self.assertIn("bee preferences",r["not_inferred"])
    def test_byte_hash_bound(self):
        raw=payload(COUNT);r=parse(payload(MATCH),raw,year=2025,retrieved_at=STAMP)
        self.assertEqual(r["raw_count_sha256"],hashlib.sha256(raw).hexdigest())
if __name__=="__main__":unittest.main()