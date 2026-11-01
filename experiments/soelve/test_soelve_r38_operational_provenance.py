#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r38_operational_provenance import run,aggregate_source,copies,independent
from soelve_r37_fixed_instrument_third_moment import distribution
class R38(unittest.TestCase):
 def setUp(self):
  self.a=aggregate_source(distribution(s.pi/3))
  self.b=aggregate_source(distribution(s.pi/2))
 def test_same_one_two(self):
  self.assertEqual(copies(self.a,1),copies(self.b,1))
  self.assertEqual(copies(self.a,2),copies(self.b,2))
 def test_third_diff(self):
  self.assertNotEqual(copies(self.a,3),copies(self.b,3))
 def test_independent_all_same(self):
  for n in (1,2,3):
   self.assertEqual(independent(n,copies(self.a,1)),independent(n,copies(self.b,1)))
 def test_full(self):
  self.assertTrue(run()["physical_provenance_register"]["partial_trace_register_yields_correlated_Q3"])
if __name__=="__main__":unittest.main()
