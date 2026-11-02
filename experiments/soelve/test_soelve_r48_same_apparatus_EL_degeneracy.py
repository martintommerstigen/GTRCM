#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r48_same_apparatus_EL_degeneracy import (
  proof,run,raw_moment,hesse_sic,mub)
class R48(unittest.TestCase):
 def test_sic_complete(self):
  self.assertEqual(len(hesse_sic()),9)
 def test_mub_complete(self):
  self.assertEqual(len(mub()),12)
 def test_same_apparatus_atom(self):
  self.assertEqual(proof()[2]["shared_apparatus_mass"],"1/12")
 def test_different_third(self):
  d=proof()[2]
  self.assertEqual(s.sympify(d["B_minus_A"]),s.Rational(6121,1375000))
 def test_same_EL(self):
  self.assertIn("b²",run()["invariant_and_operational_values"]["both_full_trace1_EL_conditions"])
if __name__=="__main__":unittest.main()
