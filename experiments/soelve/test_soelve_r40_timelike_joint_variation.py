#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r40_timelike_joint_variation import run,action,boundedness,Lstar,lam
class R40(unittest.TestCase):
 def test_interior(self):
  self.assertGreater(Lstar,0)
  self.assertLess(Lstar,1)
  self.assertEqual(s.diff(action(lam),lam).subs(lam,Lstar),0)
 def test_boundedness(self):
  self.assertLess(boundedness(Lstar),2)
 def test_minimum(self):
  self.assertEqual(action(Lstar),s.Rational(592091908,1249430625))
  self.assertGreater(action(0),action(Lstar))
 def test_full(self):
  self.assertTrue(run()["timelike_pair"])
if __name__=="__main__":unittest.main()
