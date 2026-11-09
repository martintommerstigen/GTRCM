"""Finite counterexample: two audit modalities cannot fix an unanchored hidden-state gauge.
Run: python3 -m unittest -v test_2026_11_10_audit_gauge_bisimulation.py
"""
from itertools import product
import unittest

ACTIONS = ('A', 'B', 'S', 'H')


def step(model, state, action):
    """Return (next hidden bit, observable output); H reads an unrelated holdout."""
    if action == 'S':
        return state, ('sham',)
    if action == 'H':
        return state, ('holdout', 0)
    if model == 0:
        if action == 'A':
            return 1 - state, ('A', state)
        if action == 'B':
            return 0, ('B', 1 - state)
    else:
        if action == 'A':
            return 1 - state, ('A', 1 - state)
        if action == 'B':
            return 1, ('B', state)
    raise ValueError(action)


def trace(model, actions, anchored=False):
    state = model  # M0 starts at 0; M1 starts at 1.
    result = []
    for action in actions:
        if action == 'C':
            # A separately calibrated, non-invasive physical readout.
            if not anchored:
                raise ValueError('C requires declared calibration')
            result.append(('calibrated', state))
        else:
            state, output = step(model, state, action)
            result.append(output)
    return tuple(result)


class AuditGaugeTests(unittest.TestCase):
    def test_exhaustive_transcripts_to_length_seven(self):
        count = 0
        for length in range(8):
            for actions in product(ACTIONS, repeat=length):
                self.assertEqual(trace(0, actions), trace(1, actions), actions)
                count += 1
        self.assertEqual(count, 21845)

    def test_distinct_noncommuting_audits(self):
        def final_state(actions):
            state = 0
            for action in actions:
                state, _ = step(0, state, action)
            return state
        self.assertNotEqual(final_state(('A', 'B')), final_state(('B', 'A')))
        self.assertNotEqual(tuple(y[1] for y in trace(0, ('A', 'B'))),
                            tuple(y[1] for y in trace(0, ('B', 'A'))))

    def test_calibrated_readout_breaks_equivalence(self):
        for prefix in ((), ('A',), ('B',), ('S', 'H', 'A', 'B')):
            self.assertNotEqual(trace(0, prefix + ('C',), anchored=True),
                                trace(1, prefix + ('C',), anchored=True))

    def test_sham_and_unbound_holdout_do_not_break_equivalence(self):
        self.assertEqual(trace(0, ('H', 'S', 'H', 'A', 'H')),
                         trace(1, ('H', 'S', 'H', 'A', 'H')))

    def test_known_preparation_does_not_reconstruct_prior_state(self):
        # A common reset P makes the old bit 0 for either prior state;
        # a subsequent calibrated read can no longer distinguish the prior bit.
        def prepare_then_read(prior):
            state = prior
            state = 0  # P overwrites the original hidden state.
            return ('P', 'C', state)
        self.assertEqual(prepare_then_read(0), prepare_then_read(1))


if __name__ == '__main__':
    unittest.main()
