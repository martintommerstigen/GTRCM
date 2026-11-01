#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r27_gns_from_processes import run,gram,left,r,t
class ProcessGNS(unittest.TestCase):
 def test_state_gram_positive(self):
  for p in (s.S.Zero,s.Rational(1,3),s.Rational(2,3),s.S.One):
   g=gram(p)
   self.assertTrue(all(v>=0 for v in g.eigenvals()))
 def test_dimension_changes(self):
  self.assertEqual(gram(0).rank(),6)
  self.assertEqual(gram(1).rank(),1)
 def test_noncommuting_rep(self):
  self.assertNotEqual(left(r)*left(t),left(t)*left(r))
 def test_symbolic(self):
  p=s.symbols("p",real=True)
  self.assertEqual(gram(p).eigenvals(),{1-p:5,1+5*p:1})
 def test_complete(self):
  self.assertTrue(run()["Hilbert_as_output_not_input"])
if __name__=="__main__":unittest.main()
