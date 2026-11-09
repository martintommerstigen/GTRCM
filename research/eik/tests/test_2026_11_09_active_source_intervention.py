"""Finite intervention identifiability counterexample for GTRCM Kilde-retur.

No physical sensors, network or real-world attestations are exercised.
"""
import itertools
import unittest


def observe(model, baseline, action=('none', None), adversary=False):
    """Return three binary sensor reports under a declared *model*.

    common: an accessible physical port A feeds all three outputs.
    separate: three independently routed ports were co-driven at baseline.
    downstream: changes the report at A after the causal paths.
    upstream: changes physical port A before the paths diverge.
    adversary: a compromised separate-system report layer mimics common.
    """
    assert model in ('common', 'separate')
    assert baseline in (0, 1)
    kind, value = action
    assert kind in ('none', 'downstream', 'upstream')
    assert kind == 'none' or value in (0, 1)
    if kind == 'none':
        return (baseline,) * 3
    if kind == 'downstream':
        return (value, baseline, baseline)
    if model == 'common' or adversary:
        return (value,) * 3
    return (value, baseline, baseline)


def distinguish(model1, model2, baseline, actions, adversary=False):
    return any(observe(model1, baseline, a) != observe(model2, baseline, a, adversary=adversary)
               for a in actions)


def can_fake_common_with_trusted_reports(baseline, trusted_indices):
    """Can a separate-source system mimic common after an upstream flip?

    Attacker may rewrite reports on all indices *not* in trusted_indices.
    Authenticated, source-bound reports cannot be rewritten.
    """
    common = observe('common', baseline, ('upstream', 1-baseline))
    separate = observe('separate', baseline, ('upstream', 1-baseline))
    return all(common[i] == separate[i] for i in trusted_indices)


class SourceInterventionTests(unittest.TestCase):
    def test_passive_equivalence(self):
        for b in (0, 1):
            self.assertEqual(observe('common', b), observe('separate', b))

    def test_downstream_interventions_never_distinguish(self):
        for b, v in itertools.product((0, 1), repeat=2):
            self.assertEqual(observe('common', b, ('downstream', v)),
                             observe('separate', b, ('downstream', v)))

    def test_upstream_opposite_is_discriminating(self):
        for b in (0, 1):
            a = ('upstream', 1-b)
            self.assertNotEqual(observe('common', b, a), observe('separate', b, a))

    def test_upstream_same_is_not_discriminating(self):
        for b in (0, 1):
            a = ('upstream', b)
            self.assertEqual(observe('common', b, a), observe('separate', b, a))

    def test_only_discriminating_actions_in_finite_space(self):
        for b in (0, 1):
            actions = [('none', None)] + [(kind, v) for kind in ('downstream', 'upstream') for v in (0, 1)]
            discriminating = [a for a in actions if distinguish('common', 'separate', b, [a])]
            self.assertEqual(discriminating, [('upstream', 1-b)])

    def test_compromised_report_layer_mimics_common(self):
        for b in (0, 1):
            for a in [('none', None)] + [(kind, v) for kind in ('downstream', 'upstream') for v in (0, 1)]:
                self.assertEqual(observe('common', b, a), observe('separate', b, a, adversary=True))

    def test_any_fixed_finite_sequence_mimicked(self):
        actions = [('none', None)] + [(kind, v) for kind in ('downstream', 'upstream') for v in (0, 1)]
        for b in (0, 1):
            for length in range(4):
                for seq in itertools.product(actions, repeat=length):
                    common = tuple(observe('common', b, a) for a in seq)
                    forged = tuple(observe('separate', b, a, adversary=True) for a in seq)
                    self.assertEqual(common, forged)

    def test_observation_without_trusted_port_fails(self):
        for b in (0, 1):
            actions = [('none', None), ('downstream', 0), ('downstream', 1)]
            self.assertFalse(distinguish('common', 'separate', b, actions))

    def test_trusted_upstream_port_succeeds(self):
        for b in (0, 1):
            self.assertTrue(distinguish('common', 'separate', b, [('upstream', 1-b)]))

    def test_exhaustive_trusted_witness_subsets(self):
        for b in (0, 1):
            for mask in range(8):
                trusted = {i for i in range(3) if mask & (1 << i)}
                # The intervention's cross-effect is only visible at B or C.
                self.assertEqual(can_fake_common_with_trusted_reports(b, trusted),
                                 not bool(trusted.intersection({1, 2})))

    def test_minimal_trusted_cross_effect_witness(self):
        for b in (0, 1):
            self.assertTrue(can_fake_common_with_trusted_reports(b, set()))
            self.assertTrue(can_fake_common_with_trusted_reports(b, {0}))
            self.assertFalse(can_fake_common_with_trusted_reports(b, {1}))
            self.assertFalse(can_fake_common_with_trusted_reports(b, {2}))

    def test_upstream_port_not_sufficient_under_compromised_reports(self):
        for b in (0, 1):
            self.assertFalse(distinguish('common', 'separate', b, [('upstream', 1-b)], adversary=True))


if __name__ == '__main__':
    unittest.main()
