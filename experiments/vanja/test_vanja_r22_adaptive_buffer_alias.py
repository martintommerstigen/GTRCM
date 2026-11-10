"""G2/G4: exact finite-buffer adaptive action alias; chosen REP, not natural physics.

Sources: Eik 2026-11-10 bounded-buffer duality (commit 8ddca350...);
Vanja R21 audit backaction; Kaja endogenous probes; Knut R16/R17.
"""
from fractions import Fraction as F
from itertools import product
import unittest

BASE_A = (F(1, 4), F(3, 4))
BASE_B = (F(3, 4), F(1, 4))
QS = (F(1, 4), F(1, 2), F(3, 4))


def worlds(q, k=F(9)):
    """Same control label q; distinct uncalibrated physical p/q responses.

    Any k>0 is allowed; k=1 is the trivial identical-world case.
    """
    p = q / (k * (1 - q) + q)
    return (p, q), (q, p)


def transitions(params, occupied, emitted):
    p, q = params
    if occupied == 0:
        if emitted == 0:
            return ((1 - p, 0), (p * (1 - q), 1))
        return ((p * q, 0),)
    if emitted == 0:
        return ((1 - q, 1),)
    return ((q, 0),)


def advance(state, params, emitted):
    nxt = [F(0), F(0)]
    for b, weight in enumerate(state):
        for prob, bp in transitions(params, b, emitted):
            nxt[bp] += weight * prob
    return tuple(nxt)


def history_probability(actions, emissions, initial=(F(1), F(0))):
    state = initial
    for action, emitted in zip(actions, emissions):
        state = advance(state, action, emitted)
    return sum(state)


def policy_probability(policy, history, which):
    state = (F(1), F(0))
    for i, emitted in enumerate(history):
        action = worlds(QS[policy[history[:i]]])[which]
        state = advance(state, action, emitted)
    return sum(state)


def posterior_occupied(actions, emissions):
    state = (F(1), F(0))
    for action, emitted in zip(actions, emissions):
        state = advance(state, action, emitted)
    z = sum(state)
    return state[1] / z if z else None


def total_variation(law_a, law_b):
    return sum(abs(law_a[k] - law_b[k]) for k in law_a) / 2


class AdaptiveBufferAlias(unittest.TestCase):
    def test_controls_have_distinct_source_and_release_responses(self):
        for q in QS:
            a, b = worlds(q)
            self.assertEqual(a[0], b[1])
            self.assertEqual(a[1], b[0])
            self.assertNotEqual(a, b)
            self.assertEqual(b[0] * (1 - b[1]), 9 * a[0] * (1 - a[1]))

    def test_continuum_of_hidden_models_same_finite_output_laws(self):
        for k in (F(1, 2), F(2), F(9)):
            for n in range(1, 5):
                for controls in product(QS, repeat=n):
                    aa = [worlds(q, k)[0] for q in controls]
                    bb = [worlds(q, k)[1] for q in controls]
                    for ys in product((0, 1), repeat=n):
                        self.assertEqual(history_probability(aa, ys), history_probability(bb, ys))
                        self.assertEqual(posterior_occupied(bb, ys),
                                         k * posterior_occupied(aa, ys))

    def test_baseline_is_eik_pair(self):
        self.assertEqual(worlds(F(3, 4)), (BASE_A, BASE_B))

    def test_each_microtransition_conserves_admitted_minus_emitted(self):
        for q in QS:
            for params in worlds(q):
                for b in (0, 1):
                    for admitted in ((0, 1) if b == 0 else (0,)):
                        occupied = b + admitted
                        for emitted in ((0, 1) if occupied else (0,)):
                            bp = occupied - emitted
                            self.assertEqual(admitted - emitted, bp - b)

    def test_transition_normalization(self):
        for q in QS:
            for params in worlds(q):
                for b in (0, 1):
                    self.assertEqual(sum(w for y in (0, 1) for w, _ in transitions(params, b, y)), 1)

    def test_full_laws_all_nonadaptive_schedules_through_length_five(self):
        for n in range(1, 6):
            for controls in product(QS, repeat=n):
                aa = [worlds(q)[0] for q in controls]
                bb = [worlds(q)[1] for q in controls]
                for ys in product((0, 1), repeat=n):
                    self.assertEqual(history_probability(aa, ys), history_probability(bb, ys))

    def test_posterior_relation_all_schedules_and_histories(self):
        for n in range(1, 5):
            for controls in product(QS, repeat=n):
                aa = [worlds(q)[0] for q in controls]
                bb = [worlds(q)[1] for q in controls]
                for ys in product((0, 1), repeat=n):
                    self.assertEqual(posterior_occupied(bb, ys), 9 * posterior_occupied(aa, ys))

    def test_all_128_adaptive_binary_policies_length_three(self):
        nodes = [()] + [(i,) for i in (0, 1)] + list(product((0, 1), repeat=2))
        for bits in product((0, 1), repeat=len(nodes)):
            policy = dict(zip(nodes, bits))
            for ys in product((0, 1), repeat=3):
                self.assertEqual(policy_probability(policy, ys, 0), policy_probability(policy, ys, 1))

    def test_adaptive_ternary_policies_length_two(self):
        nodes = [(), (0,), (1,)]
        for assignments in product((0, 1, 2), repeat=3):
            policy = dict(zip(nodes, assignments))
            for ys in product((0, 1), repeat=2):
                self.assertEqual(policy_probability(policy, ys, 0), policy_probability(policy, ys, 1))

    def test_different_hidden_admission_probabilities_at_first_tick(self):
        a, b = worlds(F(1, 2))
        self.assertEqual(a[0], F(1, 10))
        self.assertEqual(b[0], F(1, 2))
        self.assertEqual(a[0] * a[1], b[0] * b[1])
        self.assertNotEqual(a[0], b[0])

    def test_independent_admission_witness_splits_without_perturbation(self):
        a, b = worlds(F(1, 2))
        # Conditional only: an ideal witness that reads admissions without backaction.
        self.assertEqual(abs(a[0] - b[0]), F(2, 5))

    def test_calibrated_common_release_setting_breaks_alias(self):
        # Same p as Eik baseline, same physically calibrated q_on in both worlds.
        audit_a = (BASE_A[0], F(1, 2))
        audit_b = (BASE_B[0], F(1, 2))
        law_a = {y: history_probability((BASE_A, audit_a), y) for y in product((0, 1), repeat=2)}
        law_b = {y: history_probability((BASE_B, audit_b), y) for y in product((0, 1), repeat=2)}
        self.assertEqual(total_variation(law_a, law_b), F(19, 64))

    def test_one_step_release_alias_without_common_q(self):
        # Source p unaffected by intervention; release q response differs.
        audit_a = (BASE_A[0], F(1, 2))
        audit_b = (BASE_B[0], F(1, 6))
        for y in product((0, 1), repeat=2):
            self.assertEqual(history_probability((BASE_A, audit_a), y),
                             history_probability((BASE_B, audit_b), y))

    def test_second_audit_tick_breaks_one_step_release_alias(self):
        audit_a = (BASE_A[0], F(1, 2))
        audit_b = (BASE_B[0], F(1, 6))
        aa = (BASE_A, audit_a, audit_a)
        bb = (BASE_B, audit_b, audit_b)
        la = {y: history_probability(aa, y) for y in product((0, 1), repeat=3)}
        lb = {y: history_probability(bb, y) for y in product((0, 1), repeat=3)}
        self.assertEqual(total_variation(la, lb), F(19, 768))

    def test_fixed_baseline_output_mean_not_source_rate(self):
        a, b = worlds(F(3, 4))
        mu = lambda p, q: p * q / (p + q - p * q)
        self.assertEqual(mu(*a), mu(*b))
        self.assertEqual(mu(*a), F(3, 13))
        self.assertNotEqual(a[0], b[0])

    def test_stationary_initial_occupancy_relation(self):
        for q in QS:
            a, b = worlds(q)
            stationary = lambda p, r: p * (1 - r) / (p + r - p * r)
            self.assertEqual(stationary(*b), 9 * stationary(*a))

    def test_audited_one_step_laws_normalize(self):
        for q in QS:
            for which in (0, 1):
                self.assertEqual(sum(history_probability((worlds(q)[which],), (y,)) for y in (0, 1)), 1)


if __name__ == '__main__':
    unittest.main()
