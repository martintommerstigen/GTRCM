"""R94V: perfect source readout, symmetric clock endpoint parity, hidden stop selection.

REP/DER/DEM/NEG only. Source/clock flip rates and sampler hazards are assumed.
Uses exact fractions for every theorem certificate; no external dependencies.
"""
from fractions import Fraction as F
import unittest

TARGET = {
    1: F(647265446649866012011475, 72338507706682905682333768),
    2: F(10215927040843853714317525, 952893034563855784476324628),
    3: F(8971621120697279233790115, 838661049329815194504998888),
}
H = F(1, 7)


def hazards(v):
    """Given positive flipped-clock stop hazard v, choose same-clock hazard u.

    Clock endpoint parity H=P(Z_stop=1|Z_start=0) is exactly 1/7.
    The sampler stores the initial clock bit, so 'same' and 'flipped'
    refer to parity with that bit, not a preferred absolute clock label.
    """
    v = F(v)
    if v <= 0:
        raise ValueError('v must be positive')
    return 6*v/(1+v), v


def stop_laplace(v, s):
    """E[exp(-s*tau)] for clock-dependent killing, starting same parity."""
    u, v = hazards(v)
    s = F(s)
    if s < 0:
        raise ValueError('Laplace argument must be nonnegative')
    d = u + v + u*v
    return (u*s+d)/(s*s+s*(2+u+v)+d)


def source_contrast(a, v0, v1):
    """P(true source parity=1|c0=1) minus same conditional on c0=0."""
    a = F(a)
    if a < 0:
        raise ValueError('source rate must be nonnegative')
    return (stop_laplace(v0, 2*a)-stop_laplace(v1, 2*a))/2


def clock_parity(v):
    u, v = hazards(v)
    return v/(u+v+u*v)


def first_clock_flip_flag(v):
    """P(at least one clock flip before stop), requires a one-bit latch."""
    u, _ = hazards(v)
    return 1/(1+u)


def solve_exact(matrix, rhs):
    n = len(rhs)
    a = [[F(x) for x in matrix[i]] + [F(rhs[i])] for i in range(n)]
    for j in range(n):
        pivot = next((k for k in range(j, n) if a[k][j]), None)
        if pivot is None:
            raise ValueError('singular matrix')
        a[j], a[pivot] = a[pivot], a[j]
        div = a[j][j]
        a[j] = [x/div for x in a[j]]
        for i in range(n):
            if i != j:
                fac = a[i][j]
                a[i] = [a[i][k]-fac*a[j][k] for k in range(n+1)]
    result = [row[-1] for row in a]
    assert all(sum(F(matrix[i][j])*result[j] for j in range(n)) == F(rhs[i])
               for i in range(n))
    return result


def stopped_joint_resolvent(a, v, reward):
    """Independent source and clock flips, perfect one-shot endpoint readout.

    Transient (X,Z): source and clock parities relative to stored initial bits.
    Killing hazard u for Z=0 and v for Z=1. No readout errors.
    """
    a = F(a)
    u, v = hazards(v)
    states = [(x, z) for x in (0, 1) for z in (0, 1)]
    idx = {state:i for i, state in enumerate(states)}
    Q = [[F(0) for _ in states] for _ in states]
    b = [F(0) for _ in states]
    for i, (x, z) in enumerate(states):
        rate = u if z == 0 else v
        Q[i][idx[(1-x, z)]] += a
        Q[i][idx[(x, 1-z)]] += 1
        Q[i][i] -= a+1+rate
        observable = x if reward == 'source' else z if reward == 'clock' else x*z
        b[i] = rate*observable
    return solve_exact([[-x for x in row] for row in Q], b)[idx[(0, 0)]]


def first_flip_latch_resolvent(v):
    """Separate finite clock-only model: a bit latches after first flip."""
    u, v = hazards(v)
    states = [(z, seen) for z in (0, 1) for seen in (0, 1)]
    idx = {state:i for i, state in enumerate(states)}
    Q = [[F(0) for _ in states] for _ in states]
    b = [F(0) for _ in states]
    for i, (z, seen) in enumerate(states):
        rate = u if z == 0 else v
        Q[i][idx[(1-z, 1)]] += 1
        Q[i][i] -= 1+rate
        b[i] = rate*seen
    return solve_exact([[-x for x in row] for row in Q], b)[idx[(0, 0)]]


# Exact interval certificates for the two-rate target alias. At each endpoint
# v1 is the unique solution to L(v1,2)=L(v0,2)-2*TARGET[1].
LEFT = (F(253,25), F(627755,100000), F(627756,100000))
RIGHT = (F(1013,100), F(628182,100000), F(628183,100000))


def endpoint_certificate(v0, low, high):
    desired = stop_laplace(v0,2)-2*TARGET[1]
    assert stop_laplace(low,2) < desired < stop_laplace(high,2)
    # Since L(v,4) is increasing, the true g lies between these bounds.
    return (source_contrast(2,v0,high)-TARGET[2],
            source_contrast(2,v0,low)-TARGET[2])


class PerfectReadoutParityAliasTests(unittest.TestCase):
    def test_positive_hazards_and_exact_clock_parity(self):
        for v in (F(1,10), F(4), F(5), F(10), F(12)):
            u, vv = hazards(v)
            self.assertTrue(u > 0 and vv > 0)
            self.assertEqual(clock_parity(v), H)
        self.assertEqual(hazards(5), (F(5), F(5)))
        self.assertEqual(hazards(4), (F(24,5), F(4)))

    def test_simple_rational_perfect_reader_alias(self):
        # Two distinct source contrasts despite equal clock endpoint parity.
        self.assertEqual(source_contrast(1,5,4), F(3,469))
        self.assertEqual(source_contrast(2,5,4), F(7,981))
        self.assertEqual(source_contrast(0,5,4), 0)
        self.assertEqual(clock_parity(5), clock_parity(4))

    def test_independent_four_state_generator(self):
        for v in (F(4), F(5), F(7), F(10)):
            for a in (0,1,2,3):
                self.assertEqual(stopped_joint_resolvent(a,v,'source'),
                                 (1-stop_laplace(v,2*a))/2)
                self.assertEqual(stopped_joint_resolvent(a,v,'clock'),H)
                self.assertTrue(F(0) <= stopped_joint_resolvent(a,v,'joint') <= H)

    def test_exact_two_target_existence_certificate(self):
        # L(v,s) is strictly increasing in v for s>0; see report's derivative.
        left = endpoint_certificate(*LEFT)
        right = endpoint_certificate(*RIGHT)
        self.assertTrue(left[0] < left[1] < 0)
        self.assertTrue(0 < right[0] < right[1])
        # Continuity + intermediate value theorem yields positive real v0,v1
        # with BOTH original R90V source contrasts exactly matched.
        self.assertLess(LEFT[0],RIGHT[0])
        self.assertLess(LEFT[2],RIGHT[1])

    def test_third_rate_separates_exact_two_target_alias(self):
        v0_lo, v1_lo, _ = LEFT
        v0_hi, _, v1_hi = RIGHT
        # Monotonicity of L(v,s) bounds the exact root's third-rate contrast.
        low = source_contrast(3,v0_lo,v1_hi)
        high = source_contrast(3,v0_hi,v1_lo)
        self.assertTrue(low < high < TARGET[3])
        self.assertTrue(F(1,10000) < TARGET[3]-high)
        self.assertTrue(TARGET[3]-low < F(1,7000))

    def test_clock_first_flip_latch_exposes_hidden_sampler(self):
        for v in (F(4), F(5), F(7), F(10)):
            self.assertEqual(first_flip_latch_resolvent(v), first_clock_flip_flag(v))
        self.assertEqual(first_clock_flip_flag(5),F(1,6))
        self.assertEqual(first_clock_flip_flag(4),F(5,29))
        # At the exact two-target root, the finite clock-only flag asymmetry
        # is strictly positive and bounded without knowing the root numerically.
        v0_lo, v1_lo, _ = LEFT
        v0_hi, _, v1_hi = RIGHT
        low = first_clock_flip_flag(v1_hi)-first_clock_flip_flag(v0_lo)
        high = first_clock_flip_flag(v1_lo)-first_clock_flip_flag(v0_hi)
        self.assertTrue(F(7,1000) < low < high < F(8,1000))

    def test_equal_sampler_control_and_frozen_source(self):
        for a in (0,1,2,3):
            self.assertEqual(source_contrast(a,5,5),0)
            self.assertEqual(source_contrast(0,5,4),0)
        self.assertEqual(first_clock_flip_flag(5)-first_clock_flip_flag(5),0)

    def test_input_guards(self):
        for v in (0,-1):
            with self.assertRaises(ValueError):
                hazards(v)
        with self.assertRaises(ValueError):
            source_contrast(-1,5,4)
        with self.assertRaises(ValueError):
            stop_laplace(5,-1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
