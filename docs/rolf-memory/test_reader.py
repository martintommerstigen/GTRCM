"""Independent, standalone tests for the private Rolf portable-memory folder.

Run from the GTRCM repository root:
python3 docs/rolf-memory/test_reader.py
Only needs the two files in this folder, no Greg access or extra Python packages.
"""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'transport/memory'))
import portable_seed as ps

class PortableReaderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.blob=json.loads((ROOT/'ROLF_PORTABLE_SEED_20261122.json').read_text(encoding='utf8'))
        cls.snapshot=ps.validate(cls.blob)

    def test_file_integrity(self):
        self.assertEqual(self.snapshot['schema'],'rolf.portable_memory/1')
        self.assertGreaterEqual(len(self.snapshot['contents']['topics']),8)

    def test_no_personal_conversation_data(self):
        self.assertFalse(any(n['id'].startswith('martin')
                             for n in self.snapshot['contents']['topic_tree']))
        self.assertEqual(ps.disallowed_private_text(self.snapshot),[])
        self.assertNotIn('Billund',json.dumps(self.snapshot))

    def test_gaia_sources_are_provisional(self):
        x=ps.answer('Gaia individuasjon',self.blob,'tiny')
        gaia=next(item for item in x['topics'] if item['id']=='gaia')
        self.assertTrue(gaia['source_leads'])
        self.assertEqual(x['source_status'],'LOCAL_SNAPSHOT_NOT_LIVE_VERIFICATION')
        self.assertTrue(x['not_model_activation'])

    def test_gr_no_derived_new_physics(self):
        x=ps.answer('GR GTRCM',self.blob,'short')
        gtrcm=next(item for item in x['topics'] if item['id']=='gtrcm')
        self.assertEqual(gtrcm['evidence_class'],
                         'SPECULATIVE_RESEARCH_NOT_ESTABLISHED_PHYSICS')
        self.assertIn('gtrcm_research',
                      [t['id'] for t in x['relevant_historical_corrections']])

    def test_unrelated_personal_topic_is_not_broadcast(self):
        x=ps.answer('Danmark i vår',self.blob)
        self.assertTrue(x['no_curated_answer'])

    def test_manipulated_copy_is_rejected(self):
        altered=copy.deepcopy(self.blob)
        altered['payload']['contents']['topics'][0]['tiny']='forged'
        with self.assertRaises(ValueError):
            ps.validate(altered)

if __name__=='__main__':
    unittest.main()
