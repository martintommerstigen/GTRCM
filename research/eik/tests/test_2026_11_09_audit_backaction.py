"""GTRCM Kilde-retur: audit back-action can mimic a forged sensor report.

Synthetic finite model only. Not a physical sensor, Baton, or security proof.
"""
import itertools
import math
import unittest

REPORT = (1, 1, 0)  # A separate upstream intervention; two of three cross reports positive.
CROSS = range(3)


def run(history, sample, nondisturbing=False):
    """A trace is (reported bits, sampled indices, signed audit readings).

    attack: physical 000, report 110 forged at two channels.
    reactive: physical 110, report 110 honest; audit of a positive channel
              changes it to 0 before read, unless explicitly non-disturbing.
    Audit readings are authentic in both histories.
    """
    if history not in ('attack', 'reactive'):
        raise ValueError(history)
    physical = [0, 0, 0] if history == 'attack' else list(REPORT)
    readings = []
    for i in sample:
        if history == 'reactive' and not nondisturbing:
            physical[i] = 0  # the measurement itself changes the inspected state
        readings.append(physical[i])
    return (REPORT, tuple(sample), tuple(readings))


def detection_probability(population, forged, audit_size):
    """Exact mismatch chance, given hidden uniformly sampled audit subset."""
    total = math.comb(population, audit_size)
    clean = math.comb(population - forged, audit_size) if audit_size <= population - forged else 0
    return (total - clean, total)


class AuditBackActionTests(unittest.TestCase):
    def test_report_has_two_of_three_quorum(self):
        self.assertEqual(sum(REPORT), 2)

    def test_honest_and_forged_reports_are_equal(self):
        self.assertEqual(run('attack', ())[0], run('reactive', ())[0])

    def test_all_distinct_audit_sequences_same_with_backaction(self):
        for length in range(4):
            for sample in itertools.permutations(CROSS, length):
                self.assertEqual(run('attack', sample), run('reactive', sample))

    def test_all_repeated_audit_sequences_same_with_backaction(self):
        for length in range(5):
            for sample in itertools.product(CROSS, repeat=length):
                self.assertEqual(run('attack', sample), run('reactive', sample))

    def test_signed_audit_is_truthful_in_both_histories(self):
        for i in CROSS:
            self.assertEqual(run('attack', (i,))[2], (0,))
            self.assertEqual(run('reactive', (i,))[2], (0,))

    def test_nondisturbing_audit_separates_only_positive_channels(self):
        for i in CROSS:
            unequal = run('attack', (i,), nondisturbing=True) != run('reactive', (i,), nondisturbing=True)
            self.assertEqual(unequal, i in (0, 1))

    def test_two_distinct_nondisturbing_audits_guarantee_separation(self):
        for sample in itertools.permutations(CROSS, 2):
            self.assertNotEqual(run('attack', sample, True), run('reactive', sample, True))

    def test_random_one_audit_mismatch_probability_two_thirds(self):
        self.assertEqual(detection_probability(3, 2, 1), (2, 3))

    def test_random_two_audits_mismatch_probability_one(self):
        self.assertEqual(detection_probability(3, 2, 2), (3, 3))

    def test_zero_audit_no_difference(self):
        self.assertEqual(detection_probability(3, 2, 0), (0, 1))

    def test_revealed_audit_target_allows_selective_evasion(self):
        # If sample is known before committing a two-of-three positive report,
        # choose the two un-audited channels; honest audit reads baseline 0.
        for i in CROSS:
            report = tuple(int(j != i) for j in CROSS)
            self.assertEqual(sum(report), 2)
            self.assertEqual(report[i], 0)

    def test_backaction_negative_control_does_not_imply_forgery(self):
        # A mismatch between earlier report 1 and audit reading 0 is consistent
        # both with forgery and with an honest, disturbed measurement.
        for i in (0, 1):
            self.assertEqual(run('attack', (i,)), run('reactive', (i,)))
            self.assertNotEqual(REPORT[i], run('reactive', (i,))[2][0])

    def test_all_three_signed_audits_still_ambiguous(self):
        self.assertEqual(run('attack', (0, 1, 2)), run('reactive', (0, 1, 2)))

    def test_report_vector_fixed_for_both_histories(self):
        for history in ('attack', 'reactive'):
            for i in CROSS:
                self.assertEqual(run(history, (i,))[0], REPORT)


if __name__ == '__main__':
    unittest.main()
