#!/usr/bin/env python3
import unittest
from soelve_r9_operative_quotient import run,observable_quotient,reduced_update,STATES,witness_write
from soelve_r8_local_law_and_records import update
class R9Tests(unittest.TestCase):
 def test_quotient(self):
  for s in STATES:
   self.assertEqual(observable_quotient(update(s)),reduced_update(observable_quotient(s)))
 def test_witness_is_real_event(self):
  for s in STATES:
   self.assertEqual(witness_write(s,(0,),(2,)),(s[2],))
   self.assertEqual(witness_write(s,(s[2],),(2,)),(0,))
 def test_exhaustive(self):
  self.assertTrue(run()['exact_dynamics_intertwining'])
if __name__=="__main__":unittest.main()
