#!/usr/bin/env python3
"""Vanja R23: exact witness-calibration/backaction alias controls (REP/DER/NEG).
No physical data or fundamental physics is implied. Standard-library-only tests.
"""
from fractions import Fraction as F
from itertools import product
import unittest

ZERO, ONE = F(0), F(1)
A = (F(1,10), F(1,2))
B = (F(1,2), F(1,10))
S, FF = F(9,10), F(1,10)


def hidden_step(p, q):
    # Empty initial capacity-one store; order: admission, then emission.
    # Keys are (emitted, occupancy_after).
    return {(0,0): ONE-p, (0,1): p*(ONE-q), (1,0): p*q}


def visible_off(p, q):
    d = hidden_step(p,q)
    return {0:d[0,0]+d[0,1], 1:d[1,0]}


def visible_on(p,q,s=S,f=FF):
    d = hidden_step(p,q)
    out = {}
    for (y,b),mass in d.items():
        w1 = s if b else f
        out[y,1] = out.get((y,1),ZERO) + mass*w1
        out[y,0] = out.get((y,0),ZERO) + mass*(ONE-w1)
    return out


def joint_randomized(off,on,s=S,f=FF,assignment=F(2,5)):
    """One randomized independent trial, resetting store to empty before each trial."""
    d={}
    for y,v in visible_off(*off).items(): d[(0,y,None)] = (ONE-assignment)*v
    for (y,w),v in visible_on(*on,s,f).items(): d[(1,y,w)] = assignment*v
    return d


def conditional_occupancy_given_no_emission(p,q):
    d=hidden_step(p,q)
    return d[0,1]/(d[0,0]+d[0,1])


def witness_positive_given_no_emission(p,q,s,f):
    b=conditional_occupancy_given_no_emission(p,q)
    return f+(s-f)*b


def visible_two_witnesses_after_no_emission(p,q,s1,f1,s2,f2):
    """Independent witness channels conditional on b, only read when y=0."""
    h=hidden_step(p,q)
    out={(1,None,None):h[1,0]}
    for w1,w2 in product((0,1),repeat=2):
        mass=ZERO
        for b in (0,1):
            a=s1 if b else f1
            c=s2 if b else f2
            prob1=a if w1 else ONE-a
            prob2=c if w2 else ONE-c
            mass += h[0,b]*prob1*prob2
        out[0,w1,w2]=mass
    return out


def tv(d,e):
    return sum((abs(d.get(k,ZERO)-e.get(k,ZERO)) for k in set(d)|set(e)),ZERO)/2


def robust_lower_bound(d, nominal_contrast, delta, eps_a, eps_b):
    """Assumes independent bounds on natural-mode calibration and ON/OFF backaction."""
    assert nominal_contrast != 0
    return max(ZERO,(d-2*delta)/abs(nominal_contrast)-eps_a-eps_b)


class R23Tests(unittest.TestCase):
    def test_one_step_normalized(self):
        for p,q in (A,B): self.assertEqual(sum(hidden_step(p,q).values()),ONE)
    def test_baseline_output_alias(self):
        self.assertEqual(visible_off(*A),visible_off(*B))
        self.assertEqual(visible_off(*A)[1],F(1,20))
    def test_baseline_occupancy_separated(self):
        self.assertEqual(hidden_step(*A)[0,1],F(1,20))
        self.assertEqual(hidden_step(*B)[0,1],F(9,20))
        self.assertEqual(conditional_occupancy_given_no_emission(A[0],A[1]),F(1,19))
        self.assertEqual(conditional_occupancy_given_no_emission(B[0],B[1]),F(9,19))
    def test_genuine_noninvasive_witness_splits(self):
        self.assertEqual(tv(visible_on(*A),visible_on(*B)),F(8,25))
    def test_activation_backaction_can_mask(self):
        # A unchanged; B activation changes admission/release, while y remains unchanged.
        self.assertEqual(visible_off(*B),visible_off(*A))
        self.assertEqual(visible_on(*A),visible_on(*A))
        self.assertEqual(joint_randomized(A,A),joint_randomized(B,A))
        self.assertEqual(hidden_step(*B)[0,1]-hidden_step(*A)[0,1],F(2,5))
    def test_alias_at_many_randomization_probabilities(self):
        for t in (ZERO,F(1,11),F(1,2),F(9,10),ONE):
            self.assertEqual(joint_randomized(A,A,assignment=t),joint_randomized(B,A,assignment=t))
    def test_repeated_trials_do_not_help_with_reset(self):
        # Equal single-trial laws imply equal product laws for any finite n.
        x=joint_randomized(A,A); y=joint_randomized(B,A)
        for n in (1,2,3):
            for path in product(x.keys(),repeat=n):
                a=b=ONE
                for event in path: a*=x[event]; b*=y[event]
                self.assertEqual(a,b)
    def test_calibration_transport_alias(self):
        # Forced occupancy calibration: both devices respond s=.9,f=.1.
        # Natural B hidden-mode response differs (no dynamical backaction).
        s_b=F(17,90)
        self.assertGreater(s_b,FF)
        self.assertEqual(visible_on(*A,S,FF),visible_on(*B,s_b,FF))
        self.assertEqual(joint_randomized(A,A),joint_randomized(B,B,s_b,FF))
        self.assertNotEqual(visible_on(*B,S,FF),visible_on(*A,S,FF))
    def test_forced_calibration_not_natural_calibration(self):
        forced_A=(FF,S); forced_B=(FF,S)
        natural_A=(FF,S); natural_B=(FF,F(17,90))
        self.assertEqual(forced_A,forced_B)
        self.assertNotEqual(natural_A,natural_B)
    def test_natural_mode_response_exact(self):
        self.assertEqual(visible_on(*A)[0,1],F(27,200))
        self.assertEqual(visible_on(*B,F(17,90),FF)[0,1],F(27,200))
        self.assertEqual(visible_on(*A)[1,1],F(1,200))
    def test_robust_bound_sharp_with_no_errors(self):
        d=abs(witness_positive_given_no_emission(*A,S,FF)-witness_positive_given_no_emission(*B,S,FF))
        self.assertEqual(d,F(32,95))
        self.assertEqual(robust_lower_bound(d,S-FF,ZERO,ZERO,ZERO),F(8,19))
    def test_robust_bound_positive_with_external_guarantees(self):
        d=F(32,95)
        lower=robust_lower_bound(d,S-FF,F(1,100),F(1,20),F(1,20))
        self.assertEqual(lower,F(45,152))
    def test_robust_bound_zero_when_guarantees_weak(self):
        self.assertEqual(robust_lower_bound(ZERO,S-FF,ZERO,ZERO,F(8,19)),ZERO)
    def test_bound_exhaustive_rational_grid(self):
        # For any two physical worlds, natural-mode calibration errors <=delta
        # and backaction shifts <=eps_i, the bound cannot exceed true baseline split.
        vals=[F(i,4) for i in range(5)]
        delta=F(1,10); eps=F(1,4)
        for a0,b0 in product(vals,repeat=2):
            for a1,b1 in product(vals,repeat=2):
                if abs(a1-a0)>eps or abs(b1-b0)>eps: continue
                for ea,eb in product((-delta,delta),repeat=2):
                    # Equal deviations for f and s are an allowed subset of bounded calibration error.
                    wa=FF+(S-FF)*a1+ea
                    wb=FF+(S-FF)*b1+eb
                    d=abs(wa-wb)
                    lower=robust_lower_bound(d,S-FF,delta,eps,eps)
                    self.assertLessEqual(lower,abs(a0-b0))
    def test_bound_with_independent_sensor_errors(self):
        vals=[F(i,4) for i in range(5)]
        delta=F(1,10)
        for a,b in product(vals,repeat=2):
            for es_a,ef_a,es_b,ef_b in product((-delta,delta),repeat=4):
                sa,fa=S+es_a,FF+ef_a
                sb,fb=S+es_b,FF+ef_b
                wa=fa+(sa-fa)*a
                wb=fb+(sb-fb)*b
                bound=robust_lower_bound(abs(wa-wb),S-FF,delta,ZERO,ZERO)
                self.assertLessEqual(bound,abs(a-b))
    def test_two_conditionally_independent_witnesses_still_alias(self):
        # Forced calibration of BOTH channels: f=3/10, s=3/5 in both worlds.
        # Natural B has a hidden regime-dependent transfer of that calibration.
        f0,s0=F(3,10),F(3,5)
        d1,d2=F(3,10),F(3,50)
        m=F(6,19)
        pB=F(9,19)
        f1=m-pB*d1
        f2=m-pB*d2
        s1=f1+d1
        s2=f2+d2
        self.assertEqual((f1,s1,f2,s2),(F(33,190),F(9,19),F(273,950),F(33,95)))
        self.assertTrue(all(ZERO<z<ONE for z in (f1,s1,f2,s2)))
        self.assertGreater(s1,f1)
        self.assertGreater(s2,f2)
        x=visible_two_witnesses_after_no_emission(*A,s0,f0,s0,f0)
        y=visible_two_witnesses_after_no_emission(*B,s1,f1,s2,f2)
        self.assertEqual(x,y)
        self.assertEqual(sum(x.values()),ONE)
        self.assertNotEqual(visible_two_witnesses_after_no_emission(*B,s0,f0,s0,f0),x)

    def test_third_genuinely_fixed_witness_splits_this_pair(self):
        # A *new* channel with truly invariant s/f would distinguish conditional
        # occupancy in this example. This is NOT proof that a third channel always does.
        f0,s0=F(3,10),F(3,5)
        pa=conditional_occupancy_given_no_emission(*A)
        pb=conditional_occupancy_given_no_emission(*B)
        self.assertEqual(abs((f0+(s0-f0)*pa)-(f0+(s0-f0)*pb)),F(12,95))

    def test_contrast_zero_cannot_infer(self):
        for p,q in (A,B):
            self.assertEqual(witness_positive_given_no_emission(p,q,F(1,2),F(1,2)),F(1,2))
    def test_no_backaction_is_not_no_visible_change(self):
        self.assertNotEqual(hidden_step(*B),hidden_step(*A))
        self.assertEqual(visible_off(*B),visible_off(*A))
    def test_missing_external_bound_is_not_empirical_test(self):
        self.assertEqual(tv(joint_randomized(A,A),joint_randomized(B,A)),ZERO)
        self.assertEqual(tv(joint_randomized(A,A),joint_randomized(B,B,F(17,90),FF)),ZERO)

if __name__ == '__main__':
    unittest.main(verbosity=2)
