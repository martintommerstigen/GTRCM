"""R56: conditional Lorentz-kink inertia/source contrast (no GTRCM GEN)."""
from math import cosh, sqrt
from fractions import Fraction
import unittest


def parameters(k, family="fixed_energy"):
    """Two physical parameter families, in units c=1, k>0."""
    if family == "fixed_energy":
        v2 = 1.0 / k
    elif family == "fixed_deficit":
        v2 = k
    else:
        raise ValueError(family)
    lam = 2.0 * k**2 / v2
    return v2, lam


def simpson(f, lo, hi, n=6000):
    assert n % 2 == 0
    h = (hi-lo)/n
    s = f(lo)+f(hi)
    for i in range(1,n):
        s += (4 if i%2 else 2)*f(lo+i*h)
    return s*h/3


def integrate(k, beta, family="fixed_energy"):
    """Numerically integrate energy of Lorentz-boosted phi^4 kink at t=0."""
    assert k>0 and abs(beta)<1
    v2, lam = parameters(k, family)
    gamma = 1/sqrt(1-beta**2)
    def energy_density(x):
        z = k*gamma*x
        sech2 = 1/cosh(z)**2
        grad2 = v2*(k*gamma)**2*sech2**2
        # dt phi = -beta dx phi, c=1
        potential = lam/4 * v2**2 * sech2**2
        return (1+beta**2)*grad2/2+potential
    return simpson(energy_density, -14/(k*gamma), 14/(k*gamma))


def inertial_mass_modified(k, alpha, family="fixed_energy"):
    """Slow collective-coordinate mass for phi-dependent time-kinetic weight.

    K(phi)=1+alpha*(1-phi^2/v^2); alpha >= 0. Not Lorentz invariant.
    """
    assert k > 0 and alpha >= 0
    v2, _ = parameters(k, family)
    def integrand(x):
        sech2 = 1/cosh(k*x)**2
        return (1+alpha*sech2)*v2*k*k*sech2**2
    return simpson(integrand, -14/k, 14/k)


def Q(k, family="fixed_energy"):
    v2, _ = parameters(k, family)
    return 2*v2/k


class KinkTests(unittest.TestCase):
    def test_bps_identity(self):
        for k in [0.5,1,2,3]:
            v2, lam = parameters(k)
            self.assertAlmostEqual(k*k, lam*v2/2, places=12)

    def test_rest_energy_constant(self):
        for k in [0.5,1,2,3]:
            self.assertAlmostEqual(integrate(k,0),4/3,delta=1e-10)

    def test_lorentz_energy(self):
        for k in [0.5,1,2,3]:
            for beta in [0.2,0.6,0.8]:
                self.assertAlmostEqual(integrate(k,beta), (4/3)/sqrt(1-beta**2),delta=1e-9)

    def test_inertial_mass_limit(self):
        for k in [0.5,1,2,3]:
            def secant(beta):
                return 2*(integrate(k,beta)-integrate(k,0))/beta**2
            # Richardson removes the leading O(beta^2) bias.
            mass_est = (4*secant(0.02)-secant(0.04))/3
            self.assertAlmostEqual(mass_est,4/3,delta=3e-6)

    def test_equal_inertia_unequal_source(self):
        self.assertEqual(Fraction(2,1)/Fraction(1,1)**2,Fraction(2,1))
        self.assertEqual(Fraction(2,1)/Fraction(2,1)**2,Fraction(1,2))
        self.assertAlmostEqual(Q(1)/Q(2),4)
        self.assertAlmostEqual(integrate(1,0)/integrate(2,0),1,delta=1e-10)

    def test_equal_source_unequal_inertia(self):
        self.assertAlmostEqual(Q(1,"fixed_deficit"),Q(2,"fixed_deficit"),delta=1e-12)
        self.assertAlmostEqual(integrate(2,0,"fixed_deficit") / integrate(1,0,"fixed_deficit"),4,delta=1e-10)
        for k in [1,2]:
            e0 = integrate(k,0,"fixed_deficit")
            self.assertAlmostEqual(integrate(k,0.6,"fixed_deficit"), e0/0.8,delta=1e-9)

    def test_non_lorentz_inertial_coefficient(self):
        # Static energy stays fixed; changing local kinetic response changes inertia.
        for k in [0.5, 1, 2]:
            e0 = integrate(k, 0)
            for alpha in [0, 0.5, 1, 2]:
                m = inertial_mass_modified(k, alpha)
                self.assertAlmostEqual(m/e0, 1+4*alpha/5, delta=1e-10)

    def test_no_spontaneous_source_equivalence(self):
        # A hypothetical source proportional to Q has source/inertia ratio 4x different.
        self.assertAlmostEqual((Q(1)/integrate(1,0))/(Q(2)/integrate(2,0)),4,delta=1e-10)


if __name__ == '__main__':
    unittest.main(verbosity=2)
