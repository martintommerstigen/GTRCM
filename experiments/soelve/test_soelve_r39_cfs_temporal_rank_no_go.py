#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r39_cfs_temporal_rank_no_go import check
from soelve_r30_time_orientation import pair,orientation
class R39(unittest.TestCase):
 def test_rank_one_allows_no_orientation(self):
  x,y,px,py=pair(100,1)
  P=s.diag(1,0,0)
  self.assertEqual(orientation(P,y,P,py),0)
 def test_full_rank_C2_has_no_orientation(self):
  x=s.diag(2,-1);y=s.Matrix([[2,1+s.I],[1-s.I,2]])
  self.assertEqual(orientation(x,y,s.eye(2),s.eye(2)),0)
 def test_H3_nonzero(self):
  x,y,px,py=pair(100,1)
  self.assertEqual(orientation(x,y,px,py),s.Rational(101,3)*s.sqrt(3))
 def test_full(self):
  self.assertTrue(check()["R36_R38_projector_pair_tests"]["all_C_zero"])
if __name__=="__main__":unittest.main()
