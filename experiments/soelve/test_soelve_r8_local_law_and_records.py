#!/usr/bin/env python3
import unittest
from itertools import product
from soelve_r8_local_law_and_records import update,invert,all_states,enumerate_cycles,run
class R8Tests(unittest.TestCase):
 def test_all_inverse(self):
  self.assertEqual(len({update(x) for x in all_states()}),64)
  self.assertTrue(all(invert(update(x))==x for x in all_states()))
 def test_prepared_law(self):
  for a,b,l,r in product((0,1),repeat=4):
   v=update((a,b,l,r,0,0))
   self.assertEqual(v[2],r if a^b else l)
   self.assertEqual(v[4],l if a^b else 0)
 def test_no_attractor(self):
  self.assertEqual(dict(enumerate_cycles(all_states())),{1:40,3:8})
 def test_result(self):
  self.assertTrue(run()['every_inverse_verified'])
if __name__=='__main__':unittest.main()
