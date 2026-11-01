#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r33_direct_cfs_orientation_witness import (
 verify_controlled_gate,model,run,digits,cyclic)
class R33Tests(unittest.TestCase):
 def test_162_basis_permutation(self):
  self.assertTrue(verify_controlled_gate())
  self.assertEqual(len(set(cyclic(i) for i in range(81))),81)
 def test_exact_direct_timelike_cfs_response(self):
  r=model()
  self.assertEqual(r["official_CFS_time_orientation"],"101*sqrt(3)/3")
  self.assertEqual(s.sympify(r["one_physical_witness_probability_Y_plus"]),
                   s.Rational(1,2)-s.sqrt(3)/144)
 def test_full_conjugation_reference(self):
  a=model(conjugate=False); b=model(conjugate=True)
  self.assertEqual(s.simplify(s.sympify(a["one_physical_witness_probability_Y_plus"])+
                             s.sympify(b["one_physical_witness_probability_Y_plus"])),1)
 def test_combined(self):
  self.assertTrue(run()["crucial_conclusion"].startswith("A dedicated"))
if __name__=="__main__":unittest.main()
