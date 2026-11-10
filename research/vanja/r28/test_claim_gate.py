import copy
import unittest
from claim_gate import validate_claim, validate_manifest

SHA = 'a' * 40
H = 'b' * 64
SRC = {'repo':'martintommerstigen/GTRCM','ref':'main','path':'NEGATIVE_RESULTS.md',
       'blob_sha':SHA,'url':'https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md',
       'read_scope':'original-content'}
BASE = {'id':'G3-OPEN','kind':'blocked','state':'blocked','premises':['P0','P1a'],
        'sources':[SRC], 'limitations':['R16/R17 underdetermination']}
PRED = {'observable':'registered ratio','unit':'dimensionless','gtrcm_value':'0.4',
        'rival_value':'0.6','falsifier':'95% interval excludes 0.4',
        'uncertainty_model':'pre-locked binomial','calibration_plan':'independent calibration',
        'data_separation':'sealed independent future run','protocol_sha256':H,
        'lock_utc':'2026-11-10T20:00:00Z'}

class GateTest(unittest.TestCase):
    def test_blocked_honest(self): self.assertEqual(validate_claim(BASE), [])
    def test_missing_source(self):
        c=copy.deepcopy(BASE); c['sources']=[]
        self.assertTrue(validate_claim(c))
    def test_invalid_blob(self):
        c=copy.deepcopy(BASE); c['sources'][0]['blob_sha']='bad'
        self.assertIn('source 0 invalid git blob SHA', validate_claim(c))
    def test_no_prediction_promotion(self):
        c={**BASE,'kind':'prospective-locked-prediction'}
        self.assertIn('missing locked prediction',validate_claim(c))
    def test_equal_rivals_rejected(self):
        c={**BASE,'kind':'prospective-locked-prediction','prediction':{**PRED,'rival_value':'0.4'}}
        self.assertIn('no discriminating numeric prediction',validate_claim(c))
    def test_invalid_protocol_hash(self):
        c={**BASE,'kind':'prospective-locked-prediction','prediction':{**PRED,'protocol_sha256':'x'}}
        self.assertIn('invalid protocol SHA256',validate_claim(c))
    def test_holdout_before_lock(self):
        c={**BASE,'kind':'prospective-locked-prediction','prediction':PRED,'data_access_utc':'2026-11-10T19:59:59Z'}
        self.assertIn('holdout accessed before or at protocol lock',validate_claim(c))
    def test_lock_timestamp_malformed(self):
        c={**BASE,'kind':'prospective-locked-prediction','prediction':{**PRED,'lock_utc':'2026-11-10T20:00:00'}}
        self.assertIn('invalid lock/access timestamps',validate_claim(c))
    def test_simulation_cannot_certify_prediction(self):
        c={**BASE,'kind':'prospective-locked-prediction','prediction':PRED,'state':'tested-simulated'}
        self.assertIn('simulation cannot certify empirical predictive class',validate_claim(c))
    def test_live_requires_evidence(self):
        c={**BASE,'state':'tested-live'}
        self.assertIn('tested-live missing raw_data_sha256',validate_claim(c))
    def test_replication_requires_independent_source(self):
        c={**BASE,'kind':'independent-replication','prediction':PRED}
        self.assertIn('replication missing independent_source',validate_claim(c))
    def test_duplicate_id(self):
        self.assertIn('duplicate claim IDs',validate_manifest({'claims':[BASE,copy.deepcopy(BASE)]}))
    def test_malformed_claim_object(self):
        self.assertIn('claim must be object',validate_claim('invalid'))
    def test_malformed_blob_type(self):
        c=copy.deepcopy(BASE); c['sources'][0]['blob_sha']=123
        self.assertIn('source 0 invalid git blob SHA',validate_claim(c))
    def test_malformed_manifest_entry(self):
        self.assertTrue(validate_manifest({'claims':[BASE,42]}))
    def test_invalid_premises_type(self):
        c={**BASE,'premises':'P0'}
        self.assertIn('premises must be list',validate_claim(c))
    def test_numeric_prediction_metadata_not_proof(self):
        c={**BASE,'kind':'prospective-locked-prediction','prediction':PRED}
        self.assertEqual(validate_claim(c),[]) # schema-valid is NOT verified physical evidence

if __name__=='__main__': unittest.main()
