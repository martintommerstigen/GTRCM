"""GTRCM G2/G4: exact natural-regime witness partial identification.

All variables are chosen representations, not generated physics.
Run: python -m unittest -v test_2026_11_10_source_anchor_partial_identification.py
"""
from fractions import Fraction as F
from collections import defaultdict
import unittest

Q = lambda a, b=1: F(a, b)

# Joint probability masses indexed by (source event S, gateway event Z, witness W).
# Z=1 entails S=1.  No conditional independence of W and Z is assumed.
A = {
    (1, 1, 1): Q(1, 5), (1, 1, 0): Q(1, 20),
    (0, 0, 1): Q(1, 5), (0, 0, 0): Q(11, 20),
}
B = {
    (1, 1, 1): Q(1, 5), (1, 1, 0): Q(1, 20),
    (1, 0, 1): Q(2, 25), (1, 0, 0): Q(7, 100),
    (0, 0, 1): Q(3, 25), (0, 0, 0): Q(12, 25),
}
C = {
    (1, 1, 1): Q(1, 5), (1, 1, 0): Q(1, 20),
    (1, 0, 1): Q(1, 40), (1, 0, 0): Q(1, 40),
    (0, 0, 1): Q(7, 40), (0, 0, 0): Q(21, 40),
}

def mass(model, condition):
    return sum((p for (s, z, w), p in model.items() if condition(s, z, w)), Q(0))

def observed(model):
    result = defaultdict(lambda: Q(0))
    for (s, z, w), p in model.items():
        result[(z, w)] += p
    return dict(result)

def metrics(model):
    p = mass(model, lambda s, z, w: s == 1)
    z = mass(model, lambda s, z, w: z == 1)
    w = mass(model, lambda s, z, w: w == 1)
    sensitivity = mass(model, lambda s, z, w: s == 1 and w == 1) / p
    false_positive = mass(model, lambda s, z, w: s == 0 and w == 1) / (1 - p)
    return p, z, w, sensitivity, false_positive

def mix(a, b, t):
    return {key: (1-t)*a.get(key, Q(0)) + t*b.get(key, Q(0))
            for key in a.keys() | b.keys()}

class SourceAnchorTests(unittest.TestCase):
    def test_normalized_nonnegative_and_gateway_subset(self):
        for model in (A, B, C):
            self.assertEqual(sum(model.values()), 1)
            self.assertTrue(all(x >= 0 for x in model.values()))
            self.assertTrue(all(not z or s for s, z, w in model))

    def test_complete_joint_observations_identical(self):
        expected = {(1,1): Q(1,5), (1,0): Q(1,20),
                    (0,1): Q(1,5), (0,0): Q(11,20)}
        for model in (A, B, C):
            self.assertEqual(observed(model), expected)

    def test_different_hidden_source_and_completeness(self):
        self.assertEqual(metrics(A)[0], Q(1,4))
        self.assertEqual(metrics(B)[0], Q(2,5))
        self.assertEqual(metrics(C)[0], Q(3,10))
        self.assertEqual(metrics(A)[1]/metrics(A)[0], Q(1))
        self.assertEqual(metrics(B)[1]/metrics(B)[0], Q(5,8))
        self.assertEqual(metrics(C)[1]/metrics(C)[0], Q(5,6))

    def test_calibration_intervals_hold(self):
        for model in (A, B, C):
            p, z, w, s, f = metrics(model)
            self.assertEqual(z, Q(1,4))
            self.assertEqual(w, Q(2,5))
            self.assertTrue(Q(7,10) <= s <= Q(4,5))
            self.assertTrue(Q(1,5) <= f <= Q(3,10))

    def test_exact_calibration_identifies_marginal_without_independence(self):
        p, z, w, s, f = metrics(C)
        self.assertEqual((s, f), (Q(3,4), Q(1,4)))
        self.assertEqual((w-f)/(s-f), Q(3,10))
        # In C, W and Z are NOT conditionally independent given S.
        p_wz_given_s = mass(C, lambda s,z,w: s==1 and z==1 and w==1) / p
        p_w_given_s = s
        p_z_given_s = z/p
        self.assertNotEqual(p_wz_given_s, p_w_given_s*p_z_given_s)

    def test_sharp_marginal_bound_with_gateway_subset(self):
        w = Q(2,5)
        p_lower_w = (w-Q(3,10))/(Q(4,5)-Q(3,10))
        p_upper_w = (w-Q(1,5))/(Q(7,10)-Q(1,5))
        self.assertEqual(p_lower_w, Q(1,5))
        self.assertEqual(p_upper_w, Q(2,5))
        self.assertEqual(max(p_lower_w, Q(1,4)), Q(1,4))
        self.assertEqual(p_upper_w, Q(2,5))
        # A and B attain the endpoints with the same FULL observed (Z,W) law.
        self.assertEqual(metrics(A)[0], Q(1,4))
        self.assertEqual(metrics(B)[0], Q(2,5))

    def test_every_intermediate_source_rate_attainable(self):
        for i in range(101):
            t = Q(i,100)
            m = mix(A, B, t)
            self.assertEqual(observed(m), observed(A))
            p,z,w,s,f = metrics(m)
            self.assertEqual(p, Q(1,4)+t*(Q(2,5)-Q(1,4)))
            self.assertTrue(Q(7,10) <= s <= Q(4,5))
            self.assertTrue(Q(1,5) <= f <= Q(3,10))

    def test_completeness_bounds_are_sharp(self):
        lower = Q(1,4)/Q(2,5)
        upper = Q(1,4)/Q(1,4)
        self.assertEqual((lower, upper), (Q(5,8), Q(1)))
        self.assertEqual(metrics(B)[1]/metrics(B)[0], lower)
        self.assertEqual(metrics(A)[1]/metrics(A)[0], upper)

    def test_independent_exhaustive_joint_completion_grid(self):
        # Independently allocate the unobserved S label within the two Z=0 cells.
        # All observed (Z,W) masses are held fixed; no W/Z conditional independence.
        feasible = []
        for ix in range(21):
            for iy in range(56):
                x, y = Q(ix,100), Q(iy,100)
                p = Q(1,4) + x + y
                if p >= 1:
                    continue
                s = (Q(1,5) + x) / p
                f = (Q(1,5) - x) / (1-p)
                if Q(7,10) <= s <= Q(4,5) and Q(1,5) <= f <= Q(3,10):
                    feasible.append((p,x,y))
        self.assertTrue(feasible)
        self.assertEqual(min(x[0] for x in feasible), Q(1,4))
        self.assertEqual(max(x[0] for x in feasible), Q(2,5))
        self.assertIn((Q(1,4), Q(0), Q(0)), feasible)
        self.assertIn((Q(2,5), Q(2,25), Q(7,100)), feasible)

    def test_gateway_only_witness_cannot_help(self):
        # W generated only from Z with the same response in both worlds.
        for z in (0,1):
            pa = sum(p for (zz,w),p in observed(A).items() if zz==z)
            pb = sum(p for (zz,w),p in observed(B).items() if zz==z)
            self.assertEqual(pa, pb)
        # This does NOT assert that such a W has calibrated response to S.

    def test_no_source_anchoring_from_authentication(self):
        # A deterministic signature/hash of the visible report cannot split A and B.
        import hashlib
        def transcript(model):
            return tuple(sorted((k, str(v)) for k,v in observed(model).items()))
        self.assertEqual(hashlib.sha256(repr(transcript(A)).encode()).digest(),
                         hashlib.sha256(repr(transcript(B)).encode()).digest())

if __name__ == '__main__':
    unittest.main()
