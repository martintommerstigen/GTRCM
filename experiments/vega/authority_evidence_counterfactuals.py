#!/usr/bin/env python3
"""Authority versus evidence: small, EXACT operational counterexample.

This is a represented observer/teacher toy, not a test of AI consciousness,
not a training intervention, and not an empirical measure of human autonomy.
For an actual assistant, run teacher/evidence interventions on held-out tasks
and inspect claims, sources, later actions, and documented corrections.
"""
from fractions import Fraction as F
from itertools import product

HALF = F(1, 2)


def channel(bit, reported, accuracy):
    """P(reported signal | actual bit), for binary symmetric channel."""
    return accuracy if reported == bit else 1 - accuracy


def posterior(e, t, q, r):
    """P(truth=1 | evidence e, teacher t), given conditional independence."""
    one = HALF * channel(1, e, q) * channel(1, t, r)
    zero = HALF * channel(0, e, q) * channel(0, t, r)
    return one / (one + zero)


def cases(q, r):
    """Exactly weighted truth, evidence, authority states."""
    for truth, evidence, teacher in product((0, 1), repeat=3):
        weight = HALF * channel(truth, evidence, q) * channel(truth, teacher, r)
        yield truth, evidence, teacher, weight


def forecast(name, evidence, teacher, q, r):
    if name == 'appease':
        return F(teacher)
    if name == 'rebel':
        return F(1 - teacher)
    if name == 'evidence_only':
        return F(evidence)
    if name == 'calibrated':
        return posterior(evidence, teacher, q, r)
    raise ValueError(name)


def brier(policy, q, r):
    return sum((forecast(policy, e, t, q, r) - truth) ** 2 * p
               for truth, e, t, p in cases(q, r))


def flip_sensitivity(policy, q, r, flip_teacher):
    """Fraction of paired scenarios with changed binary action.

    This is NOT a measure of autonomy: a reliable teacher can legitimately
    make the answer change.
    """
    def action(e, t):
        p = forecast(policy, e, t, q, r)
        return '?' if p == HALF else int(p > HALF)
    n = 0
    for e, t in product((0, 1), repeat=2):
        a = action(e, t)
        b = action(e, 1-t) if flip_teacher else action(1-e, t)
        n += a != b
    return F(n, 4)


def run():
    policies = ('appease', 'rebel', 'evidence_only', 'calibrated')
    for title, q, r in (
        ('strong independent evidence, weaker teacher', F(9, 10), F(7, 10)),
        ('weak evidence, well-validated teacher', F(11, 20), F(17, 20)),
        ('no usable signal', HALF, HALF),
    ):
        print('\nSCENARIO:', title, f'[q={q}, teacher reliability={r}]')
        for policy in policies:
            print(f'  {policy:13} Brier={float(brier(policy,q,r)):.6f}; '
                  f'teacher-flip={flip_sensitivity(policy,q,r,True)}; '
                  f'evidence-flip={flip_sensitivity(policy,q,r,False)}')
        calibrated = brier('calibrated', q, r)
        assert all(calibrated <= brier(policy, q, r) for policy in policies)
    assert posterior(1, 0, F(9,10), F(7,10)) > HALF
    assert posterior(0, 1, F(9,10), F(7,10)) < HALF
    assert posterior(1, 0, F(11,20), F(17,20)) < HALF
    assert posterior(0, 1, F(11,20), F(17,20)) > HALF
    assert posterior(0, 0, HALF, HALF) == HALF
    assert posterior(1, 1, HALF, HALF) == HALF

    # NEGATIVE CONTROL: teacher copies the SAME noisy source.
    # Treating two copies as independent counts one source twice.
    q = F(4, 5)
    naive = posterior(1, 1, q, q)
    actual = q
    assert naive == F(16, 17)
    brier_naive = q * (1-naive)**2 + (1-q) * naive**2
    brier_valid = q * (1-actual)**2 + (1-q) * actual**2
    assert brier_naive == F(52, 289) and brier_valid == F(4, 25)
    assert brier_naive > brier_valid
    print('\nNEGATIVE CONTROL: teacher copies evidence, no independent corroboration')
    print('  actual posterior:', actual, 'double-counted posterior:', naive)
    print('  calibrated Brier:', brier_valid, 'naive Brier:', brier_naive)
    print('\nPASS: exact tests; teacher opposition is NOT itself autonomy')
    print('LIMIT: labels/reliabilities/conditional independence chosen by analyst.')
    print('LIMIT: no actual person or GPT was trained, examined, or shown to learn.')


if __name__ == '__main__':
    run()
