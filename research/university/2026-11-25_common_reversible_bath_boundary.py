"""Independent bounded counterexample for R98V C455(2), 2026-11-25.

NEG/DER in a stipulated classical finite-state model, NOT a GTRCM GEN claim.
Exact rational probabilities, independent of Vanja's four-state blind-root law.
Distinguish a common reversible dynamics from a common *uncorrelated*
bath preparation. No assumption of a physical/thermodynamic bath.

Run: python3 -m unittest -v research/university/2026-11-25_common_reversible_bath_boundary.py
"""
from fractions import Fraction as F
from itertools import product
import unittest

X = ((0,0), (0,1), (1,0), (1,1))
B = (0, 1)
P0 = dict(zip(X, (F(2,5), F(1,10), F(1,10), F(2,5))))
P1 = dict(zip(X, (F(7,20), F(3,20), F(3,20), F(7,20))))
Q = {0:F(1,2), 1:F(1,2)}


def w(x):
    return x[0] ^ x[1]


def U(x, b):
    """Same reversible permutation under both hypotheses; B conserved."""
    return (x[0]^b, x[1]^b), b


def initial_joint(j, correlated):
    p = (P0,P1)[j]
    if correlated:
        # Source-dependent X-B correlation, SAME X marginal p_j and B
        # marginal q=(1/2,1/2). This source correlation is IMPORTED.
        return {(x,b):p[x] if b==(x[0]^j) else F(0)
                for x,b in product(X,B)}
    return {(x,b):p[x]*Q[b] for x,b in product(X,B)}


def propagate_to_visible_pair(j, correlated):
    """Initial X and post-interaction X are both read; bath is hidden."""
    out={(x,y):F(0) for x,y in product(X,X)}
    for (x,b),v in initial_joint(j,correlated).items():
        y,_=U(x,b)
        out[x,y]+=v
    return out


def parity_paths(dist):
    out={(a,b):F(0) for a,b in product(B,B)}
    for (x,y),v in dist.items():
        out[(w(x),w(y))]+=v
    return out


def tv(a,b):
    assert a.keys()==b.keys()
    return sum((abs(a[x]-b[x]) for x in a),F(0))/2


class CommonReversibleBoundary(unittest.TestCase):
    def test_exact_probabilities(self):
        self.assertEqual(sum(P0.values()),1)
        self.assertEqual(sum(P1.values()),1)
        self.assertEqual(tv(P0,P1),F(1,10))
        # For THESE symmetric P0/P1, XOR is also likelihood-sufficient at X1:
        # ratios P1/P0 are constant within parity groups. Any extra
        # distinguishability below comes from the hypothesis-dependent
        # latent B preparation, not missing initial source information.
        W0={v:sum(P0[x] for x in X if w(x)==v) for v in B}
        W1={v:sum(P1[x] for x in X if w(x)==v) for v in B}
        self.assertEqual(tv(W0,W1),F(1,10))

    def test_initial_xor_likelihood_sufficiency(self):
        for x,y in product(X,repeat=2):
            if w(x)==w(y):
                self.assertEqual(P1[x]/P0[x],P1[y]/P0[y])

    def test_U_is_involution_and_bath_conserved(self):
        for x,b in product(X,B):
            y,c=U(x,b)
            self.assertEqual(U(y,c),(x,b))
            self.assertEqual(c,b)
            self.assertEqual(w(y),w(x))

    def test_same_bath_marginal_both_hypotheses(self):
        for correlated in (False, True):
            for j in (0,1):
                d=initial_joint(j,correlated)
                self.assertEqual(sum(d.values()),1)
                for x in X:
                    self.assertEqual(sum(d[x,b] for b in B), (P0,P1)[j][x])
                for b in B:
                    self.assertEqual(sum(d[x,b] for x in X),Q[b])

    def test_independent_bath_control_no_additional_tv(self):
        a=propagate_to_visible_pair(0,False)
        b=propagate_to_visible_pair(1,False)
        self.assertEqual(tv(a,b),F(1,10))
        self.assertEqual(tv(parity_paths(a),parity_paths(b)),F(1,10))

    def test_source_correlations_reveal_hidden_information(self):
        a=propagate_to_visible_pair(0,True)
        b=propagate_to_visible_pair(1,True)
        self.assertEqual(tv(a,b),F(1))
        self.assertEqual(tv(parity_paths(a),parity_paths(b)),F(1,10))
        self.assertEqual(tv(a,b)-tv(parity_paths(a),parity_paths(b)),F(9,10))
        # The complete visible X,Y histories have disjoint support under j0/j1.
        self.assertTrue(all(a[z]==0 or b[z]==0 for z in a))
        self.assertEqual(set(parity_paths(a)),set(parity_paths(b)))

    def test_no_loss_general_common_kernel_identity(self):
        # The stronger result is algebraic: if K(y|x) is the SAME
        # stochastic kernel, then sum_y |(p1-p0)(x) K(y|x)|
        # = |p1-p0|(x); full (X1,X2) TV equals initial TV.
        # Sample a different exact nontrivial common kernel.
        K={(x,y):F(1,2)*(y==x)+F(1,2)*(y==U(x,1)[0])
           for x,y in product(X,X)}
        self.assertTrue(all(sum(K[x,y] for y in X)==1 for x in X))
        a={(x,y):P0[x]*K[x,y] for x,y in product(X,X)}
        b={(x,y):P1[x]*K[x,y] for x,y in product(X,X)}
        self.assertEqual(tv(a,b),tv(P0,P1))
        self.assertEqual(tv(parity_paths(a),parity_paths(b)),tv(P0,P1))


if __name__=='__main__':
    unittest.main(verbosity=2)
