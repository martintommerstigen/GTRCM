#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r52_partial_record_response import validate,run,action_A,action_B,action,t,OPT
class R52Tests(unittest.TestCase):
 def test_no_memory_reproduces_old_CFS_action(self):
  self.assertEqual(action(0,t),s.Rational(1,12))
 def test_any_positive_strength_splits(self):
  for val in (s.Rational(1,100),s.Rational(1,4),s.S.One):
   self.assertGreater(action_A(val),action_B(val))
 def test_fixed_apparatus_record(self):
  self.assertIn("same r0",run()["shared_P0_instrument_label_and_mass"])
 def test_unique_optimum_conditional(self):
  self.assertEqual(s.simplify(s.diff(action(s.Rational(1,3),t),t).subs(t,OPT)),0)
 def test_complete(self):
  self.assertTrue(bool(validate()))
if __name__=="__main__":unittest.main()
