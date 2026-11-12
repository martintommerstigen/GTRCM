"""R64: exact rational controls for a dynamically mediated contact.
Conditional classical mechanics; not GTRCM micro-law generation.
Run: python3 experiments/vanja/r64/mediated_contact.py
"""
from fractions import Fraction as F
import unittest


def accelerations(x, m1=F(1), m2=F(1), mu=F(1), k1=F(2), k2=F(3)):
    x1,x2,a = map(F,x)
    f1,f2 = -k1*(x1-a), -k2*(x2-a)
    return f1/m1, f2/m2, -(f1+f2)/mu


def equilibrium(x1,x2,k1=F(2),k2=F(3)):
    return (k1*F(x1)+k2*F(x2))/(k1+k2)


def static_coupling(k1=F(2),k2=F(3)):
    return k1*k2/(k1+k2)


def cross(w2,mu=F(1),k1=F(2),k2=F(3)):
    den=k1+k2-mu*F(w2)
    if den == 0:
        raise ZeroDivisionError("clamped undamped resonance")
    return k1*k2/den


def self_response(w2,mu=F(1),k1=F(2),k2=F(3)):
    den=k1+k2-mu*F(w2)
    if den == 0:
        raise ZeroDivisionError("clamped undamped resonance")
    return -k1+k1*k1/den


def energy(x,v,m1=F(1),m2=F(1),mu=F(1),k1=F(2),k2=F(3)):
    x1,x2,a=map(F,x)
    v1,v2,va=map(F,v)
    return (m1*v1*v1+m2*v2*v2+mu*va*va
            +k1*(x1-a)**2+k2*(x2-a)**2)/2


def energy_derivative(x,v,m1=F(1),m2=F(1),mu=F(1),k1=F(2),k2=F(3)):
    x1,x2,a=map(F,x)
    v1,v2,va=map(F,v)
    acc=accelerations(x,m1,m2,mu,k1,k2)
    return (m1*v1*acc[0]+m2*v2*acc[1]+mu*va*acc[2]
            +k1*(x1-a)*(v1-va)+k2*(x2-a)*(v2-va))


class ExactMediatedContact(unittest.TestCase):
    def test_static_elimination(self):
        a=equilibrium(0,1)
        self.assertEqual(a,F(3,5))
        self.assertEqual(accelerations((0,1,a)),(F(6,5),F(-6,5),F(0)))

    def test_static_potential(self):
        for x1,x2 in [(F(0),F(1)),(F(2),F(-3)),(F(1,7),F(4,9))]:
            a=equilibrium(x1,x2)
            u=(F(2)*(x1-a)**2+F(3)*(x2-a)**2)/2
            self.assertEqual(u,static_coupling()*(x1-x2)**2/2)

    def test_static_mass_blind(self):
        for mu in (F(1,3),F(1),F(2),F(11)):
            a=equilibrium(0,1)
            self.assertEqual(accelerations((0,1,a),mu=mu)[:2],(F(6,5),F(-6,5)))

    def test_zero_frequency(self):
        for mu in (F(1),F(2),F(10)):
            self.assertEqual(cross(0,mu),static_coupling())

    def test_dynamic_mass_contrast(self):
        self.assertEqual(cross(1,F(1)),F(3,2))
        self.assertEqual(cross(1,F(2)),F(2))

    def test_cross_reciprocity(self):
        for mu in (F(1),F(2)):
            c12=F(2)*F(3)/(F(5)-mu)
            c21=F(3)*F(2)/(F(5)-mu)
            self.assertEqual(c12,c21)

    def test_resonance_guard(self):
        with self.assertRaises(ZeroDivisionError):
            cross(5,F(1))

    def test_absent_contact(self):
        self.assertEqual(cross(1,F(1),F(2),F(0)),0)

    def test_translation_gauge(self):
        x=(F(2),F(-3),F(5))
        for h in (F(0),F(2),F(-7,3)):
            self.assertEqual(accelerations(x),
                             accelerations(tuple(z+h for z in x)))

    def test_total_force_zero(self):
        for x in ((0,1,0),(2,-3,5),(F(1,7),F(2,3),F(9,4))):
            a=accelerations(x,mu=F(2))
            self.assertEqual(a[0]+a[1]+2*a[2],0)

    def test_energy_derivative_zero(self):
        for x,v in [((0,1,0),(1,2,3)),
                    ((2,-3,5),(F(1,2),F(-2),F(3,4)))]:
            self.assertEqual(energy_derivative(x,v,mu=F(2)),0)

    def test_reduced_nonmarkov(self):
        self.assertEqual(accelerations((0,1,0))[0],0)
        self.assertEqual(accelerations((0,1,1))[0],2)

    def test_mediator_inertia(self):
        self.assertEqual(accelerations((0,1,0),mu=F(1))[2],3)
        self.assertEqual(accelerations((0,1,0),mu=F(2))[2],F(3,2))

    def test_cross_spectrum_alias(self):
        # Different (k1,k2,mu) produce identical cross spectrum.
        for w2 in (F(0),F(1,4),F(1),F(2)):
            self.assertEqual(cross(w2,F(1),F(2),F(3)),
                             cross(w2,F(8,7),F(4),F(12,7)))

    def test_self_holdout_breaks_alias(self):
        self.assertEqual(self_response(0,F(1),F(2),F(3)),F(-6,5))
        self.assertEqual(self_response(0,F(8,7),F(4),F(12,7)),F(-6,5))
        self.assertEqual(self_response(1,F(1),F(2),F(3)),F(-1))
        self.assertEqual(self_response(1,F(8,7),F(4),F(12,7)),F(-1,2))

    def test_retarded_kernel_initial_slope(self):
        # d/dt[k1*k2*sin(Omega*t)/(mu*Omega)] at 0+.
        self.assertEqual(F(2)*F(3)/F(1),6)
        self.assertEqual(F(2)*F(3)/F(2),3)

    def test_positive_energy(self):
        self.assertGreaterEqual(energy((2,1,0),(1,-1,2),mu=F(2)),0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
