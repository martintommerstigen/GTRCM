"""GTRCM Greg contact tests (REP and conditional DER, no hardware commands).

A source measurement has a source-local acquisition identity. Time is used
only to prevent associating a later acquisition with an earlier frame.
This is an isolated model, not a new law for Greg or a production adapter.
"""
from dataclasses import dataclass
from fractions import Fraction
import math
import unittest


@dataclass(frozen=True)
class Sample:
    source: str
    seq: int
    acquired: int
    value: float


class Contact:
    """Fresh target once per acquisition; held context or unavailable separately."""
    def __init__(self):
        self.last = {}
        self.pending = {}

    def ingest(self, sample):
        if not isinstance(sample, Sample) or not math.isfinite(sample.value):
            return False
        old = self.pending.get(sample.source) or self.last.get(sample.source)
        if old and (sample.seq <= old.seq or sample.acquired < old.acquired):
            return False
        self.pending[sample.source] = sample
        return True

    def at(self, boundary, max_age):
        # One latest pending observation per source: if multiple arrivals
        # precede the read, older ones may be lost, never invented.
        fresh = {}
        for key, value in list(self.pending.items()):
            if value.acquired <= boundary:
                if boundary - value.acquired <= max_age:
                    fresh[key] = value
                    self.last[key] = value
                del self.pending[key]
        held = {k: v for k, v in self.last.items()
                if 0 <= boundary-v.acquired <= max_age and k not in fresh}
        return fresh, held


def fixed_gain_update(p, observed, eta):
    return (1 - eta) * p + eta * observed


def expected_self_policy(p, eta):
    """One Bernoulli action drawn from p and taught back to itself."""
    up, down = fixed_gain_update(p, 1, eta), fixed_gain_update(p, 0, eta)
    mean = p * up + (1-p) * down
    var = p * (up-mean)**2 + (1-p) * (down-mean)**2
    heterogeneity = p*up*(1-up) + (1-p)*down*(1-down)
    return mean, var, heterogeneity


class TestContact(unittest.TestCase):
    def test_held_is_context_not_target(self):
        c=Contact(); s=Sample('cpu',1,100,0.7)
        self.assertTrue(c.ingest(s))
        self.assertEqual(c.at(100,100),({'cpu':s},{}))
        for t in range(101,150):
            self.assertFalse(c.ingest(s))
            self.assertEqual(c.at(t,100),({}, {'cpu':s}))

    def test_new_equal_value_is_new_acquisition(self):
        c=Contact(); a=Sample('cpu',1,100,.7); b=Sample('cpu',2,200,.7)
        c.ingest(a); c.at(100,100)
        self.assertTrue(c.ingest(b))
        self.assertEqual(c.at(200,100)[0],{'cpu':b})

    def test_future_not_backfilled(self):
        c=Contact(); a=Sample('gpu',1,90,.3); b=Sample('gpu',2,120,.9)
        c.ingest(a); c.at(90,100); c.ingest(b)
        self.assertEqual(c.at(100,100),({}, {'gpu':a}))
        self.assertEqual(c.at(120,100)[0],{'gpu':b})

    def test_different_source_identities(self):
        c=Contact(); a=Sample('cpu',1,100,.4); b=Sample('gpu',1,100,.4)
        c.ingest(a); c.ingest(b)
        self.assertEqual(len(c.at(100,100)[0]),2)

    def test_out_of_order_nonfinite_and_missing(self):
        c=Contact();a=Sample('cpu',2,200,.5); c.ingest(a); c.at(200,100)
        self.assertFalse(c.ingest(Sample('cpu',1,201,.8)))
        self.assertFalse(c.ingest(Sample('cpu',3,202,float('nan'))))
        self.assertEqual(c.at(301,100),({},{}))
        self.assertEqual(c.last,{'cpu':a})

    def test_repeat_is_not_independent_evidence(self):
        eta=Fraction(1,10); p=Fraction(0)
        once=fixed_gain_update(p,1,eta)
        repeated=p
        for _ in range(50):repeated=fixed_gain_update(repeated,1,eta)
        self.assertEqual(once,eta)
        self.assertEqual(repeated,1-(1-eta)**50)
        self.assertGreater(repeated,Fraction(99,100))

    def test_self_prediction_without_outcome_feedback(self):
        eta=Fraction(1,10)
        for p in (Fraction(1,5),Fraction(1,2),Fraction(9,10)):
            mean,var,heterogeneity=expected_self_policy(p,eta)
            self.assertEqual(mean,p)
            self.assertEqual(var,eta**2*p*(1-p))
            self.assertEqual(heterogeneity,(1-eta**2)*p*(1-p))

    def test_no_finite_step_exact_absorption(self):
        # exact arithmetic: an interior p remains interior at 0<eta<1.
        p=Fraction(1,2); eta=Fraction(1,10)
        for _ in range(100):
            p=fixed_gain_update(p,1,eta)
            self.assertTrue(0<p<1)
        self.assertTrue(fixed_gain_update(p,0,eta)<p)


if __name__ == '__main__':
    unittest.main(verbosity=2)
