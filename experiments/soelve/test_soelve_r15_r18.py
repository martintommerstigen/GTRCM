#!/usr/bin/env python3
"""Cross-check regressions for GTRCM R15--R18."""
import unittest
from math import gcd
from soelve_r15_causal_composition import test as r15,run_word,minimal_reach
from soelve_r16_r17_internal_clocks_records import main as r16,compare_clocks
from soelve_r18_growth_not_spacetime import main as r18,z4_ball,product_h

class EventFirst(unittest.TestCase):
    def test_r15_full(self):
        self.assertEqual(r15()["ordered_composition_responses_differ"],4)
    def test_contact_depth(self):
        for n in range(2,9):
            self.assertEqual(minimal_reach(n)[0],n-1)
    def test_r16_r17_full(self):
        x=r16()
        self.assertTrue(x["closed_world_entropy_unchanged"])
    def test_clock_compare(self):
        for a,b in ((2,3),(3,5),(4,6),(5,7)):
            self.assertEqual(compare_clocks(a,b)["joint_meetings"],a*b//gcd(a,b))
    def test_r18_full(self):
        self.assertEqual(r18()["groups"][0]["volume_R20"],118721)
    def test_not_same_algebra(self):
        self.assertNotEqual(product_h((1,0,0),(0,1,0)),
                            product_h((0,1,0),(1,0,0)))
        self.assertEqual(z4_ball(10),8361)
if __name__=="__main__": unittest.main()
