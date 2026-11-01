#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r36_cfs_observer_in_measure import verify,plan,moments,action,run,samples
class R36(unittest.TestCase):
 def test_global_bound(self):
  self.assertEqual(verify()["full_complex_projector_sector_global_minimum"],"1/6")
 def test_joint_response_2design(self):
  for e in (s.S.Zero,s.Rational(1,16),s.Rational(1,6),s.Rational(1,4)):
   p,w,_=plan(e)
   total,m,M=moments(p,w)
   self.assertEqual(total,1);self.assertEqual(m,s.zeros(3,1))
   self.assertEqual(M,s.eye(3)/3)
   self.assertEqual(action(m,M),s.Rational(1,6))
 def test_source_change(self):
  rows=samples()
  self.assertEqual(rows[0]["mean_source_only_overlap_with_apparatus"],"1/2")
  self.assertEqual(rows[-1]["mean_source_only_overlap_with_apparatus"],"1/3")
 def test_capacity(self):
  self.assertEqual(verify()["maximal_north_apparatus_mass"],"1/4")
 def test_full(self):
  self.assertEqual(run()["proof"]["older_real_plane_minimum"],"3/16")
if __name__=="__main__":unittest.main()
