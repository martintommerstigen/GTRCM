"""GTRCM R62: crossed, same-shot relative witnesses.

Conditional second-moment identifiability, NOT generated natural physics.
All tests use exact rational arithmetic (Python standard library).
"""
from fractions import Fraction as F
from itertools import product
import unittest

N = 3
SIGMA = ((F(1), F(1, 5), F(0)),
         (F(1, 5), F(2), F(0)),
         (F(0), F(0), F(3)))
D_ALIAS = ((F(4, 5), F(0), F(0)),
           (F(0), F(9, 5), F(0)),
           (F(0), F(0), F(16, 5)))


def cov(x, y):
    """Population covariance of equal-length, same-shot records."""
    if not x or len(x) != len(y):
        raise ValueError("cross covariance requires matched nonempty shot records")
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    return sum((a-mx)*(b-my) for a,b in zip(x,y)) / n


def block(x, y):
    """x,y: shot-aligned rows; columns are participant-relative channels."""
    if not x or len(x) != len(y) or len(set(map(len,x))) != 1 or len(set(map(len,y))) != 1:
        raise ValueError("shot alignment and rectangular records required")
    return tuple(tuple(cov([r[i] for r in x], [r[j] for r in y])
                       for j in range(len(y[0]))) for i in range(len(x[0])))


def quadratic(mat, g):
    return sum(g[i]*mat[i][j]*g[j] for i in range(len(g)) for j in range(len(g)))


def add_common(mat, c):
    return tuple(tuple(v+c for v in row) for row in mat)


def matched_block(records_a, records_b):
    """(shot_id, vector) records: reject duplicate/missing IDs, align explicitly."""
    if not records_a or not records_b:
        raise ValueError("missing shot provenance")
    ids_a = [k for k,_ in records_a]
    ids_b = [k for k,_ in records_b]
    if len(ids_a) != len(set(ids_a)) or len(ids_b) != len(set(ids_b)):
        raise ValueError("duplicate shot ID")
    if set(ids_a) != set(ids_b):
        raise ValueError("unmatched shot IDs")
    b_by_id = dict(records_b)
    return block([v for _,v in records_a], [b_by_id[k] for k in ids_a])


def reciprocal_contact_forces(z, wa, wb, qa, qb, ga, gb, i, j):
    """For H_int = ga*qa*(z_i-wa) + gb*qb*(z_j-wb).

    q_A and q_B are *internal pointer coordinates*, not lab positions.
    Source and reference physical translation momenta balance; pointer
    generalized momenta register relative coordinates and can backact.
    """
    fz = [F(0)] * len(z)
    fz[i] -= ga*qa
    fz[j] -= gb*qb
    return (tuple(fz), ga*qa, gb*qb,
            -ga*(z[i]-wa), -gb*(z[j]-wb))


def r61_alias_quadratic(g):
    assert sum(g) == 0
    return quadratic(SIGMA,g) == quadratic(D_ALIAS,g)


def shots(extra_common=False, correlated_witness=False, backaction=False):
    """Exhaustive 2^7 or 2^8 balanced latent Rademacher realizations.

    Z1=U, Z2=U/5+7V/5, Z3=W1+W2+W3 gives SIGMA exactly.
    W_A=2A, W_B=3B. Both arms access SAME source shot.
    If extra_common: all participants and witnesses shift by H (pure gauge).
    If correlated_witness: B witness additionally contains A, biasing C_AB.
    If backaction: second arm reads Z2+U/2 (source changed between arms).
    """
    arms_a, arms_b = [], []
    dim = 8 if extra_common else 7
    for signs in product((-1,1), repeat=dim):
        u,v,w1,w2,w3,a,b = signs[:7]
        h = signs[7] if extra_common else 0
        z = (F(u), F(u+7*v,5), F(w1+w2+w3))
        wa = F(2*a+h)
        wb = F(3*b+h+(a if correlated_witness else 0))
        za = tuple(zi+h for zi in z)
        zb = list(za)
        if backaction:
            zb[1] += F(u,2)
        arms_a.append(tuple(zi-wa for zi in za))
        arms_b.append(tuple(zi-wb for zi in zb))
    return arms_a, arms_b


class CrossedWitnessTests(unittest.TestCase):
    def setUp(self):
        self.a, self.b = shots()

    def test_r61_relative_alias_remains(self):
        for i,j in product(range(-5,6), repeat=2):
            self.assertTrue(r61_alias_quadratic((i,j,-i-j)))

    def test_true_covariance_is_non_diagonal(self):
        self.assertEqual(SIGMA[0][1], F(1,5))
        self.assertNotEqual(SIGMA,D_ALIAS)

    def test_same_shot_cross_block_recovers_true_sigma(self):
        self.assertEqual(block(self.a,self.b), SIGMA)

    def test_reversed_cross_block_is_symmetric(self):
        self.assertEqual(block(self.b,self.a),SIGMA)

    def test_within_arm_contains_witness_variance(self):
        self.assertEqual(block(self.a,self.a),add_common(SIGMA,F(4)))
        self.assertEqual(block(self.b,self.b),add_common(SIGMA,F(9)))

    def test_witness_difference_is_source_free(self):
        diffs = [tuple(ai-bi for ai,bi in zip(ar,br)) for ar,br in zip(self.a,self.b)]
        self.assertEqual(block(diffs,diffs),tuple(tuple(F(13) for _ in range(N)) for _ in range(N)))

    def test_same_shot_is_essential(self):
        # Independent source shot in B, and independent anchors: cross block is zero.
        # A simpler exhaustive tensor product for one source coordinate, two shots and two anchors.
        x,y=[],[]
        for u1,u2,a,b in product((-1,1),repeat=4):
            x.append((F(u1-2*a),))
            y.append((F(u2-3*b),))
        self.assertEqual(block(x,y),((F(0),),))
        self.assertNotEqual(SIGMA[0][0],F(0))

    def test_shared_reference_mode_biases_cross_block(self):
        a,b=shots(correlated_witness=True)
        self.assertEqual(block(a,b),add_common(SIGMA,F(2)))
        self.assertNotEqual(block(a,b),SIGMA)

    def test_global_shift_is_invisible_even_to_cross_protocol(self):
        a,b=shots(extra_common=True)
        self.assertEqual(block(a,b),SIGMA)
        self.assertEqual(block(a,a),block(self.a,self.a))
        self.assertEqual(block(b,b),block(self.b,self.b))

    def test_backaction_changes_cross_covariance(self):
        a,b=shots(backaction=True)
        got=block(a,b)
        self.assertEqual(got[0][1],F(7,10))
        self.assertEqual(got[1][1],F(21,10))
        self.assertNotEqual(got, SIGMA)
        self.assertNotEqual(got[0][1],got[1][0])

    def test_symmetry_null_test_is_necessary_not_sufficient(self):
        a,b=shots(correlated_witness=True)
        m=block(a,b)
        self.assertEqual(m,tuple(zip(*m)))
        self.assertNotEqual(m,SIGMA)

    def test_bad_shot_count_fails_closed(self):
        with self.assertRaises(ValueError):
            block(self.a,self.b[:-1])
        with self.assertRaises(ValueError):
            cov([],[])

    def test_explicit_shot_provenance_can_align_reordered_records(self):
        a = list(enumerate(self.a))
        b = list(reversed(list(enumerate(self.b))))
        self.assertEqual(matched_block(a,b),SIGMA)

    def test_unmatched_shot_provenance_rejected(self):
        a = list(enumerate(self.a))
        b = list(enumerate(self.b))
        b[-1] = (9999,b[-1][1])
        with self.assertRaises(ValueError):
            matched_block(a,b)

    def test_duplicate_shot_provenance_rejected(self):
        a = list(enumerate(self.a))
        b = list(enumerate(self.b))
        b[-1] = (b[0][0],b[-1][1])
        with self.assertRaises(ValueError):
            matched_block(a,b)

    def test_reciprocal_contact_conserves_source_reference_momentum(self):
        z=(F(1),F(2),F(3))
        fz,fwa,fwb,_,_ = reciprocal_contact_forces(
            z,F(4),F(5),F(2),F(3),F(7),F(11),0,1)
        self.assertEqual(sum(fz)+fwa+fwb,F(0))
        self.assertNotEqual(fz,(F(0),F(0),F(0)))
        self.assertNotEqual(fwa,F(0))
        self.assertNotEqual(fwb,F(0))

    def test_pointer_response_is_relative_not_absolute(self):
        z=(F(1),F(2),F(3))
        out=reciprocal_contact_forces(z,F(4),F(5),F(2),F(3),F(7),F(11),0,1)
        shifted=reciprocal_contact_forces(tuple(v+F(19) for v in z),F(23),F(24),F(2),F(3),F(7),F(11),0,1)
        self.assertEqual(out,shifted)
        self.assertEqual(out[-2:],(F(21),F(33)))

    def test_anchor_noise_does_not_cancel_within_arm(self):
        self.assertEqual(block(self.a,self.a)[0][0],F(5))
        self.assertEqual(block(self.b,self.b)[0][0],F(10))
        self.assertEqual(block(self.a,self.b)[0][0],F(1))

    def test_source_cross_covariance_is_not_a_relative_gauge_invariant(self):
        # Σ' = Σ + c11^T is observationally equivalent in relative-only probes.
        c=F(3,5)
        sig2=add_common(SIGMA,c)
        for i,j in product(range(-3,4),repeat=2):
            g=(i,j,-i-j)
            self.assertEqual(quadratic(SIGMA,g),quadratic(sig2,g))
        self.assertNotEqual(SIGMA,sig2)
        # Crossed witnesses only select one lift after independent-anchor assumptions.

if __name__ == '__main__':
    unittest.main(verbosity=2)
