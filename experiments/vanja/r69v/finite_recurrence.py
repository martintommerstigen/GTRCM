"""R69V: exact hypotheses for finite Hamiltonian recurrence in R68V.

Run from repository root: python3 experiments/vanja/r69v/finite_recurrence.py
Tests do NOT numerically prove Poincare recurrence: the proof is measure-theoretic.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from experiments.vanja.r68v import integrated_register as r68


# A tree on the seven actual participants, with positive spring constants.
# Extra edges only increase the confining potential.
TREE_EDGES = ((0, 2), (1, 2), (0, 3), (1, 4), (4, 5), (3, 6))


def tree_path(start, end, edges):
    adj = {i: [] for i in range(r68.N)}
    for i, j, k in edges:
        if k <= 0:
            raise ValueError("non-positive stiffness")
        adj[i].append((j, k))
        adj[j].append((i, k))
    queue = [(start, (), frozenset((start,)))]
    for node, path, visited in queue:
        if node == end:
            return path
        for nxt, k in adj[node]:
            if nxt not in visited:
                queue.append((nxt, path + ((node, nxt, k),), visited | {nxt}))
    raise ValueError("disconnected graph: no coercive path")


def spanning_tree(alias):
    edges = r68.model(alias)[1]
    result = []
    for i, j in TREE_EDGES:
        match = [k for a, b, k in edges if {a, b} == {i, j}]
        if len(match) != 1 or match[0] <= 0:
            raise ValueError("invalid spanning tree")
        result.append((i, j, match[0]))
    for i in range(r68.N):
        tree_path(0, i, result)
    return tuple(result)


def relative_bound_squared(alias, i, j, E):
    """Cauchy: (x_i-x_j)^2 <= 2 E sum_{path} 1/k_e, if H<=E."""
    if E < 0:
        raise ValueError("energy must be nonnegative")
    return 2 * F(E) * sum((1 / k for _, _, k in
                            tree_path(i, j, spanning_tree(alias))), F(0))


def momentum(v, alias):
    masses, _ = r68.model(alias)
    return sum(float(m) * vv for m, vv in zip(masses, v))


def verlet(x, v, alias, dt, steps):
    masses, _ = r68.model(alias)
    m = [float(a) for a in masses]
    x, v = list(x), list(v)
    for _ in range(steps):
        f = r68.forces(x, alias)
        v = [vv + dt * ff / (2 * mm) for vv, ff, mm in zip(v, f, m)]
        x = [xx + dt * vv for xx, vv in zip(x, v)]
        f = r68.forces(x, alias)
        v = [vv + dt * ff / (2 * mm) for vv, ff, mm in zip(v, f, m)]
    return x, v


def rdot(v):
    """Both pointer p and actuator b have unit mass in R68V."""
    return v[5] - v[3]


class FiniteRecurrenceHypotheses(unittest.TestCase):
    def test_positive_masses_and_connected_confining_tree(self):
        for alias in (r68.A, r68.D):
            masses, edges = r68.model(alias)
            self.assertEqual(len(masses), 7)
            self.assertTrue(all(m > 0 for m in masses))
            self.assertTrue(all(k > 0 for _, _, k in edges))
            tree = spanning_tree(alias)
            self.assertEqual(len(tree), 6)
            self.assertTrue(all(tree_path(0, i, tree) is not None for i in range(7)))

    def test_exact_cauchy_energy_bounds(self):
        x = [F(-2), F(3, 2), F(1, 3), F(-1), F(7, 4), F(2), F(0)]
        for alias in (r68.A, r68.D):
            _, edges = r68.model(alias)
            U_spring = sum(k * (x[i] - x[j])**2 / 2 for i, j, k in edges)
            r = x[5] - x[3]
            U = U_spring + r68.ALPHA * (r*r-r68.A2)**2 / 4
            for i in range(7):
                for j in range(7):
                    self.assertLessEqual((x[i]-x[j])**2,
                                         relative_bound_squared(alias, i, j, U))

    def test_energy_and_momentum_time_reversal_invariant(self):
        for alias in (r68.A, r68.D):
            x = r68.equilibrium(alias)
            v = [0.2, -0.4, 0.3, -0.1, 0.5, -0.2, 0.0]
            self.assertAlmostEqual(r68.energy(x, v, alias),
                                   r68.energy(x, [-w for w in v], alias))
            self.assertAlmostEqual(momentum(v, alias),
                                   -momentum([-w for w in v], alias))
            self.assertAlmostEqual(sum(r68.forces(x, alias)), 0, places=12)

    def test_velocity_verlet_reverse_round_trip(self):
        for alias in (r68.A, r68.D):
            x0 = r68.equilibrium(alias)
            v0 = [0.3, -0.2, 0.1, -0.3, 0.2, 0.1, -0.2]
            x1, v1 = verlet(x0, v0, alias, 0.001, 1500)
            x2, v2 = verlet(x1, [-w for w in v1], alias, 0.001, 1500)
            self.assertLess(max(abs(a-b) for a, b in zip(x0, x2)), 1e-8)
            self.assertLess(max(abs(a+b) for a, b in zip(v0, v2)), 1e-8)

    def test_flux_pairing_on_dividing_surface(self):
        for alias in (r68.A, r68.D):
            x = [0.0, 0.5, -0.5, 1.0, 0.1, 1.0, -0.2]  # r=0
            v = [0.2, 0.0, 0.3, -0.4, -0.1, 0.7, 0.1]
            self.assertEqual(x[5]-x[3], 0)
            self.assertGreater(rdot(v), 0)
            self.assertEqual(rdot(v), -rdot([-a for a in v]))
            self.assertAlmostEqual(r68.energy(x, v, alias),
                                   r68.energy(x, [-a for a in v], alias))

    def test_existing_impulse_gate_is_not_write_guarantee(self):
        for alias in (r68.A, r68.D):
            self.assertEqual(r68.saddle_energy() -
                             (r68.saddle_energy()-r68.barrier(alias)),
                             F(58081, 67600))
            self.assertEqual(F(241, 260)**2, r68.barrier(alias))
            self.assertLess(r68.saddle_energy()-r68.barrier(alias)+F(1, 4),
                            r68.saddle_energy())

    def test_disconnected_counterexample_invalidates_compactness(self):
        # A separate free body can move arbitrarily far at fixed energy.
        bad_edges = tuple(e for e in spanning_tree(r68.A)
                          if 6 not in e[:2])
        with self.assertRaisesRegex(ValueError, "disconnected"):
            tree_path(0, 6, bad_edges)

    def test_open_damping_breaks_time_reversal(self):
        # F=-gamma*v is odd in v, unlike a conservative position force.
        gamma = 0.2
        v = 1.0
        drag = lambda vv: -gamma * vv
        self.assertNotEqual(drag(v), drag(-v))
        self.assertLess(v*drag(v), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
