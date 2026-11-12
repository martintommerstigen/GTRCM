"""R68V: integrated seven-body source, sensor, register and reader.

Conditional classical mechanics (REP/DER/DEM), not GTRCM-generated physics.
Standalone: python3 experiments/vanja/r68v/integrated_register.py
"""
from fractions import Fraction as F
from math import sqrt
import unittest

# x1, x2, mediator a, actuator b, sensor s, pointer p, reader l
N = 7
A = (F(2), F(3), F(1))
D = (F(4), F(12, 7), F(8, 7))
ALPHA, A2 = F(4), F(3, 2)
KAPPA, KL, RHO = F(2), F(2), F(2)


def model(alias=A, rho=RHO):
    k1, k2, mu = alias
    masses = (F(1), F(1), mu, F(1), F(1), F(1), F(1))
    edges = ((0, 2, k1), (1, 2, k2), (0, 3, F(5)),
             (1, 4, F(2)), (4, 3, F(3)), (5, 4, KAPPA),
             (6, 3, KL), (5, 6, rho))
    return masses, edges


def harmonic_matrix(edges):
    K = [[F(0) for _ in range(N)] for _ in range(N)]
    for i, j, k in edges:
        K[i][i] += k
        K[j][j] += k
        K[i][j] -= k
        K[j][i] -= k
    return K


def solve(A, b):
    """Exact rational Gauss-Jordan solve."""
    n = len(b)
    a = [[F(v) for v in A[i]] + [F(b[i])] for i in range(n)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            raise ValueError("singular harmonic network")
        a[j], a[pivot] = a[pivot], a[j]
        d = a[j][j]
        a[j] = [v / d for v in a[j]]
        for i in range(n):
            if i != j:
                d = a[i][j]
                a[i] = [v - d * w for v, w in zip(a[i], a[j])]
    return tuple(row[-1] for row in a)


def static_shape(alias=A, rho=RHO):
    """Harmonic minimizer with b=0, p=1: gauge choice, not a clamped body."""
    K = harmonic_matrix(model(alias, rho)[1])
    free = (0, 1, 2, 4, 6)
    u = solve([[K[i][j] for j in free] for i in free],
              [-K[i][5] for i in free])
    x = [F(0)] * N
    x[5] = F(1)
    for i, v in zip(free, u):
        x[i] = v
    return tuple(x)


def static_stiffness(alias=A, rho=RHO):
    k1, k2, _ = alias
    path = 1 / (1 / F(2) + 1 / k2 + 1 / k1 + 1 / F(5))
    ksb = F(3) + path
    sensor = KAPPA * ksb / (KAPPA + ksb)
    reader = KL * rho / (KL + rho)
    return sensor + reader


def well_squared(alias=A, rho=RHO):
    return A2 - static_stiffness(alias, rho) / ALPHA


def barrier(alias=A, rho=RHO):
    return ALPHA * max(F(0), well_squared(alias, rho)) ** 2 / 4


def saddle_energy():
    return ALPHA * A2 * A2 / 4


def equilibrium(alias=A, sign=-1):
    r = sign * sqrt(float(well_squared(alias)))
    return [float(z) * r for z in static_shape(alias)]


def forces(x, alias=A, rho=RHO):
    f = [0.0] * N
    for i, j, k in model(alias, rho)[1]:
        v = float(k) * (x[i] - x[j])
        f[i] -= v
        f[j] += v
    r = x[5] - x[3]
    v = float(ALPHA) * r * (r * r - float(A2))
    f[5] -= v
    f[3] += v
    return f


def potential(x, alias=A, rho=RHO):
    harmonic = sum(float(k) * (x[i] - x[j]) ** 2 / 2
                   for i, j, k in model(alias, rho)[1])
    r = x[5] - x[3]
    return harmonic + float(ALPHA) * (r * r - float(A2)) ** 2 / 4


def energy(x, v, alias=A, rho=RHO):
    masses, _ = model(alias, rho)
    return potential(x, alias, rho) + sum(
        float(m) * vv * vv / 2 for m, vv in zip(masses, v))


def simulate(alias=A, impulse=F(1), dt=0.002, duration=15.0):
    """Finite-window symplectic test, not a theorem of permanent noncrossing."""
    masses, _ = model(alias)
    m = [float(q) for q in masses]
    x = equilibrium(alias)
    v = [0.0] * N
    v[0] = float(impulse) / m[0]
    v[3] = -float(impulse) / m[3]
    e0 = energy(x, v, alias)
    p0 = x[5] - x[3]
    crossings = []
    max_energy_error = max_momentum_error = 0.0
    max_pointer = p0
    for j in range(round(duration / dt)):
        f = forces(x, alias)
        v = [vv + dt * ff / (2 * mm) for vv, ff, mm in zip(v, f, m)]
        x = [xx + dt * vv for xx, vv in zip(x, v)]
        f = forces(x, alias)
        v = [vv + dt * ff / (2 * mm) for vv, ff, mm in zip(v, f, m)]
        p = x[5] - x[3]
        if p * p0 < 0:
            crossings.append((j + 1) * dt)
        p0 = p
        max_pointer = max(max_pointer, p)
        max_energy_error = max(max_energy_error, abs(energy(x, v, alias) - e0))
        max_momentum_error = max(max_momentum_error,
                                 abs(sum(mm * vv for mm, vv in zip(m, v))))
    return crossings, max_pointer, max_energy_error, max_momentum_error


class Tests(unittest.TestCase):
    def test_exact_static_stiffness(self):
        for alias in (A, D):
            self.assertEqual(static_stiffness(alias), F(149, 65))
            self.assertEqual(well_squared(alias), F(241, 260))
            self.assertEqual(barrier(alias), F(58081, 67600))
            self.assertEqual(saddle_energy() - barrier(alias), F(94019, 67600))

    def test_static_alias_profiles(self):
        x, y = static_shape(A), static_shape(D)
        for i in (0, 1, 3, 4, 5, 6):
            self.assertEqual(x[i], y[i])
        self.assertNotEqual(x[2], y[2])
        self.assertEqual(x[0], F(3, 65))
        self.assertEqual(x[1], F(31, 130))
        self.assertEqual(x[4], F(23, 65))
        self.assertEqual(x[6], F(1, 2))

    def test_static_schur_minimization(self):
        for alias in (A, D):
            K = harmonic_matrix(model(alias)[1])
            x = static_shape(alias)
            grad = [sum(K[i][j] * x[j] for j in range(N)) for i in range(N)]
            self.assertEqual(grad[5], static_stiffness(alias))
            for i in (0, 1, 2, 4, 6):
                self.assertEqual(grad[i], 0)
            self.assertLess(max(abs(f) for f in forces(equilibrium(alias), alias)), 1e-12)
            self.assertAlmostEqual(energy(equilibrium(alias), [0] * N, alias),
                                   float(F(94019, 67600)), places=12)

    def test_reader_loading(self):
        self.assertEqual(static_stiffness(A, F(0)), F(84, 65))
        self.assertGreater(barrier(A, F(0)), barrier(A))

    def test_backaction_and_energy_gradient(self):
        for alias in (A, D):
            x = [0., 1., 2., -1., 0.5, 1.5, -2.]
            v = [1., -1., 0.5, 2., -2., 0.3, -0.8]
            f = forces(x, alias)
            self.assertAlmostEqual(sum(f), 0, places=12)
            h = 1e-6
            up = [xx + h * vv for xx, vv in zip(x, v)]
            down = [xx - h * vv for xx, vv in zip(x, v)]
            dUdt = (potential(up, alias) - potential(down, alias)) / (2 * h)
            self.assertAlmostEqual(dUdt + sum(vv * ff for vv, ff in zip(v, f)),
                                   0, places=7)
            self.assertNotEqual(f[6], 0)

    def test_exact_no_crossing_energy_gate(self):
        for alias in (A, D):
            self.assertLess(F(94019, 67600) + F(1, 4), saddle_energy())
            self.assertGreater(F(94019, 67600) + F(1), saddle_energy())
            self.assertEqual(F(241, 260) ** 2, barrier(alias))

    def test_above_saddle_not_sufficient(self):
        a = simulate(A, F(1), 0.002, 15)
        d = simulate(D, F(1), 0.002, 15)
        self.assertEqual(a[0], [])
        self.assertLess(a[1], -0.3)
        self.assertEqual(len(d[0]), 1)
        self.assertTrue(12.59 < d[0][0] < 12.62)
        for t in (a, d):
            self.assertLess(t[2], 3e-5)
            self.assertLess(t[3], 1e-10)

    def test_same_impulse_different_switch_times(self):
        for alias, lo, hi in ((A, 1.77, 1.79), (D, 6.72, 6.75)):
            coarse = simulate(alias, F(3, 2), 0.002, 8)
            fine = simulate(alias, F(3, 2), 0.001, 8)
            self.assertTrue(coarse[0] and fine[0])
            self.assertTrue(lo < fine[0][0] < hi)
            self.assertLess(abs(coarse[0][0] - fine[0][0]), 0.004)
            self.assertLess(fine[2], 2e-5)
            self.assertLess(fine[3], 1e-10)

    def test_recrossing_not_permanent_memory(self):
        for alias, horizon, t1, t2 in ((A, 40, 1.778, 37.491),
                                       (D, 20, 6.738, 17.440)):
            result = simulate(alias, F(3, 2), 0.001, horizon)
            self.assertGreaterEqual(len(result[0]), 2)
            self.assertLess(abs(result[0][0] - t1), 0.005)
            self.assertLess(abs(result[0][1] - t2), 0.005)
            self.assertLess(result[2], 2e-5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
