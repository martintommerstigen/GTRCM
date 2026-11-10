"""G2/G4: exact finite-horizon downstream adaptive observation no-go.

Two source/gate mechanisms have the same post-gate Bernoulli law.
All downstream adaptive policies have identical output laws if the chosen
measurement kernels cannot feed back upstream. This is a conditional DER.
"""
import itertools
import unittest
from fractions import Fraction as F

A = (F(1, 3), F(1))
B = (F(2, 3), F(1, 2))
HISTORIES = ((), (0,), (1,), (0, 0), (0, 1), (1, 0), (1, 1))


def post_gate_p(world):
    return world[0] * world[1]


def report_one_prob(world, action):
    p = post_gate_p(world)
    if action == 0:
        return p  # perfect readout
    if action == 1:
        return F(1, 4) + F(1, 2) * p  # noisy readout
    raise ValueError('unsupported action')


def policy_from_bits(bits):
    return dict(zip(HISTORIES, bits))


def history_prob(world, policy, history):
    p = F(1)
    prefix = ()
    for bit in history:
        one = report_one_prob(world, policy[prefix])
        p *= one if bit else 1 - one
        prefix += (bit,)
    return p


def all_histories(horizon):
    return itertools.product((0, 1), repeat=horizon)


class DownstreamNoGo(unittest.TestCase):
    def test_distinct_source_rates(self):
        self.assertNotEqual(A[0], B[0])
        self.assertEqual(A[0], F(1, 3))
        self.assertEqual(B[0], F(2, 3))

    def test_same_post_gate_law(self):
        self.assertEqual(post_gate_p(A), post_gate_p(B))
        self.assertEqual(post_gate_p(A), F(1, 3))

    def test_different_hidden_loss(self):
        self.assertEqual(A[0] * (1 - A[1]), F(0))
        self.assertEqual(B[0] * (1 - B[1]), F(1, 3))

    def test_downstream_actions_are_informationally_distinct(self):
        self.assertEqual(report_one_prob(A, 0), F(1, 3))
        self.assertEqual(report_one_prob(A, 1), F(5, 12))
        self.assertNotEqual(report_one_prob(A, 0), report_one_prob(A, 1))

    def test_every_adaptive_policy_three_steps(self):
        for bits in itertools.product((0, 1), repeat=len(HISTORIES)):
            policy = policy_from_bits(bits)
            for history in all_histories(3):
                self.assertEqual(history_prob(A, policy, history),
                                 history_prob(B, policy, history))

    def test_128_policies_cover_all_binary_decision_nodes(self):
        self.assertEqual(len(HISTORIES), 7)
        self.assertEqual(2 ** len(HISTORIES), 128)

    def test_each_policy_law_normalizes(self):
        for bits in itertools.product((0, 1), repeat=len(HISTORIES)):
            policy = policy_from_bits(bits)
            self.assertEqual(sum(history_prob(A, policy, h) for h in all_histories(3)), F(1))

    def test_randomized_policy_mixture_still_aliases(self):
        p0 = policy_from_bits((0,) * 7)
        p1 = policy_from_bits((1,) * 7)
        for h in all_histories(3):
            mix_A = F(2, 5) * history_prob(A, p0, h) + F(3, 5) * history_prob(A, p1, h)
            mix_B = F(2, 5) * history_prob(B, p0, h) + F(3, 5) * history_prob(B, p1, h)
            self.assertEqual(mix_A, mix_B)

    def test_upstream_bypass_can_split_when_source_invariant(self):
        self.assertNotEqual(post_gate_p((A[0], F(1))), post_gate_p((B[0], F(1))))
        self.assertEqual(post_gate_p((B[0], F(1))), F(2, 3))

    def test_upstream_bypass_does_not_split_if_source_reacts(self):
        # B's source changes to 1/3 in the bypass regime: audit reads that regime.
        self.assertEqual(post_gate_p((A[0], F(1))), post_gate_p((F(1, 3), F(1))))
        self.assertNotEqual(A[0], B[0])


if __name__ == '__main__':
    unittest.main()
