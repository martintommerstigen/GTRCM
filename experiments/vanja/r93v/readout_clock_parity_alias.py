"""R93V: exact finite-state readout alias defeating R92V's clock-only witness.

REP/DER/DEM/NEG, not a natural-law GEN. All physical rates and channel
probabilities are selected, not derived. No external dependencies.
"""
from fractions import Fraction as F
import unittest

BETA = F(5)
# Pinned original R90/R92 exact rational source contrasts, from R92V C382.
TARGET = {
    1: F(647265446649866012011475, 72338507706682905682333768),
    2: F(10215927040843853714317525, 952893034563855784476324628),
    3: F(8971621120697279233790115, 838661049329815194504998888),
}

def source_parity(a):
    """P(source parity flips before an independent Exp(5) stop)."""
    a = F(a)
    if a < 0:
        raise ValueError("source flip rate must be nonnegative")
    return a / (BETA + 2*a)

def fitted_channels():
    """Exact two-point inversion for clock-label-dependent readout channels.

    At stop, Y=1 means 'recorded source changed'; X=1 means actual source
    changed. For initial clock c, f_c=P(Y=1|X=0,c) and
    s_c=P(Y=1|X=1,c). The initial clock bit and source bit are stored.
    """
    p1, p2 = source_parity(1), source_parity(2)
    slope = (TARGET[2]-TARGET[1])/(p2-p1)
    df = TARGET[1] - slope*p1
    ds = df + slope
    f0, s0 = F(1, 100), F(9, 10)  # explicitly assumed baseline detector
    f1, s1 = f0 + df, s0 + ds
    assert all(F(0) < q < F(1) for q in (f0, s0, f1, s1))
    return ((f0, s0), (f1, s1))

def predicted_readout(a, c0, channels):
    f, s = channels[c0]
    p = source_parity(a)
    return f*(1-p) + s*p

def observed_contrast(a, channels):
    return predicted_readout(a, 1, channels)-predicted_readout(a, 0, channels)

def solve_fraction(matrix, rhs):
    """Independent exact Gauss-Jordan solution; no floating point."""
    n = len(rhs)
    A = [[F(v) for v in row]+[F(rhs[i])] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if A[i][col]), None)
        if pivot is None:
            raise ValueError("singular linear system")
        A[col], A[pivot] = A[pivot], A[col]
        scale = A[col][col]
        A[col] = [v/scale for v in A[col]]
        for i in range(n):
            if i != col:
                scale = A[i][col]
                A[i] = [A[i][j]-scale*A[col][j] for j in range(n+1)]
    sol = [row[-1] for row in A]
    assert all(sum(F(matrix[i][j])*sol[j] for j in range(n)) == F(rhs[i])
               for i in range(n))
    return sol

def independent_resolvent(a, c0, channels, reward):
    """Four transient (X,Z) states, each with one-shot outcome transitions.

    X=source parity relative to stored k0; Z=clock parity relative to c0.
    Source flips at a; clock flips at 1. Both processes are independent.
    The one-shot stop occurs at total rate 5, irrespective of X,Z,c0.
    Absorbing outcomes (Y,Z) are chosen at that stop, with
    P(Y=1|X,c0) = f_c0 if X=0 else s_c0.
    """
    a = F(a)
    if a < 0 or c0 not in (0, 1):
        raise ValueError("invalid rate or initial clock label")
    states = [(x,z) for x in (0,1) for z in (0,1)]
    idx = {state:i for i,state in enumerate(states)}
    Q = [[F(0) for _ in states] for _ in states]
    for i,(x,z) in enumerate(states):
        Q[i][idx[(1-x,z)]] += a
        Q[i][idx[(x,1-z)]] += 1
        Q[i][i] -= a+1
    A = [[BETA*int(i==j)-Q[i][j] for j in range(4)]
         for i in range(4)]
    if reward == 'source':
        f,s = channels[c0]
        b = [BETA*(s if x else f) for x,z in states]
    elif reward == 'clock':
        b = [BETA*z for x,z in states]
    else:
        raise ValueError("unknown observable")
    return solve_fraction(A,b)[idx[(0,0)]]

class ReadoutClockParityAliasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.channels = fitted_channels()

    def test_stochastic_detector_probabilities(self):
        (f0,s0),(f1,s1) = self.channels
        self.assertTrue(F(0) < f0 < f1 < s0 < s1 < F(1))
        self.assertTrue(F(5,1000) < f1-f0 < F(6,1000))
        self.assertTrue(F(28,1000) < s1-s0 < F(29,1000))

    def test_exact_two_rate_alias_with_independent_source_clock(self):
        for a in (1,2):
            self.assertEqual(observed_contrast(a,self.channels), TARGET[a])
            self.assertEqual(independent_resolvent(a,1,self.channels,'source')-
                             independent_resolvent(a,0,self.channels,'source'),
                             TARGET[a])

    def test_clock_only_witness_is_exactly_symmetric(self):
        for a in (0,1,2,3,7):
            self.assertEqual(independent_resolvent(a,0,self.channels,'clock'),F(1,7))
            self.assertEqual(independent_resolvent(a,1,self.channels,'clock'),F(1,7))

    def test_exact_resolvent_and_independent_marginals(self):
        for a in (0,1,2,3,7):
            for c0 in (0,1):
                self.assertEqual(independent_resolvent(a,c0,self.channels,'source'),
                                 predicted_readout(a,c0,self.channels))

    def test_frozen_source_exposes_false_positive_channel(self):
        self.assertEqual(source_parity(0),0)
        self.assertEqual(observed_contrast(0,self.channels),
                         self.channels[1][0]-self.channels[0][0])
        self.assertTrue(F(5,1000)<observed_contrast(0,self.channels)<F(6,1000))

    def test_third_rate_and_calibration_separate_the_mechanisms(self):
        gap = TARGET[3]-observed_contrast(3,self.channels)
        self.assertTrue(F(-116,100000)<gap<F(-114,100000))
        self.assertNotEqual(self.channels[0][0],self.channels[1][0])
        self.assertNotEqual(self.channels[0][1],self.channels[1][1])

    def test_clock_blind_detector_negative_control(self):
        channels=(self.channels[0],self.channels[0])
        for a in (0,1,2,3):
            self.assertEqual(observed_contrast(a,channels),0)
            self.assertEqual(independent_resolvent(a,1,channels,'source'),
                             independent_resolvent(a,0,channels,'source'))

    def test_perfect_detector_negative_control(self):
        channels=((F(0),F(1)),(F(0),F(1)))
        for a in (0,1,2,3):
            self.assertEqual(observed_contrast(a,channels),0)
            self.assertEqual(predicted_readout(a,0,channels),source_parity(a))

if __name__ == '__main__':
    unittest.main(verbosity=2)
