#!/usr/bin/env python3
import unittest
from soelve_r35_witness_budget import bayes_error,minimum_odd,main
class R35(unittest.TestCase):
 def test_odd_even_tie(self):
  for n in (3,21,101):
   self.assertAlmostEqual(bayes_error(n),bayes_error(n+1),places=9)
 def test_exact_threshold(self):
  n=minimum_odd(.05)
  self.assertEqual(n,4675)
  self.assertLessEqual(bayes_error(n),.05)
  self.assertGreater(bayes_error(n-2),.05)
 def test_other_thresholds(self):
  self.assertEqual(minimum_odd(.1),2837)
  self.assertEqual(minimum_odd(.01),9349)
 def test_all(self):
  self.assertEqual(main()["exact_binomial_model_counts"][1][
      "controlled_adjacent_swap_operations_required"],14025)
if __name__=="__main__":unittest.main()
