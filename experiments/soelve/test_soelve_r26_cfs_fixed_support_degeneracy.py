#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r26_cfs_fixed_support_degeneracy import run,weights,pair_action,same_probability,witness_event
class CFSDegeneracyR26(unittest.TestCase):
 def test_exact_zero_action_derivative(self):
  t=s.symbols('t',real=True)
  self.assertEqual(pair_action(t),s.Rational(3,16))
  self.assertEqual(s.simplify(same_probability(t)-(1+t*t)/6),0)
 def test_witness_reversible(self):
  for i in range(6):
   for j in range(6):
    for w in (0,1):
     self.assertEqual(witness_event(*witness_event(i,j,w)),(i,j,w))
 def test_all_six_occupied(self):
  for t in (s.S.Zero,s.Rational(1,4),s.Rational(1,2)):
   self.assertTrue(all(x>0 for x in weights(t)))
 def test_result(self):
  self.assertTrue(run()['constant_action_different_probe_consequences'])
 def test_full_projector_operator_kernel(self):
  from soelve_r25_cfs_action_nonunique import projector
  from soelve_r26_cfs_fixed_support_degeneracy import OVERLAP_SQUARED,kernel
  P=[projector(s.pi*j/6) for j in range(6)]
  for i in range(6):
   for j in range(6):
    C=s.simplify(s.trace(P[i]*P[j]))
    self.assertEqual(C,OVERLAP_SQUARED[(i-j)%6])
    self.assertEqual(s.simplify(C*C/2),kernel(i,j))
if __name__=="__main__":unittest.main()
