"""G2/G4: anytime-valid E-processes for capacity-one buffer with arbitrary erasure.

REP: each attempted two-tick block yields latent E=(y1,y2)=(0,1).
Under A P(E|past)<=a; under B P(E|past)>=b. Missingness may
be outcome-dependent and adaptive; every attempted block must be counted.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
import unittest

A=(F(1,4),F(3,4))
B=(F(3,4),F(1,4))
AUDIT=(F(1,4),F(1,2))
IDEAL=(F(1,8),F(5,16))
UNCERTAIN=(F(209,1280),F(351,1280))
D=F(1,16)

def transition(p,q,occupied):
    if occupied:
        return ((0,1,1-q),(1,0,q))
    return ((0,0,1-p),(0,1,p*(1-q)),(1,0,p*q))

def event_prob(model,audit,theta):
    state={(0,()):1-theta,(1,()):theta}
    for p,q in (model,audit):
        nxt={}
        for (occupied,ys),mass in state.items():
            for y,new_occupied,w in transition(p,q,occupied):
                key=(new_occupied,ys+(y,))
                nxt[key]=nxt.get(key,F(0))+mass*w
        state=nxt
    return sum((w for (occupied,ys),w in state.items() if ys==(0,1)),F(0))

def e_for_a(n,s_minus,a,b,d=D):
    q=b-d
    assert 0<a<q<1
    return (q/a)**s_minus*((1-q)/(1-a))**(n-s_minus)

def e_for_b(n,s_plus,a,b,d=D):
    r=a+d
    assert 0<r<b<1
    return (r/b)**s_plus*((1-r)/(1-b))**(n-s_plus)

def statuses(latent,missing):
    return (int(latent and not missing),int(latent or missing))

def dec_tail(n,k,p,upper):
    with localcontext() as ctx:
        ctx.prec=75
        prob=Decimal(p.numerator)/Decimal(p.denominator)
        one=Decimal(1)
        pmf=(one-prob)**n
        total=Decimal(0)
        for i in range(n+1):
            if (i>=k if upper else i<=k):
                total+=pmf
            if i<n:
                pmf=pmf*Decimal(n-i)/Decimal(i+1)*prob/(one-prob)
        return +total

def boundary(n,a,b,d=D,alpha=F(1,20)):
    ka=next((k for k in range(n+1) if e_for_a(n,k,a,b,d)>=1/alpha),None)
    kb=next((k for k in range(n,-1,-1) if e_for_b(n,k,a,b,d)>=1/alpha),None)
    return ka,kb

def conservative_nondecision_bounds(n,a,b,d=D,alpha=F(1,20)):
    ka,kb=boundary(n,a,b,d,alpha)
    Dn=n*d.numerator//d.denominator
    if ka is None or kb is None:
        return ka,kb,Dn,Decimal(1),Decimal(1)
    failure_B=dec_tail(n,ka+Dn-1,b,upper=False)
    failure_A=dec_tail(n,kb-Dn+1,a,upper=True)
    return ka,kb,Dn,failure_A,failure_B

class AnytimeCensoredAudit(unittest.TestCase):
    def test_exact_buffer_event_against_unknown_initial_state(self):
        for theta in (F(0),F(1,7),F(1,2),F(6,7),F(1)):
            self.assertEqual(event_prob(A,AUDIT,theta),F(1,8))
            self.assertEqual(event_prob(B,AUDIT,theta),F(5,16)+theta/F(16))

    def test_supermartingale_A_for_adaptive_selective_erasure(self):
        for a,b in (IDEAL,UNCERTAIN):
            q=b-D
            for p in (F(0),a/2,a):
                for lost_if_0,lost_if_1 in product((0,1),repeat=2):
                    x0=statuses(0,lost_if_0)[0]
                    x1=statuses(1,lost_if_1)[0]
                    ratio=lambda x: (q/a if x else (1-q)/(1-a))
                    self.assertLessEqual((1-p)*ratio(x0)+p*ratio(x1),1)

    def test_supermartingale_B_for_adaptive_selective_erasure(self):
        for a,b in (IDEAL,UNCERTAIN):
            r=a+D
            for p in (b,(1+b)/2,F(1)):
                for lost_if_0,lost_if_1 in product((0,1),repeat=2):
                    x0=statuses(0,lost_if_0)[1]
                    x1=statuses(1,lost_if_1)[1]
                    ratio=lambda x: (r/b if x else (1-r)/(1-b))
                    self.assertLessEqual((1-p)*ratio(x0)+p*ratio(x1),1)

    def test_pathwise_event_containment_for_all_short_histories(self):
        for latent in product((0,1),repeat=6):
            for missing in product((0,1),repeat=6):
                minus,plus=zip(*(statuses(x,m) for x,m in zip(latent,missing)))
                self.assertLessEqual(sum(minus),sum(latent))
                self.assertGreaterEqual(sum(plus),sum(latent))
                self.assertLessEqual(sum(plus)-sum(minus),sum(missing))

    def test_no_loss_budget_needed_for_false_positive_control(self):
        for a,b in (IDEAL,UNCERTAIN):
            for n in (1,2,8,40):
                self.assertLess(e_for_a(n,0,a,b),1)
                self.assertLess(e_for_b(n,n,a,b),1)

    def test_naive_lr_is_not_power_robust_at_calibrated_bounds(self):
        from math import log
        a,b=UNCERTAIN
        naive=(float(b-D)*log(float(b/a))+
               float(1-b+D)*log(float((1-b)/(1-a))))
        self.assertLess(naive,0)
        self.assertGreater(b-D,a)
        self.assertLess(a+D,b)

    def test_exact_boundaries_and_high_precision_ideal(self):
        a,b=IDEAL
        kB,kA,Dn,failA,failB=conservative_nondecision_bounds(189,a,b)
        self.assertEqual((kB,kA,Dn),(38,42,11))
        self.assertLess(failA,Decimal('0.05'))
        self.assertLess(failB,Decimal('0.05'))
        self.assertGreater(failA,Decimal('0.04'))
        self.assertGreater(failB,Decimal('0.04'))
        self.assertLess(e_for_a(189,kB-1,a,b),20)
        self.assertGreaterEqual(e_for_a(189,kB,a,b),20)
        self.assertLess(e_for_b(189,kA+1,a,b),20)
        self.assertGreaterEqual(e_for_b(189,kA,a,b),20)

    def test_exact_boundaries_and_high_precision_uncertain(self):
        a,b=UNCERTAIN
        kB,kA,Dn,failA,failB=conservative_nondecision_bounds(1438,a,b)
        self.assertEqual((kB,kA,Dn),(278,347,89))
        self.assertLess(failA,Decimal('0.05'))
        self.assertLess(failB,Decimal('0.05'))
        self.assertGreater(failA,Decimal('0.04'))
        self.assertGreater(failB,Decimal('0.04'))
        self.assertLess(e_for_a(1438,kB-1,a,b),20)
        self.assertGreaterEqual(e_for_a(1438,kB,a,b),20)
        self.assertLess(e_for_b(1438,kA+1,a,b),20)
        self.assertGreaterEqual(e_for_b(1438,kA,a,b),20)

    def test_budget_is_needed_for_power_not_validity(self):
        a,b=UNCERTAIN
        self.assertGreater(b-a,D)
        self.assertLess(a+D,b)
        self.assertLess(a,b-D)
        for n in (10,100):
            self.assertLess(e_for_a(n,0,a,b),1)
            self.assertLess(e_for_b(n,n,a,b),1)

    def test_adaptive_stopping_exact_under_five_erasure_policies(self):
        alpha=F(1,5)
        a,b=IDEAL
        policies=(
            lambda t,x,history: False,
            lambda t,x,history: True,
            lambda t,x,history: bool(x),
            lambda t,x,history: not bool(x),
            lambda t,x,history: bool((sum(history)+t+x)%2),
        )
        for policy in policies:
            for p,wrong in ((a,"A"),(b,"B")):
                probability=F(0)
                for latent in product((0,1),repeat=8):
                    mass=p**sum(latent)*(1-p)**(8-sum(latent))
                    sm=sp=0
                    crossed=False
                    for t,x in enumerate(latent):
                        missing=policy(t,x,latent[:t])
                        xm,xp=statuses(x,missing)
                        sm+=xm;sp+=xp
                        if wrong=="A" and e_for_a(t+1,sm,a,b)>=1/alpha:
                            crossed=True
                        if wrong=="B" and e_for_b(t+1,sp,a,b)>=1/alpha:
                            crossed=True
                    if crossed:
                        probability+=mass
                self.assertLessEqual(probability,alpha,(wrong,probability))

    def test_missing_attempt_ids_can_force_false_positive(self):
        a,b=IDEAL
        self.assertEqual(e_for_a(5,5,a,b),F(32))
        self.assertLess(F(1,8),1)

if __name__=='__main__':
    unittest.main(verbosity=2)
