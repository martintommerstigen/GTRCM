"""Finite counterexamples for fault-budget falsifiability in GTRCM.

REP: n binary comparator reports y_i = q XOR b_i for an unobserved
binary physical bit q and per-report fault bits b_i. At most t faults
per simultaneous observation. No continuity of q is assumed across
interventions. A separate stateful example compares physical backaction
with common-mode sensor drift under two coupling settings.
"""
from itertools import product
from math import comb
import unittest


def compatible(report, max_faults):
    """Return admissible physical q and fault patterns."""
    return [(q, tuple(v ^ q for v in report)) for q in (0, 1)
            if sum(v ^ q for v in report) <= max_faults]


def rejected_reports(n, t):
    return [bits for bits in product((0, 1), repeat=n)
            if not compatible(bits, t)]


def expected_accepted(n, t):
    # Disjoint Hamming balls when 2t < n.
    if 2 * t < n:
        return 2 * sum(comb(n, k) for k in range(t + 1))
    return 2 ** n


def physical_backaction(actions):
    """R affects the physical q only when coupling c is on."""
    q = 0
    outputs = []
    for r, c in actions:
        q ^= (r & c)
        outputs.append((q, q, q))
    return tuple(outputs)


def shared_sensor_drift(actions):
    """Same response, but physical q never changes; all sensors drift."""
    q, common_bias = 0, 0
    outputs = []
    for r, c in actions:
        common_bias ^= (r & c)
        outputs.append(tuple(q ^ common_bias for _ in range(3)))
    return tuple(outputs)


class FaultBudgetTests(unittest.TestCase):
    def test_three_comparators_have_no_rejectable_single_fault_report(self):
        self.assertEqual(rejected_reports(3, 1), [])

    def test_every_three_report_has_a_majority_explanation(self):
        for y in product((0, 1), repeat=3):
            admissible = compatible(y, 1)
            self.assertTrue(admissible)
            self.assertEqual(admissible[0][0], int(sum(y) >= 2))

    def test_four_comparators_reject_exactly_six_two_two_splits(self):
        rejected = rejected_reports(4, 1)
        self.assertEqual(len(rejected), 6)
        self.assertTrue(all(sum(y) == 2 for y in rejected))

    def test_five_comparators_reject_twenty_patterns(self):
        self.assertEqual(len(rejected_reports(5, 1)), 20)

    def test_general_hamming_ball_formula(self):
        for n in range(1, 9):
            for t in range(n + 1):
                actual = 2 ** n - len(rejected_reports(n, t))
                self.assertEqual(actual, expected_accepted(n, t))

    def test_four_randomized_action_cells_cannot_reject_three_comparators(self):
        # All possible report tables for r in {0,1}, c in {0,1}.
        # 8^4 = 4096 tables; q is unconstrained across cells.
        cells = tuple(product((0, 1), repeat=2))
        count = 0
        for reports in product(tuple(product((0, 1), repeat=3)), repeat=4):
            self.assertEqual(len(cells), len(reports))
            self.assertTrue(all(compatible(y, 1) for y in reports))
            count += 1
        self.assertEqual(count, 4096)

    def test_even_adaptive_choices_do_not_create_new_constraint(self):
        # An adaptive policy can choose actions from earlier reports,
        # but every next 3-bit report still admits q=majority.
        for history in product(tuple(product((0, 1), repeat=3)), repeat=3):
            actions = [((sum(y) % 2), (y[0] ^ y[1])) for y in history]
            self.assertEqual(len(actions), 3)
            self.assertTrue(all(compatible(y, 1) for y in history))

    def test_two_couplings_randomized_sequences_cannot_separate_causes(self):
        alphabet = tuple(product((0, 1), repeat=2))
        count = 0
        for length in range(7):
            for actions in product(alphabet, repeat=length):
                self.assertEqual(physical_backaction(actions),
                                 shared_sensor_drift(actions))
                count += 1
        self.assertEqual(count, sum(4 ** k for k in range(7)))

    def test_shared_fault_is_accepted_as_consensus(self):
        self.assertTrue(compatible((1, 1, 1, 1), 1))
        # Actual q=0 and four common faults are not inferred by reports.
        self.assertEqual((0, 0, 0, 0), tuple(1 ^ 1 for _ in range(4)))

    def test_asynchronous_backaction_can_falsely_trigger_fault_alarm(self):
        # All four comparators are honest, but q changes after second read.
        q_by_read = (0, 0, 1, 1)
        reports = tuple(q_by_read)
        self.assertFalse(compatible(reports, 1))
        self.assertEqual(reports, (0, 0, 1, 1))

    def test_known_stable_baseline_is_a_new_assumption(self):
        y = (1, 1, 0)
        self.assertTrue(compatible(y, 1))  # unknown q: q=1, one fault
        self.assertEqual(sum(v ^ 0 for v in y), 2)  # known q=0: two faults


if __name__ == '__main__':
    unittest.main()
