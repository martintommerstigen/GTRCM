"""GTRCM R65: finite-mass reciprocal actuator and dynamic mediator.

Exact rational regression checks. Chosen classical mechanics, not GTRCM-GEN.
Run: python3 experiments/vanja/r65/recoil_contact.py
"""
from fractions import Fraction as F
import unittest


# Coordinates: x1, x2, mediator a, actuator body b.
B = (F(1), F(0), F(0), F(-1))  # internal equal/opposite force
C = (F(1), F(-1), F(0), F(0))  # separate relative observation


def model(k1=F(2), k2=F(3), mu=F(1), ka=F(5),
          m1=F(1), m2=F(1), mb=F(1)):
    masses = tuple(map(F, (m1, m2, mu, mb)))
    if min(masses) <= 0 or min(k1, k2, ka) <= 0:
        raise ValueError('positive masses and spring constants required')
    L = [[F(0) for _ in range(4)] for _ in range(4)]
    for i, j, k in ((0, 2, F(k1)), (1, 2, F(k2)), (0, 3, F(ka))):
        L[i][i] += k
        L[j][j] += k
        L[i][j] -= k
        L[j][i] -= k
    return masses, L


def dot(u, v):
    return sum((x*y for x, y in zip(u, v)), F(0))


def mv(a, v):
    return tuple(dot(row, v) for row in a)


def solve(a, rhs):
    n = len(rhs)
    aug = [list(map(F, row)) + [F(rhs[i])] for i, row in enumerate(a)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if aug[i][col] != 0), None)
        if pivot is None:
            raise ZeroDivisionError('singular response matrix')
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [q/scale for q in aug[col]]
        for i in range(n):
            if i != col:
                scale = aug[i][col]
                aug[i] = [u-scale*v for u, v in zip(aug[i], aug[col])]
    return tuple(row[-1] for row in aug)


def response(z, readout=B, drive=B, params=None):
    masses, L = model(**(params or {}))
    A = [[L[i][j] - (F(z)*masses[i] if i == j else F(0))
          for j in range(4)] for i in range(4)]
    return dot(readout, solve(A, drive))


def accelerations(x, params=None):
    masses, L = model(**(params or {}))
    force = mv(L, tuple(map(F, x)))
    return tuple(-force[i]/masses[i] for i in range(4))


def energy(x, v, params=None):
    masses, L = model(**(params or {}))
    x = tuple(map(F, x))
    v = tuple(map(F, v))
    return (sum((m*q*q for m, q in zip(masses, v)), F(0)) + dot(x, mv(L, x)))/2


def energy_derivative(x, v, params=None):
    masses, L = model(**(params or {}))
    x = tuple(map(F, x))
    v = tuple(map(F, v))
    acc = accelerations(x, params)
    return dot(tuple(m*a for m, a in zip(masses, acc)), v) + dot(v, mv(L, x))


A = {'k1': F(2), 'k2': F(3), 'mu': F(1), 'ka': F(5)}
D = {'k1': F(4), 'k2': F(12, 7), 'mu': F(8, 7), 'ka': F(5)}


class RecoilContactTests(unittest.TestCase):
    def test_kick_is_internal(self):
        self.assertEqual(sum(B), 0)

    def test_stiffness_translation_zero(self):
        _, L = model()
        self.assertEqual(mv(L, (F(1),)*4), (F(0),)*4)

    def test_stiffness_symmetric(self):
        _, L = model()
        self.assertTrue(all(L[i][j] == L[j][i] for i in range(4) for j in range(4)))

    def test_total_force_zero(self):
        for x in ((0,1,0,2), (F(1,3),F(-2,5),F(7),F(-11))):
            masses, _ = model()
            self.assertEqual(dot(masses, accelerations(x)), 0)

    def test_translation_invariance(self):
        x = (F(1),F(2),F(3),F(-1))
        for h in (F(-3),F(0),F(8,7)):
            self.assertEqual(accelerations(x), accelerations(tuple(q+h for q in x)))

    def test_energy_conserved(self):
        self.assertEqual(energy_derivative((1,2,0,-1),(2,-1,4,3)), 0)
        self.assertEqual(energy_derivative((F(1,7),F(-3,2),2,5),(3,2,-1,4), D), 0)

    def test_positive_energy(self):
        self.assertGreater(energy((1,2,0,3),(2,-1,3,-4)), 0)

    def test_collocated_reciprocity(self):
        for z in (F(-1), F(1,2), F(1)):
            self.assertEqual(response(z, B, C), response(z, C, B))

    def test_static_actuator_compliance(self):
        # At z=0 the full matrix has a translation zero mode.
        # Limit from rational dynamic response equals 1/ka.
        for params in (A, D):
            self.assertEqual(response(F(1,10**6), params=params).limit_denominator(1000), F(1,5))

    def test_exact_A_recoil_compliance(self):
        self.assertEqual(response(1, params=A), F(8,31))
        self.assertEqual(response(F(1,2), params=A), F(124,567))

    def test_exact_D_recoil_compliance(self):
        self.assertEqual(response(1, params=D), F(33,133))
        self.assertEqual(response(F(1,2), params=D), F(932,4275))

    def test_alias_broken_by_recoil(self):
        self.assertNotEqual(response(1, params=A), response(1, params=D))

    def test_cross_response_A(self):
        self.assertEqual(response(1, C, B, A), F(-7,31))
        self.assertEqual(response(F(1,2), C, B, A), F(-10,189))

    def test_cross_response_D(self):
        self.assertEqual(response(1, C, B, D), F(-20,133))
        self.assertEqual(response(F(1,2), C, B, D), F(-58,1425))

    def test_cross_sign_not_passivity_violation(self):
        self.assertLess(response(1, C, B, A), 0)
        self.assertGreater(response(1, B, B, A), 0)

    def test_negative_z_collocated_positive(self):
        for params in (A, D):
            for z in (F(-10), F(-1), F(-1,10)):
                self.assertGreater(response(z, params=params), 0)

    def test_high_frequency_mass_sum(self):
        # For |z| large, -z*H(z) tends to 1/m1 + 1/mb = 2.
        for params in (A, D):
            h = response(F(-10**8), params=params)
            self.assertLess(abs(F(10**8)*h-F(2)), F(1,1000))

    def test_initial_recoil_kick(self):
        masses, _ = model()
        J = F(3,7)
        velocity = tuple(J*b/m for b,m in zip(B,masses))
        self.assertEqual(dot(masses, velocity), 0)
        self.assertEqual(dot(B, velocity), 2*J)
        self.assertEqual(energy((0,0,0,0),velocity), J*J)

    def test_cross_high_frequency(self):
        for params in (A,D):
            # -z*G(z) -> C^T M^-1 B = 1 for unit x1 mass.
            z=F(-10**8)
            self.assertLess(abs(-z*response(z,C,B,params)-F(1)),F(1,1000))

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            model(mu=F(0))


if __name__ == '__main__':
    unittest.main(verbosity=2)
