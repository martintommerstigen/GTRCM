#!/usr/bin/env python3
"""Pairwise-access compatibility: finite counterexample (REP/NEG, not GEN)."""
from itertools import product
import unittest

MISSING = None
WITNESS = ((0, 0, MISSING), (MISSING, 0, 0), (1, MISSING, 0))

def shared_probes(a, b):
    return tuple(i for i, (x, y) in enumerate(zip(a, b))
                 if x is not MISSING and y is not MISSING)

def compatible(a, b):
    """None = no shared comparison; True/False = agreement on shared probes."""
    common = shared_probes(a, b)
    return None if not common else all(a[i] == b[i] for i in common)

def exhaustive_count():
    eligible = violations = 0
    for entries in product((MISSING, 0, 1), repeat=9):
        a, b, c = entries[:3], entries[3:6], entries[6:]
        ab, bc, ac = compatible(a, b), compatible(b, c), compatible(a, c)
        if None in (ab, bc, ac):
            continue
        eligible += 1
        if ab is True and bc is True and ac is False:
            violations += 1
    return eligible, violations

class ProbeCompatibilityTests(unittest.TestCase):
    def test_witness_nonempty_pairwise_overlap(self):
        a, b, c = WITNESS
        self.assertEqual(shared_probes(a, b), (1,))
        self.assertEqual(shared_probes(b, c), (2,))
        self.assertEqual(shared_probes(a, c), (0,))
        self.assertIs(compatible(a, b), True)
        self.assertIs(compatible(b, c), True)
        self.assertIs(compatible(a, c), False)

    def test_exhaustive_enumeration(self):
        self.assertEqual(exhaustive_count(), (13208, 408))

    def test_fixed_common_domain_is_transitive(self):
        vectors = tuple(product((0, 1), repeat=3))
        for a, b, c in product(vectors, repeat=3):
            if a == b and b == c:
                self.assertEqual(a, c)
        self.assertEqual(len(vectors), 8)

    def test_partial_signature_equality_is_transitive_but_stronger(self):
        """Unavailable access as formal data does not certify physical difference."""
        a, b, c = WITNESS
        self.assertNotEqual(a, b)
        self.assertNotEqual(b, c)
        self.assertNotEqual(a, c)
        vectors = tuple(product((MISSING, 0, 1), repeat=3))
        for x, y, z in product(vectors, repeat=3):
            if x == y and y == z:
                self.assertEqual(x, z)

    def test_no_shared_probe_is_not_equal(self):
        self.assertIsNone(compatible((0, None, None), (None, 1, None)))

if __name__ == '__main__':
    unittest.main()
