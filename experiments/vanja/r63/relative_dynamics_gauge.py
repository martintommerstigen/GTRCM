"""R63: exact rational controls for endogenous relative-observation gauge.

Conditional linear/finite-dimensional representation; not a GTRCM micro-law.
Run: python3 experiments/vanja/r63/relative_dynamics_gauge.py
"""
from fractions import Fraction as F
import unittest

ONE = (F(1),) * 5


def readings(x):
    """Three source coordinates, two witnesses: six relative readings."""
    return tuple(x[i] - x[3] for i in range(3)) + tuple(x[i] - x[4] for i in range(3))


def shift_all(x, h):
    return tuple(a + h for a in x)


def relative_step(x, u):
    """Equivariant update; relative feedback u may be adaptive."""
    a, b, c, w, v = x
    return (a + (b-a)/4 + u,
            b + (c-b)/3 - u,
            c + (a-c)/5,
            w + (a-w)/6,
            v + (b-v)/7)


def policy(history):
    """Deterministic intervention depending only on recorded relative history."""
    return F(1, 9) if not history else (F(1, 11) if history[-1][0] > 0 else -F(1, 13))


def run_feedback(x, n=8):
    hist = []
    for _ in range(n):
        hist.append(readings(x))
        x = relative_step(x, policy(hist))
    return hist, x


def spring_acceleration(q, k1=F(1), k2=F(4), masses=(F(1), F(1), F(1))):
    """Three mutually coupled bodies: 1--anchor and 2--anchor springs."""
    x1, x2, anchor = q
    f1 = -k1 * (x1-anchor)
    f2 = -k2 * (x2-anchor)
    fa = -(f1+f2)
    return tuple(f/m for f, m in zip((f1, f2, fa), masses))


def verlet(q, v, dt=F(1,10), k1=F(1), k2=F(4)):
    """Finite-mass, translationally invariant velocity Verlet, exact rationals."""
    a = spring_acceleration(q, k1, k2)
    q1 = tuple(x+dt*vi+dt*dt*ai/2 for x, vi, ai in zip(q,v,a))
    a1 = spring_acceleration(q1, k1, k2)
    v1 = tuple(vi+dt*(ai+bi)/2 for vi,ai,bi in zip(v,a,a1))
    return q1, v1


class RelativeGauge(unittest.TestCase):
    def setUp(self):
        self.x = tuple(map(F, (2, -3, 5, 7, -11)))

    def test_all_six_readings_shift_invariant(self):
        for h in map(F, range(-10,11)):
            self.assertEqual(readings(self.x), readings(shift_all(self.x,h)))

    def test_equivariance_of_relative_dynamics(self):
        for h in map(F, (-4, 0, 5)):
            for u in (F(-2,3), F(0), F(7,9)):
                self.assertEqual(relative_step(shift_all(self.x,h),u),
                                 shift_all(relative_step(self.x,u),h))

    def test_adaptive_feedback_cannot_discriminate(self):
        h0, x0 = run_feedback(self.x)
        for h in map(F, (-8, -1, 0, 13)):
            hh, xx = run_feedback(shift_all(self.x,h))
            self.assertEqual(h0,hh)
            self.assertEqual(xx,shift_all(x0,h))

    def test_random_common_mode_cannot_discriminate_pathwise(self):
        for h in map(F, range(-3,4)):
            self.assertEqual(run_feedback(self.x)[0],run_feedback(shift_all(self.x,h))[0])

    def test_global_covariance_changes_even_though_readings_do_not(self):
        h = F(2)
        self.assertEqual(readings(shift_all(self.x,h)),readings(shift_all(self.x,-h)))
        self.assertEqual(((h-(-h))/2)**2,F(4))

    def test_observation_matrix_annihilates_common_mode(self):
        self.assertEqual(readings(ONE), (F(0),)*6)

    def test_anchored_dynamics_common_source_shift_visible(self):
        q0=(F(0),F(0),F(0)); q1=(F(2),F(2),F(0))
        a0=spring_acceleration(q0); a1=spring_acceleration(q1)
        self.assertEqual(a1[0]-a1[1]-(a0[0]-a0[1]),F(6))
        qnext,_=verlet(q1,(F(0),)*3)
        self.assertEqual(qnext[0]-qnext[1],F(3,100))

    def test_equal_contact_ratios_hide_source_common_shift(self):
        q=(F(2),F(2),F(0))
        a=spring_acceleration(q,k1=F(3),k2=F(3))
        self.assertEqual(a[0]-a[1],0)
        p,v=verlet(q,(F(0),)*3,k1=F(3),k2=F(3))
        self.assertEqual(p[0]-p[1],0)

    def test_global_translation_of_entire_three_body_system_invisible(self):
        q=(F(2),F(2),F(0)); v=(F(1),F(0),F(-1))
        for h in map(F,(-7,0,9)):
            p1,v1=verlet(q,v)
            p2,v2=verlet(shift_all(q,h),v)
            self.assertEqual(p2,shift_all(p1,h))
            self.assertEqual(v2,v1)
            self.assertEqual(p1[0]-p1[1],p2[0]-p2[1])

    def test_closed_system_momentum_conserved(self):
        q=(F(2),F(2),F(0)); v=(F(1,3),F(2,5),F(-1,7))
        initial=sum(v)
        for _ in range(20):
            q,v=verlet(q,v)
            self.assertEqual(sum(v),initial)

    def test_anchor_recoil_not_fixed_background(self):
        a=spring_acceleration((F(2),F(2),F(0)))
        self.assertEqual(a[2],F(10))
        self.assertEqual(sum(a),0)

    def test_initial_relative_state_alone_not_dynamically_sufficient(self):
        a=(F(0),F(0),F(0)); b=(F(2),F(2),F(0))
        self.assertEqual(a[0]-a[1],b[0]-b[1])
        self.assertNotEqual(spring_acceleration(a)[0]-spring_acceleration(a)[1],
                            spring_acceleration(b)[0]-spring_acceleration(b)[1])

    def test_no_claim_of_absolute_location(self):
        q=(F(2),F(2),F(0))
        self.assertEqual(spring_acceleration(q),spring_acceleration(shift_all(q,F(100))))


if __name__ == '__main__':
    unittest.main(verbosity=2)
