#!/usr/bin/env python3
"""Vanja R23d: independent exact checks of earlier GTRCM regime-bridge claims.
All assumptions are imported from standard effective theories; no P0->physics GEN.
"""
from fractions import Fraction as F
from itertools import product
import unittest


def metric(s_plus,s_minus,A):
    # Q = A(dx-s_plus*dt)(dx-s_minus*dt)
    return (A*s_plus*s_minus,-A*(s_plus+s_minus)/2,A)


def quadratic(g,dt,dx):
    tt,tx,xx=g
    return tt*dt*dt+2*tx*dt*dx+xx*dx*dx


def det(g):
    tt,tx,xx=g
    return tt*xx-tx*tx


def soliton_offshell_energy_inertia(a):
    # Historical Hedda formula in a chosen sine-Gordon regime, not an ontological claim.
    return (4*(a+1/a),8/a)


def meter_A(w,r):return (w,r^w)
def meter_B(w,r):return (w^1,r^w)


class CrossRegimeTests(unittest.TestCase):
    def test_null_cone_same_for_different_conformal_scale(self):
        for A in (F(1),F(4),F(7,3)):
            g=metric(F(2),F(-3),A)
            for slope in (F(2),F(-3)):
                self.assertEqual(quadratic(g,F(1),slope),0)
    def test_conformal_factor_not_fixed_by_null_directions(self):
        g1=metric(F(1),F(-1),F(1))
        g4=metric(F(1),F(-1),F(4))
        self.assertNotEqual(quadratic(g1,F(1),F(0)),quadratic(g4,F(1),F(0)))
        self.assertEqual(quadratic(g4,F(1),F(0)),4*quadratic(g1,F(1),F(0)))
    def test_lorentz_signature_given_two_distinct_real_null_slopes(self):
        for sp,sm in ((F(2),F(-3)),(F(1),F(-1)),(F(4),F(1))):
            self.assertLess(det(metric(sp,sm,F(3,2))),0)
    def test_degenerate_when_null_slopes_coincide(self):
        self.assertEqual(det(metric(F(2),F(2),F(3))),0)
    def test_equal_offshell_energy_different_translation_response(self):
        self.assertEqual(soliton_offshell_energy_inertia(F(1,2)),(F(10),F(16)))
        self.assertEqual(soliton_offshell_energy_inertia(F(2)),(F(10),F(4)))
    def test_onshell_energy_equals_inertia_in_chosen_sine_gordon(self):
        self.assertEqual(soliton_offshell_energy_inertia(F(1)),(F(8),F(8)))
    def test_massless_pulses_can_have_positive_system_mass(self):
        # SR mass squared in units c=1; no persistence assumption.
        E1,E2=F(1),F(1)
        self.assertEqual((E1+E2)**2-(E1-E2)**2,F(4))
        self.assertEqual((E1+E2)**2-(E1+E2)**2,F(0))
    def test_reversible_meter_same_report_different_future(self):
        states=list(product((0,1),repeat=2))
        self.assertEqual(set(map(lambda z:meter_A(*z),states)),set(states))
        self.assertEqual(set(map(lambda z:meter_B(*z),states)),set(states))
        for w in (0,1):
            self.assertEqual(meter_A(w,0)[1],meter_B(w,0)[1])
            self.assertNotEqual(meter_A(w,0)[0],meter_B(w,0)[0])

if __name__=='__main__':unittest.main(verbosity=2)
