"""R91V: state-dependent sampler can counterfeit R90V's endpoint contrast.

Exact rational counterexample; model-dependent physics, not a GTRCM GEN result.
"""
from fractions import Fraction as F
from itertools import product
import unittest


def solve(A, b):
    """Gauss-Jordan over rationals; independently verify residual."""
    original = [list(r) for r in A]
    rhs = list(b)
    A = [list(r) for r in A]
    b = list(b)
    n = len(b)
    for j in range(n):
        pivot = next((i for i in range(j, n) if A[i][j]), None)
        if pivot is None:
            raise ValueError("singular killed generator")
        if pivot != j:
            A[j], A[pivot] = A[pivot], A[j]
            b[j], b[pivot] = b[pivot], b[j]
        d = A[j][j]
        for k in range(j, n):
            A[j][k] /= d
        b[j] /= d
        for i in range(n):
            if i == j:
                continue
            d = A[i][j]
            if d:
                for k in range(j, n):
                    A[i][k] -= d*A[j][k]
                b[i] -= d*b[j]
    assert all(sum(original[i][j]*b[j] for j in range(n)) == rhs[i]
               for i in range(n))
    return b


def independent_formula(a, lam0, lam1):
    """F_1-F_0: independent k/c flips, c-dependent one-shot sampling."""
    a, lam0, lam1 = F(a), F(lam0), F(lam1)
    assert a > 0 and lam0 > 0 and lam1 > 0
    D = (2*a+1+lam0)*(2*a+1+lam1)-1
    return a*(lam0-lam1)/D


def independent_resolvent(a, lam0, lam1):
    """Separate four-state calculation, not reusing the closed formula."""
    a, lam0, lam1 = F(a), F(lam0), F(lam1)
    states = tuple(product((0,1), repeat=2))
    ix = {s:i for i,s in enumerate(states)}
    n = len(states)
    Q = [[F(0) for _ in states] for _ in states]
    for i,(k,c) in enumerate(states):
        for dst,rate in (((1-k,c),a), ((k,1-c),F(1))):
            Q[i][ix[dst]] += rate
            Q[i][i] -= rate
    lam = [lam1 if s[1] else lam0 for s in states]
    A = [[lam[i]*int(i==j)-Q[i][j] for j in range(n)]
         for i in range(n)]
    ans = {}
    for k0 in (0,1):
        rhs = [lam[i]*int(s[0]!=k0) for i,s in enumerate(states)]
        ans[k0] = solve(A,rhs)
    Fcs = [sum((ans[k][ix[(k,c)]] for k in (0,1)), F(0))/2
           for c in (0,1)]
    return Fcs[1]-Fcs[0]


def detector_events(s, a):
    """Unchanged R88V detector transition rules (k,c,pk,pc)."""
    k,c,pk,pc = s
    h = F(a)*F(15+4*pc,16)
    return (((1-k,c,1-pk,pc),h),
            ((k,1-c,pk,1-pc),F(1)),
            ((k,c,1-pk,pc),F(1)),
            ((k,c,pk,1-pc),F(3,4)))


def detector_contrast(a, lam0, lam1):
    """Unchanged 16-state R88V generator; modify only sampler hazard."""
    a,lam0,lam1 = F(a),F(lam0),F(lam1)
    assert a > 0 and lam0 > 0 and lam1 > 0
    states = tuple(product((0,1),repeat=4))
    ix = {s:i for i,s in enumerate(states)}
    n = len(states)
    Q = [[F(0) for _ in states] for _ in states]
    for i,s in enumerate(states):
        for dst,rate in detector_events(s,a):
            Q[i][ix[dst]] += rate
            Q[i][i] -= rate
    assert all(sum(row)==0 for row in Q)
    assert all(sum(Q[i][j] for i in range(n))==0 for j in range(n))
    lam = [lam1 if s[1] else lam0 for s in states]
    A = [[lam[i]*int(i==j)-Q[i][j] for j in range(n)]
         for i in range(n)]
    ans = {}
    for k0 in (0,1):
        rhs = [lam[i]*int(s[0]!=k0) for i,s in enumerate(states)]
        ans[k0] = solve(A,rhs)
    Fcs = [sum((ans[s[0]][i] for i,s in enumerate(states)
                if s[1]==c), F(0))/F(n,2) for c in (0,1)]
    return Fcs[1]-Fcs[0]


class SamplerSelectionTests(unittest.TestCase):
    def test_independent_source_exact_false_positive(self):
        for a,expected in ((1,F(1,118)),(2,F(1,94))):
            self.assertEqual(independent_formula(a,5,F(9,2)),expected)
            self.assertEqual(independent_resolvent(a,5,F(9,2)),expected)

    def test_independent_sampler_restores_zero(self):
        for a in (1,2):
            self.assertEqual(independent_resolvent(a,5,5),F(0))
            self.assertEqual(detector_contrast(a,5,5),F(0))

    def test_reversing_hazard_order_reverses_sign(self):
        for a in (1,2):
            self.assertLess(independent_formula(a,F(9,2),5),0)
            self.assertGreater(independent_formula(a,5,F(9,2)),0)

    def test_r88_detector_symmetry_broken_by_sampler(self):
        for a,lo,hi in ((1,F(869,100000),F(870,100000)),
                        (2,F(1071,100000),F(1072,100000))):
            d = detector_contrast(a,5,F(9,2))
            self.assertLess(lo,d)
            self.assertLess(d,hi)
            print("R88 a",a,"contrast",float(d))

    def test_r88_is_not_independent_source(self):
        for a in (1,2):
            self.assertNotEqual(detector_contrast(a,5,F(9,2)),
                                independent_formula(a,5,F(9,2)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
