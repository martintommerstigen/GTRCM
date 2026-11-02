#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r51_memory_EL_instability import (
  run,weights,action,checks,S0,APP,WH,WL,DEL)
class R51Tests(unittest.TestCase):
 def test_mass_and_action(self):
  self.assertEqual(sum(weights()),1)
  self.assertEqual(action(weights()),S0)
 def test_same_apparatus(self):
  self.assertEqual(APP,s.Rational(1,12))
 def test_support_not_stationary(self):
  self.assertNotEqual(WH/2,WL/2)
 def test_source_only_descent(self):
  self.assertLess((DEL*(WL-WH)+DEL**2).subs(DEL,s.Rational(1,1000)),0)
 def test_new_orthogonal_operator_descent(self):
  self.assertLess((-WH*DEL+DEL**2).subs(DEL,s.Rational(1,1000)),0)
 def test_complete(self):
  self.assertTrue(run()["source_weight_descent_while_apparatus_fixed"])
if __name__=="__main__":unittest.main()
