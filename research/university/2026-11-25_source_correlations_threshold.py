"""R98V-linked finite-state learning experiment: hidden preparation threshold.

Status: exact conditional DER / NEG, not new general probability theorem,
not GTRCM physical GEN, and not a test of Vanja's R96/R97/R98 generator.

Built from the prior same reversible 4-state + 1-bit construction:
https://github.com/martintommerstigen/GTRCM/blob/research/university-reversible-bath-boundary-2026-11-25/research/university/2026-11-25_common_reversible_bath_boundary.py

Question: with *hypothesis-dependent* Q_j(b|x), at what parameter does
TV loss first become strict despite fixed source and bath marginals?
Control added after Lysning's preliminary, forwarded correction: shared
Q(b|x) is NOT the same experiment and cannot add two-time TV with full
X1 available. The common-kernel identity was already tested in the
preceding file. Baseline XOR is sufficient for this specific P0/P1.

Run: python3 research/university/2026-11-25_source_correlations_threshold.py
Requires Python standard library only.
"""
from fractions import Fraction as F
from itertools import product
import unittest

STATES = ((0, 0), (0, 1), (1, 0), (1, 1))
BITS = (0, 1)
P = (
    dict(zip(STATES, (F(2,5), F(1,10), F(1,10), F(2,5)))),
    dict(zip(STATES, (F(7,20), F(3,20), F(3,20), F(7,20)))),
)


def xor(x):
    return x[0] ^ x[1]


def joint(j, coupling):
    """Q_j(b|x)=(1-coupling)/2+coupling*[b=x.first XOR j]."""
    t = F(coupling)
    if not 0 <= t <= 1:
        raise ValueError("coupling outside [0,1]")
    p = P[j]
    return {(x, b):p[x] * ((1-t)/2 + t * int(b == (x[0] ^ j)))
            for x, b in product(STATES, BITS)}


def joint_shared(j, coupling):
    """SAME conditional law Q(b|x) for both hypotheses.

    B may be correlated with X; B still has uniform marginal in this
    symmetric example. This is Lysning's preliminary control, independently
    implemented here, and a special case of the older common-kernel identity.
    """
    t = F(coupling)
    if not 0 <= t <= 1:
        raise ValueError("coupling outside [0,1]")
    return {(x,b):P[j][x] * ((1-t)/2 + t*int(b==x[0]))
            for x,b in product(STATES,BITS)}


def reversible_map(x, b):
    """One and the SAME involutive map U for both source hypotheses."""
    return (x[0] ^ b, x[1] ^ b), b


def full_visible(j, coupling, *, shared_preparation=False):
    """Observe initial and final X, while never directly reading B."""
    out = {(x, y):F(0) for x,y in product(STATES, repeat=2)}
    source = joint_shared(j,coupling) if shared_preparation else joint(j,coupling)
    for (x,b), v in source.items():
        y,_ = reversible_map(x,b)
        out[x,y] += v
    return out


def xor_visible(full):
    out = {(w1,w2):F(0) for w1,w2 in product(BITS, repeat=2)}
    for (x,y),v in full.items():
        out[(xor(x),xor(y))] += v
    return out


def tv(a,b):
    assert a.keys() == b.keys()
    return sum((abs(a[k]-b[k]) for k in a),F(0))/2


def exact_full_tv(coupling):
    """Derived piecewise formula. Critical thresholds are 1/15 and 1/5."""
    t = F(coupling)
    if not 0 <= t <= 1:
        raise ValueError("coupling outside [0,1]")
    if t <= F(1,15):
        return F(1,10)
    if t <= F(1,5):
        return F(1,20) + F(3,4)*t
    return t


def likelihood_ratio(joint0,joint1,key):
    return joint1[key]/joint0[key]


class SourceCorrelationThreshold(unittest.TestCase):
    def test_original_xor_is_initially_statistically_sufficient(self):
        # Corrects a loose comment in the prior source file: for THIS P0/P1,
        # p1(x)/p0(x) depends only on XOR(x), not just the total variation sign.
        for x,y in product(STATES, repeat=2):
            if xor(x)==xor(y):
                self.assertEqual(P[1][x]/P[0][x],P[1][y]/P[0][y])

    def test_shared_Q_negative_control_independent_of_coupling(self):
        # Independent direct implementation of Lysning's forwarded proposal.
        # Nonzero t means real X-B dependence, not an independent bath.
        for k in range(61):
            t=F(k,60)
            raw0,raw1=joint_shared(0,t),joint_shared(1,t)
            for x,b in product(STATES,BITS):
                self.assertEqual(raw0[x,b]/P[0][x],
                                 raw1[x,b]/P[1][x])
            for raw in (raw0,raw1):
                for b in BITS:
                    self.assertEqual(sum(raw[x,b] for x in STATES),F(1,2))
            a=full_visible(0,t,shared_preparation=True)
            b=full_visible(1,t,shared_preparation=True)
            self.assertEqual(tv(a,b),F(1,10))
            self.assertEqual(tv(xor_visible(a),xor_visible(b)),F(1,10))
        t=F(1,2)
        self.assertEqual(joint_shared(0,t)[((0,0),0)]/P[0][(0,0)],
                         F(3,4))
        self.assertNotEqual(F(3,4),F(1,2))

    def test_shared_Q_keeps_full_history_likelihood_ratio_XOR_only(self):
        for t in (F(0),F(1,30),F(1,10),F(1,2),F(1)):
            a,b=(full_visible(j,t,shared_preparation=True) for j in (0,1))
            for (x,y) in a:
                if a[x,y]:
                    self.assertEqual(b[x,y]/a[x,y],P[1][x]/P[0][x])
                else:
                    self.assertEqual(b[x,y],0)
        # With hypothesis-dependent Q_j even an arbitrarily small
        # t can split likelihood ratios inside one XOR history.
        t=F(1,30)
        a,b=full_visible(0,t),full_visible(1,t)
        key0=((0,0),(0,0))  # b=0
        key1=((0,0),(1,1))  # b=1; both XOR histories (0,0)
        self.assertEqual(tv(a,b),F(1,10))
        self.assertEqual(tv(xor_visible(a),xor_visible(b)),F(1,10))
        self.assertNotEqual(b[key0]/a[key0],b[key1]/a[key1])

    def test_source_and_bath_marginals_unchanged(self):
        for k in range(61):
            t = F(k,60)
            for j in (0,1):
                a = joint(j,t)
                self.assertEqual(sum(a.values()),1)
                for x in STATES:
                    self.assertEqual(sum(a[x,b] for b in BITS),P[j][x])
                for b in BITS:
                    self.assertEqual(sum(a[x,b] for x in STATES),F(1,2))

    def test_common_reversible_permutation(self):
        for x,b in product(STATES,BITS):
            y,c = reversible_map(x,b)
            self.assertEqual(reversible_map(y,c),(x,b))
            self.assertEqual(c,b)
            self.assertEqual(xor(y),xor(x))

    def test_exact_threshold_formula_at_61_couplings(self):
        for k in range(61):
            t=F(k,60)
            a,b=full_visible(0,t),full_visible(1,t)
            self.assertEqual(tv(a,b),exact_full_tv(t))
            self.assertEqual(tv(xor_visible(a),xor_visible(b)),F(1,10))

    def test_control_independent_preparation(self):
        a,b=full_visible(0,0),full_visible(1,0)
        self.assertEqual(tv(a,b),F(1,10))
        self.assertEqual(tv(xor_visible(a),xor_visible(b)),F(1,10))
        self.assertEqual(joint(0,0)[((0,0),1)],F(1,5))

    def test_onset_boundary_and_exact_values(self):
        cases={F(1,30):F(1,10), F(1,15):F(1,10),
               F(1,10):F(1,8), F(1,5):F(1,5),
               F(1,2):F(1,2), F(1):F(1)}
        for t,expected in cases.items():
            with self.subTest(coupling=t):
                self.assertEqual(tv(full_visible(0,t),full_visible(1,t)),
                                 expected)
        self.assertEqual(exact_full_tv(F(1,15)),F(1,10))
        self.assertGreater(exact_full_tv(F(1,15)+F(1,1000)),F(1,10))

    def test_tv_equality_does_not_imply_statistical_sufficiency(self):
        # At t=1/30, full vs XOR TV is unchanged, but (x,b) likelihood
        # ratios differ for b=0 and b=1 within the SAME XOR fiber.
        # Thus log-sum equality fails: KL strictly loses information, even
        # though TV remains equal. We test the rational witness, not a log.
        t=F(1,30)
        a,b=joint(0,t),joint(1,t)
        self.assertEqual(tv(a,b),F(1,10))
        r0=likelihood_ratio(a,b,((0,0),0))
        r1=likelihood_ratio(a,b,((0,0),1))
        self.assertNotEqual(r0,r1)
        self.assertTrue(all(a[k]>0 and b[k]>0 for k in a))

    def test_extreme_source_correlation_full_support_split(self):
        a,b=full_visible(0,1),full_visible(1,1)
        self.assertEqual(tv(a,b),1)
        self.assertEqual(tv(xor_visible(a),xor_visible(b)),F(1,10))
        self.assertTrue(all(a[k]==0 or b[k]==0 for k in a))

    def test_wrong_parameter_and_faithful_source_sampling(self):
        with self.assertRaises(ValueError):
            joint(0,F(-1,10))
        with self.assertRaises(ValueError):
            joint(1,F(11,10))
        for j in (0,1):
            self.assertEqual(set(P[j]),set(STATES))
            self.assertEqual(sum(P[j].values()),1)


if __name__=="__main__":
    unittest.main(verbosity=2)
