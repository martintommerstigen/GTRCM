#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r47_full_EL_rank2_stability import (
 run,verify,ell_formula,S0,insertion_action,insertion_T,
 replacement_action,b,eps)
class R47(unittest.TestCase):
 def test_full_EL_gap(self):
  self.assertEqual(s.simplify(ell_formula(b)-S0-(b+b*b)/12),0)
 def test_insertion_derivative(self):
  self.assertEqual(s.simplify(s.diff(insertion_action(b,eps),eps).subs(eps,0)-(b+b*b)/6),0)
 def test_one_atom_support_change(self):
  self.assertEqual(replacement_action(s.Rational(1,5))-S0,s.Rational(13,3600))
 def test_slack(self):
  self.assertLess(insertion_T(s.Rational(1,5),s.Rational(1,100)),2)
 def test_direct_full_sources(self):
  self.assertTrue(verify()["all_12_source_ell_checks"])
 def test_all(self):
  self.assertTrue(run()["EL_equality_iff_positive_rank1"])
if __name__=="__main__":unittest.main()
