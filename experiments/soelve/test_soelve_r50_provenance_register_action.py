#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r50_provenance_register_action import (
  tagged_measures,joint_action,action_poly,full_check,run,
  A_SELF,B_SELF,AB_CROSS,OPT,MIN,T)
class R50(unittest.TestCase):
 def test_both_same_instrument(self):
  a,b=tagged_measures()
  self.assertEqual([p for v,p,k in a if k=="apparatus_r0"],[s.Rational(1,12)])
  self.assertEqual([p for v,p,k in b if k=="apparatus_r0"],[s.Rational(1,12)])
 def test_all_lifted_kernel_contractions(self):
  a,b=tagged_measures()
  self.assertEqual(joint_action(a,a),A_SELF)
  self.assertEqual(joint_action(b,b),B_SELF)
  self.assertEqual(joint_action(a,b),AB_CROSS)
 def test_new_unique_minimum(self):
  self.assertEqual(s.solve(s.diff(action_poly(T),T),T),[OPT])
  self.assertEqual(action_poly(OPT),MIN)
 def test_not_flat(self):
  self.assertNotEqual(s.diff(action_poly(T),T),0)
 def test_old_P0_probe_rank_exceeds_spin_one(self):
  self.assertGreater(full_check()[2]["rank_of_old_P0_times_identity_R"],2)
 def test_all(self):
  self.assertTrue(run()["new_action_varies_along_old_flat_family"])
if __name__=="__main__":unittest.main()
