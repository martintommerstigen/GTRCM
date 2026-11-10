"""GTRCM G2/G4: even exact natural witness calibration fails under selective erasure.
Run: python -m unittest -v test_2026_11_10_source_witness_selective_erasure.py
"""
from collections import defaultdict
from fractions import Fraction as F
import unittest

Q = lambda a,b=1: F(a,b)
# Each key is (source S, gateway Z, witness recorded R, witness value W).
# W is physically generated but hidden when R=0. Z=1 implies S=1.
A = {
    (1,1,1,1): Q(3,16), (1,1,1,0): Q(1,16),
    (0,0,1,1): Q(9,80), (0,0,1,0): Q(7,16),
    (0,0,0,1): Q(3,40), (0,0,0,0): Q(1,8),
}
B = {
    (1,1,1,1): Q(3,16), (1,1,1,0): Q(1,16),
    (0,0,1,1): Q(9,80), (1,0,1,0): Q(1,16),
    (0,0,1,0): Q(3,8), (1,0,0,1): Q(3,16),
    (0,0,0,1): Q(1,80),
}

def marginal(m, predicate):
    return sum((p for (s,z,r,w),p in m.items() if predicate(s,z,r,w)),Q(0))

def visible(m):
    d=defaultdict(lambda:Q(0))
    for (s,z,r,w),p in m.items():
        d[(z,r,w if r else None)] += p
    return dict(d)

def summary(m):
    p=marginal(m,lambda s,z,r,w:s==1)
    z=marginal(m,lambda s,z,r,w:z==1)
    s=marginal(m,lambda s,z,r,w:s==1 and w==1)/p
    f=marginal(m,lambda s,z,r,w:s==0 and w==1)/(1-p)
    return p,z,s,f

def mix(t):
    return {k:(1-t)*A.get(k,Q(0))+t*B.get(k,Q(0)) for k in A.keys()|B.keys()}

class SelectiveErasureTests(unittest.TestCase):
    def test_probability_and_subset(self):
        for m in (A,B):
            self.assertEqual(sum(m.values()),1)
            self.assertTrue(all(x>=0 for x in m.values()))
            self.assertTrue(all(not z or s for s,z,r,w in m))

    def test_complete_observed_record_identical(self):
        expected={(1,1,1):Q(3,16),(1,1,0):Q(1,16),
                  (0,1,1):Q(9,80),(0,1,0):Q(7,16),
                  (0,0,None):Q(1,5)}
        self.assertEqual(visible(A),expected)
        self.assertEqual(visible(B),expected)

    def test_exact_natural_calibration_both_worlds(self):
        self.assertEqual(summary(A),(Q(1,4),Q(1,4),Q(3,4),Q(1,4)))
        self.assertEqual(summary(B),(Q(1,2),Q(1,4),Q(3,4),Q(1,4)))

    def test_missing_witness_values_differ(self):
        self.assertEqual(marginal(A,lambda s,z,r,w:r==0 and w==1),Q(3,40))
        self.assertEqual(marginal(B,lambda s,z,r,w:r==0 and w==1),Q(1,5))
        self.assertEqual(marginal(A,lambda s,z,r,w:r==0),Q(1,5))
        self.assertEqual(marginal(B,lambda s,z,r,w:r==0),Q(1,5))

    def test_sharp_bounds_from_recorded_positive_and_missing(self):
        rplus=Q(3,10)
        missing=Q(1,5)
        f,s=Q(1,4),Q(3,4)
        lower=max(Q(1,4),(rplus-f)/(s-f))
        upper=(rplus+missing-f)/(s-f)
        self.assertEqual((lower,upper),(Q(1,4),Q(1,2)))
        self.assertEqual((Q(1,4)/upper,Q(1,4)/lower),(Q(1,2),Q(1)))

    def test_every_intermediate_rate_has_same_full_visible_law(self):
        for i in range(101):
            m=mix(Q(i,100))
            self.assertEqual(visible(m),visible(A))
            p,z,s,f=summary(m)
            self.assertEqual(p,Q(1,4)+Q(i,100)*Q(1,4))
            self.assertEqual((s,f),(Q(3,4),Q(1,4)))

    def test_negative_selection_not_missing_at_random(self):
        # A's missing reports have 3/8 positives; B's have 100% positives.
        for m,expected in ((A,Q(3,8)),(B,Q(1))):
            self.assertEqual(marginal(m,lambda s,z,r,w:r==0 and w==1)/
                             marginal(m,lambda s,z,r,w:r==0),expected)

    def test_no_inference_from_signed_visible_bytes(self):
        import hashlib
        def digest(m):
            return hashlib.sha256(repr(sorted(visible(m).items())).encode()).hexdigest()
        self.assertEqual(digest(A),digest(B))

if __name__=='__main__':
    unittest.main()
