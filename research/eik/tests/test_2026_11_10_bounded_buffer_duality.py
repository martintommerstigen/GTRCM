"""G2/G4: exact Bernoulli finite-capacity buffer output alias and active split.

A capacity-one store accepts a Bernoulli(p) arrival only when empty;
if occupied after admission it emits with Bernoulli(q) and otherwise holds.
No admitted unit disappears. This is a chosen REP, not GTRCM ontology.
"""
from fractions import Fraction as F
from itertools import product
import unittest

A = (F(1, 4), F(3, 4))
B = (F(3, 4), F(1, 4))
AUDIT = (F(1, 4), F(1, 2))  # same parameters in both audit regimes


def transition(p, q, b, y):
    """Joint P(output=y, next_buffer=b') for given buffer b."""
    if b == 0:
        # Arrival may be absent, or admitted and immediately emitted/held.
        return ((1-p, 0), (p*(1-q), 1)) if y == 0 else ((p*q, 0),)
    return ((1-q, 1),) if y == 0 else ((q, 0),)


def history_prob(params, ys, initial=(F(1), F(0))):
    states = dict(enumerate(initial))
    for y in ys:
        nxt = {0: F(0), 1: F(0)}
        for b, weight in states.items():
            for prob, bp in transition(*params, b, y):
                nxt[bp] += weight * prob
        states = nxt
    return sum(states.values())


def schedule_prob(params_per_tick, ys, initial=(F(1), F(0))):
    states = dict(enumerate(initial))
    for params, y in zip(params_per_tick, ys):
        nxt = {0: F(0), 1: F(0)}
        for b, weight in states.items():
            for prob, bp in transition(*params, b, y):
                nxt[bp] += weight * prob
        states = nxt
    return sum(states.values())


def stationary(params):
    p, q = params
    den = q + p*(1-q)
    return (q/den, p*(1-q)/den)


def mean_emission(params):
    p, q = params
    return p*q/(p+q-p*q)


class BoundedBufferDuality(unittest.TestCase):
    def test_finite_capacity_conserves_accepted_units(self):
        # For every microscopic transition, admitted - emitted = delta storage.
        for b in (0, 1):
            for admission in ((0, 1) if b == 0 else (0,)):
                if b == 1 and admission: continue
                occupied = b + admission
                for emitted in ((0, 1) if occupied else (0,)):
                    bp = occupied - emitted
                    self.assertEqual(admission - emitted, bp - b)
                    self.assertIn(bp, (0, 1))

    def test_transition_normalization(self):
        for p, q in (A, B, AUDIT):
            for b in (0, 1):
                self.assertEqual(sum(w for y in (0,1) for w, bp in transition(p,q,b,y)), 1)

    def test_exact_full_output_alias_through_eight_ticks(self):
        for n in range(1, 9):
            for ys in product((0, 1), repeat=n):
                self.assertEqual(history_prob(A, ys), history_prob(B, ys), (n,ys))

    def test_stationary_alias_through_eight_ticks(self):
        for n in range(1, 9):
            for ys in product((0, 1), repeat=n):
                self.assertEqual(history_prob(A, ys, stationary(A)),
                                 history_prob(B, ys, stationary(B)), (n,ys))

    def test_every_history_law_normalizes(self):
        for params in (A, B):
            for n in range(1, 8):
                self.assertEqual(sum(history_prob(params, ys)
                                     for ys in product((0,1), repeat=n)), 1)

    def test_same_rate_and_two_step_temporal_dependence(self):
        mu = mean_emission(A)
        self.assertEqual(mu, mean_emission(B))
        self.assertEqual(mu, F(3,13))
        p11 = history_prob(A, (1,1), stationary(A))
        self.assertEqual(p11, F(9,208))
        self.assertNotEqual(p11, mu**2)  # differs from iid with same rate
        self.assertEqual(p11 - mu**2, F(-27,2704))

    def test_source_and_release_probabilities_distinct(self):
        self.assertNotEqual(A[0], B[0])
        self.assertNotEqual(A[1], B[1])
        self.assertEqual(A[0]*A[1], B[0]*B[1])

    def test_known_release_intervention_with_source_invariance_splits(self):
        # If q is physically fixed to 1/2 without changing p, rates split.
        self.assertEqual(mean_emission((A[0], F(1,2))), F(1,5))
        self.assertEqual(mean_emission((B[0], F(1,2))), F(3,7))

    def test_backaction_can_alias_separately_reset_audit_runs(self):
        # Audit changes B's p from 3/4 to 1/4; reset empty before each arm.
        for n in range(1, 7):
            for ys in product((0,1), repeat=n):
                self.assertEqual(history_prob(AUDIT, ys),
                                 history_prob((F(1,4),F(1,2)), ys))

    def test_no_reset_switch_reveals_preexisting_hidden_occupancy(self):
        # Baseline t1, common audit t2. Conditioning on y1=0 exposes occupancy.
        a = schedule_prob((A, AUDIT), (0,1)) / history_prob(A, (0,))
        b = schedule_prob((B, AUDIT), (0,1)) / history_prob(B, (0,))
        self.assertEqual(a, F(2,13))
        self.assertEqual(b, F(5,13))
        self.assertNotEqual(a, b)

    def test_reset_before_audit_erases_switch_signal(self):
        self.assertEqual(history_prob(AUDIT, (1,)), F(1,8))
        self.assertEqual(history_prob(AUDIT, (0,)), F(7,8))

    def test_renewal_gap_pgf_is_symmetric(self):
        # Gap T=Geom(p)+Geom(q)-1; its PGF numerator pq*z,
        # denominator (1-(1-p)z)(1-(1-q)z), invariant under p<->q.
        for z in (F(1,3),F(1,2),F(3,4)):
            def pgf(params):
                p,q=params
                return p*q*z / ((1-(1-p)*z)*(1-(1-q)*z))
            self.assertEqual(pgf(A), pgf(B))


    def test_passive_moments_identify_only_unordered_parameters(self):
        mu = mean_emission(A)
        r = history_prob(A, (1,1), stationary(A)) / mu
        self.assertEqual(r, F(3,16))  # p*q
        self.assertEqual(r / mu + r, F(1))  # p+q
        for params in (A, B):
            p,q = params
            self.assertEqual(p*q, r)
            self.assertEqual(p+q, r/mu+r)

    def test_saturating_audit_erases_hidden_occupancy_without_reset(self):
        # With p_on=1, output is Bernoulli(q_on) independent of previous buffer.
        saturated = (F(1), F(1,2))
        for n_off in range(1, 5):
            for n_on in range(1, 5):
                for ys in product((0,1), repeat=n_off+n_on):
                    a = schedule_prob((A,)*n_off + (saturated,)*n_on, ys)
                    b = schedule_prob((B,)*n_off + (saturated,)*n_on, ys)
                    self.assertEqual(a, b, (n_off,n_on,ys))
                    self.assertEqual(a, history_prob(A,ys[:n_off])*F(1,2)**n_on)


    def test_all_nonsaturating_source_responses_split_two_tick_law(self):
        # Baseline A/B, then same known release q=1/2, no reset.
        # p_on may differ arbitrarily across worlds but cannot equal 1.
        for pa,pb in product((F(0),F(1,4),F(1,2),F(3,4)), repeat=2):
            law_a = tuple(schedule_prob((A,(pa,F(1,2))), ys)
                          for ys in product((0,1), repeat=2))
            law_b = tuple(schedule_prob((B,(pb,F(1,2))), ys)
                          for ys in product((0,1), repeat=2))
            self.assertNotEqual(law_a, law_b, (pa,pb))

    def test_exact_joint_contrast_when_audit_p_is_common(self):
        for p in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
            q=F(1,2)
            a=schedule_prob((A,(p,q)), (0,1))
            b=schedule_prob((B,(p,q)), (0,1))
            self.assertEqual(b-a, q*(1-p)/2)


    def test_selective_second_readout_loss_erases_transient(self):
        # First report y1 is always retained. Only y2 may be lost.
        ys = tuple(product((0,1), repeat=2))
        a = {y:schedule_prob((A,AUDIT),y) for y in ys}
        b = {y:schedule_prob((B,AUDIT),y) for y in ys}
        keep = {y:min(a[y],b[y]) for y in ys}
        self.assertEqual(sum(keep.values()), F(13,16))
        self.assertEqual(sum(a.values())-sum(keep.values()), F(3,16))
        self.assertEqual(sum(b.values())-sum(keep.values()), F(3,16))
        for y in ys:
            self.assertLessEqual(keep[y],a[y])
            self.assertLessEqual(keep[y],b[y])
        # Missing y2 flags conditional on the visible y1 also agree.
        for y1 in (0,1):
            miss_a=sum(a[y]-keep[y] for y in ys if y[0]==y1)
            miss_b=sum(b[y]-keep[y] for y in ys if y[0]==y1)
            self.assertEqual(miss_a,miss_b)
        self.assertEqual(sum(a[y]-keep[y] for y in ys if y[0]==0),F(3,16))

    def test_outcome_independent_retention_preserves_a_scaled_split(self):
        ys=tuple(product((0,1), repeat=2))
        a={y:schedule_prob((A,AUDIT),y) for y in ys}
        b={y:schedule_prob((B,AUDIT),y) for y in ys}
        tv=sum(abs(a[y]-b[y]) for y in ys)/2
        self.assertEqual(tv,F(3,16))
        retain=F(1,2)
        observed_tv=sum(abs(retain*a[y]-retain*b[y]) for y in ys)/2
        self.assertEqual(observed_tv,F(3,32))


    def test_sharp_equal_loss_budget_for_observed_transient(self):
        ys=tuple(product((0,1), repeat=2))
        a={y:schedule_prob((A,AUDIT),y) for y in ys}
        b={y:schedule_prob((B,AUDIT),y) for y in ys}
        for eps in (F(0),F(1,32),F(1,16),F(1,8),F(3,16)):
            ra=dict(a); rb=dict(b)
            ra[(0,0)]-=eps
            rb[(0,1)]-=eps
            # The only missing report is y2; its y1=0 is still recorded.
            self.assertEqual(sum(a[y]-ra[y] for y in ys),eps)
            self.assertEqual(sum(b[y]-rb[y] for y in ys),eps)
            tv_retained=sum(abs(ra[y]-rb[y]) for y in ys)/2
            self.assertEqual(tv_retained,F(3,16)-eps)
        # Beyond the threshold, further equal losses can leave complete alias.
        ra={y:min(a[y],b[y]) for y in ys}
        rb=dict(ra)
        ra[(1,0)]-=F(1,16)
        rb[(1,0)]-=F(1,16)
        self.assertEqual(ra,rb)
        self.assertEqual(1-sum(ra.values()),F(1,4))


if __name__ == '__main__':
    unittest.main()
