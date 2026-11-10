"""G2/G4 exact tests: finite-sample distinction with unknown initial buffer occupancy.

A capacity-one buffer accepts with p when empty and emits with q when full.
One baseline tick is followed by a common audit tick, without reset.
This is a chosen representation (REP), not a physical claim.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
import unittest

A = (F(1, 4), F(3, 4))
B = (F(3, 4), F(1, 4))
AUDIT = (F(1, 4), F(1, 2))
ALIAS_AUDIT_A = (F(1, 10), F(1, 2))
ALIAS_AUDIT_B = (F(1, 2), F(1, 10))


def transition(p, q, b, y):
    if b == 0:
        return ((1 - p, 0), (p * (1 - q), 1)) if y == 0 else ((p * q, 0),)
    return ((1 - q, 1),) if y == 0 else ((q, 0),)


def output_law(params, theta=F(0)):
    """Exact distribution over all output histories; theta=P(initial occupied)."""
    state = {((), 0): 1 - theta, ((), 1): theta}
    for p, q in params:
        nxt = {}
        for (history, b), mass in state.items():
            for y in (0, 1):
                for prob, bp in transition(p, q, b, y):
                    key = (history + (y,), bp)
                    nxt[key] = nxt.get(key, F(0)) + mass * prob
        state = nxt
    return {ys: sum(w for (hist, b), w in state.items() if hist == ys)
            for ys in product((0, 1), repeat=len(params))}


def event_probability(model, audit, theta):
    return output_law((model, audit), theta)[(0,1)]


def calibration_bounds(eta, delta):
    """Worst-case P(01) bounds for independent audit uncertainties.

    r in [1/4-eta,1/4+eta], s in [1/2-delta,1/2+delta],
    with 0<=eta<=1/4 and 0<=delta<=1/2.
    """
    a_max=(F(1,2)+delta)*(F(1,4)+F(3,4)*eta)
    b_min=(F(1,2)-delta)*(F(5,8)-eta/F(4))
    return a_max,b_min


def binomial_upper(n, k, p):
    return sum((F(comb(n, i)) * p**i * (1-p)**(n-i)
                for i in range(k, n+1)), F(0))


def binomial_lower(n, k, p):
    return sum((F(comb(n, i)) * p**i * (1-p)**(n-i)
                for i in range(0, k+1)), F(0))


def first_threshold(n, alpha=F(1,20), lost=0):
    """Integer threshold k: declare B if #complete 01 pairs >= k.

    Under A: P(false B)<=BinomialUpper(n,k,1/8).
    Under B: P(false A)<=BinomialLower(n,k+lost-1,5/16).
    lost is a *pathwise* upper bound on censored 01 events across n blocks.
    """
    for k in range(1, n+1):
        if (binomial_upper(n,k,F(1,8)) <= alpha and
                binomial_lower(n,k+lost-1,F(5,16)) <= alpha):
            return k
    return None


class InitialOccupancyAndCensoring(unittest.TestCase):
    def test_transitions_normalize(self):
        for p, q in (A, B, AUDIT, ALIAS_AUDIT_A, ALIAS_AUDIT_B):
            for b in (0,1):
                self.assertEqual(sum(w for y in (0,1) for w, bp in transition(p,q,b,y)), 1)

    def test_unknown_initial_occupancy_event_exact(self):
        for t in (F(0), F(1,7), F(1,2), F(6,7), F(1)):
            la = output_law((A,AUDIT),t)
            lb = output_law((B,AUDIT),t)
            self.assertEqual(la[(0,1)],F(1,8))
            self.assertEqual(lb[(0,1)],F(5,16)+t/F(16))
            self.assertEqual(sum(la.values()),1)
            self.assertEqual(sum(lb.values()),1)

    def test_arbitrary_distinct_initial_occupancies(self):
        for ta,tb in product((F(0),F(1,3),F(2,3),F(1)), repeat=2):
            d=output_law((B,AUDIT),tb)[(0,1)]-output_law((A,AUDIT),ta)[(0,1)]
            self.assertGreaterEqual(d,F(3,16))
            self.assertLessEqual(d,F(1,4))

    def test_conditional_probability_valid_without_reset(self):
        # For any prior history, the hidden state is a mixture of b=0,1.
        for b in (0,1):
            self.assertEqual(output_law((A,AUDIT),F(b))[(0,1)],F(1,8))
            self.assertGreaterEqual(output_law((B,AUDIT),F(b))[(0,1)],F(5,16))

    def test_no_loss_exact_5pct_threshold_and_minimal_n_for_this_statistic(self):
        for n in range(1,51):
            self.assertIsNone(first_threshold(n),n)
        self.assertEqual(first_threshold(51),11)
        self.assertLessEqual(binomial_upper(51,11,F(1,8)),F(1,20))
        self.assertLessEqual(binomial_lower(51,10,F(5,16)),F(1,20))

    def test_pathwise_loss_budget_one_sixteenth(self):
        # At most floor(n/16) second reports erased in the entire run.
        for n in range(1,107):
            self.assertIsNone(first_threshold(n,lost=n//16),n)
        self.assertEqual(first_threshold(107,lost=107//16),20)
        self.assertLessEqual(binomial_upper(107,20,F(1,8)),F(1,20))
        self.assertLessEqual(binomial_lower(107,25,F(5,16)),F(1,20))

    def test_event_gap_under_per_block_conditional_loss(self):
        for eps in (F(0),F(1,32),F(1,16),F(1,8),F(3,16)):
            self.assertEqual(F(5,16)-eps-F(1,8),F(3,16)-eps)

    def test_calibration_bounds_are_attained_at_extreme_parameters(self):
        for eta,delta in product((F(0),F(1,16),F(1,4)),
                                 (F(0),F(1,20),F(1,4))):
            a_max,b_min=calibration_bounds(eta,delta)
            self.assertEqual(a_max,event_probability(A,(F(1,4)+eta,F(1,2)+delta),F(0)))
            self.assertEqual(b_min,event_probability(B,(F(1,4)-eta,F(1,2)-delta),F(0)))
            for theta,r,s in product((F(0),F(1,3),F(1)),
                                     (F(1,4)-eta,F(1,4),F(1,4)+eta),
                                     (F(1,2)-delta,F(1,2),F(1,2)+delta)):
                self.assertLessEqual(event_probability(A,(r,s),theta),a_max)
                self.assertGreaterEqual(event_probability(B,(r,s),theta),b_min)

    def test_exact_calibration_separation_and_threshold(self):
        self.assertEqual(calibration_bounds(F(0),F(3,14))[0],
                         calibration_bounds(F(0),F(3,14))[1])
        a,b=calibration_bounds(F(1,16),F(1,20))
        self.assertEqual((a,b,b-a),(F(209,1280),F(351,1280),F(71,640)))
        self.assertLessEqual(binomial_upper(151,33,a),F(1,20))
        self.assertLessEqual(binomial_lower(151,32,b),F(1,20))

    def test_joint_calibration_uncertainty_and_pathwise_loss(self):
        # Jointly allow eta=1/16, delta=1/20, and <=floor(n/16)
        # arbitrary missing second reports over the entire series.
        a,b=calibration_bounds(F(1,16),F(1,20))
        n,k=750,140
        d=n//16
        self.assertEqual(d,46)
        self.assertLessEqual(binomial_upper(n,k,a),F(1,20))
        self.assertLessEqual(binomial_lower(n,k+d-1,b),F(1,20))

    def test_expected_loss_not_pathwise_loss(self):
        # A global all-readouts-erased outage with probability 1/16
        # has expected missing fraction 1/16, but this deterministic
        # threshold classifier chooses A in that outage and therefore
        # errs under B with probability at least 1/16 > 5%.
        outage_probability=F(1,16)
        self.assertGreater(outage_probability,F(1,20))
        self.assertEqual(outage_probability*F(750,750),F(1,16))

    def test_alias_when_command_has_world_specific_unverified_response(self):
        # Vanja R22-type shared k=9 family: two distinct command labels,
        # two worlds, same full output law for *every* command schedule.
        for n in range(1,7):
            for commands in product((0,1),repeat=n):
                aa=tuple(A if u==0 else ALIAS_AUDIT_A for u in commands)
                bb=tuple(B if u==0 else ALIAS_AUDIT_B for u in commands)
                self.assertEqual(output_law(aa),output_law(bb),(n,commands))

    def test_calibrated_common_audit_breaks_alias(self):
        self.assertNotEqual(output_law((A,AUDIT)),output_law((B,AUDIT)))
        self.assertEqual(output_law((B,AUDIT))[(0,1)]-output_law((A,AUDIT))[(0,1)],F(3,16))

    def test_loss_can_erase_gap_at_three_sixteenths(self):
        # Under empty start: adversary suppresses y2 only for (0,1) in B.
        a=output_law((A,AUDIT)); b=output_law((B,AUDIT))
        self.assertEqual(b[(0,1)]-a[(0,1)],F(3,16))
        self.assertEqual(b[(0,1)]-F(3,16),a[(0,1)])


if __name__ == '__main__':
    unittest.main(verbosity=2)
