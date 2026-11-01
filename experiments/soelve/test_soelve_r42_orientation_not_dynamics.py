#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r42_orientation_not_dynamics import run,symbolic
from soelve_r41_support_variation import state
class R42(unittest.TestCase):
 def test_temporal_even_exact(self):
  q,C,D,odd=symbolic()
  self.assertEqual(s.simplify(C-C.subs(q,-q)),0)
 def test_action_odd_nonzero(self):
  q,C,D,odd=symbolic()
  self.assertNotEqual(odd,0)
 def test_both_feasible(self):
  for q in (-s.Rational(1,1000),s.Rational(1,1000)):
   self.assertLess(state(q)['boundedness'],2)
   self.assertGreater(state(q)['discriminant'],0)
 def test_actual_same_C(self):
  self.assertEqual(state(-s.Rational(1,1000))['C'],state(s.Rational(1,1000))['C'])
 def test_full(self):
  self.assertIn('not sufficient',run()['status'])
if __name__=='__main__':unittest.main()
