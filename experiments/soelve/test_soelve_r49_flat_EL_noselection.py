#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r49_flat_EL_noselection import run,P_A,P_B,GAP
class R49(unittest.TestCase):
 def test_distinct_probabilities(self):
  self.assertEqual(P_B-P_A,GAP)
 def test_no_action_variation(self):
  r=run()
  self.assertEqual(r["first_action_variation_all_t"],"0")
  self.assertEqual(r["second_action_variation_all_t"],"0")
 def test_same_apparatus(self):
  for row in run()["exact_samples"]:
   self.assertEqual(row["shared_apparatus_mass"],"1/12")
 def test_nonzero_operational_slope(self):
  self.assertGreater(GAP,0)
 def test_all(self):
  self.assertTrue(run()["all_local_official_CFS_temporal_C_zero"])
if __name__=="__main__":unittest.main()
