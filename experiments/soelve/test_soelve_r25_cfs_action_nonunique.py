#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r25_cfs_action_nonunique import run,projector,lagrangian,finite_uniform
class CausalActionR25(unittest.TestCase):
 def test_exact_spectrum(self):
  p=projector(s.S.Zero)*projector(s.pi/3)
  self.assertEqual(p.eigenvals(),{s.Rational(1,4):1,s.S.Zero:1})
  self.assertEqual(lagrangian(0,s.pi/3),s.Rational(1,32))
 def test_three_four_five(self):
  self.assertTrue(all(finite_uniform(n)["causal_action"]=="3/16" for n in (3,4,5)))
 def test_distinct_pair_probes(self):
  self.assertEqual(finite_uniform(3)["self_pair_probability"],"1/3")
  self.assertEqual(finite_uniform(4)["self_pair_probability"],"1/4")
 def test_result(self):
  self.assertTrue(run()["uniform_n_ge_3_all_minimize"])
if __name__=="__main__":unittest.main()
