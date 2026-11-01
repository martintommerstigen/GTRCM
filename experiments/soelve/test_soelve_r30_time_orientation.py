#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r30_time_orientation import main,orientation,pair,spect_pair
class R30Tests(unittest.TestCase):
 def test_nonzero_oriented_timelike(self):
  x,y,px,py=pair(s.Integer(100),s.Integer(1))
  self.assertEqual(spect_pair(x,y)["causal_class"],"timelike")
  self.assertEqual(orientation(x,y,px,py),s.Rational(101,3)*s.sqrt(3))
 def test_reverse_and_conjugate(self):
  x,y,px,py=pair(s.Integer(100),s.Integer(1))
  C=orientation(x,y,px,py)
  self.assertEqual(orientation(y,x,py,px),-C)
  self.assertEqual(orientation(x.conjugate(),y.conjugate(),px.conjugate(),py.conjugate()),-C)
 def test_spacelike_nonzero_orientation_not_future(self):
  x,y,px,py=pair(s.Integer(2),s.Integer(1))
  self.assertEqual(spect_pair(x,y)["causal_class"],"spacelike")
  self.assertNotEqual(orientation(x,y,px,py),0)
 def test_full(self):
  self.assertTrue(main()["time_orientation_changes_sign_under_conjugation"])
if __name__=="__main__":unittest.main()
