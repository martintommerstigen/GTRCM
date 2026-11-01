#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r31_action_orientation import main,invariants
class R31Tests(unittest.TestCase):
 def test_timelike_pair(self):
  a=invariants(100,1)
  self.assertEqual(a["causal_pair_class"],"timelike")
  self.assertEqual(a["time_orientation"],s.Rational(101,3)*s.sqrt(3))
 def test_complete_scalar_invariance(self):
  for alpha,beta in ((2,1),(100,1)):
   a=invariants(alpha,beta);b=invariants(alpha,beta,True)
   for key in ("causal_action","boundedness_T","trace","volume"):
    self.assertEqual(a[key],b[key])
   self.assertEqual(a["time_orientation"],-b["time_orientation"])
 def test_all(self):
  self.assertTrue(main()["opposite_official_CFS_time_orientation"])
if __name__=="__main__":unittest.main()
