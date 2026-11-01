#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r44_timelike_fixed_spectra_global_no_go import run,A,B,floor,opt_lam
class R44(unittest.TestCase):
 def test_strict_global_bound_identity(self):
  w=s.symbols('w',real=True)
  self.assertEqual(s.simplify(A*w*w+B*(1-w)**2-floor-(A+B)*(w-opt_lam)**2),0)
 def test_opt_weight(self):
  self.assertEqual(opt_lam,s.Rational(289,2789))
 def test_spacelike_attains_global_minimum(self):
  r=run()
  self.assertEqual(r['cross_classification'],'spacelike')
  self.assertEqual(r['global_minimum_action'],'2601/5578')
 def test_boundedness_and_nonzero_C(self):
  r=run()
  self.assertLess(s.sympify(r['boundedness_T']),2)
  self.assertNotEqual(s.sympify(r['temporal_scalar_C_even_though_spacelike']),0)
 def test_temporal_obstruction(self):
  self.assertTrue(run()['temporal_direction_not_defined_for_spacelike'])
if __name__=='__main__':unittest.main()
