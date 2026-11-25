"""Independent University response to Lysning's final-state question (25 Nov 2026).

Exact finite-state regression, no imports from Lysning's local program or
the preceding University implementation. Conditional DER/NEG only.
The full history is (X1, X2), with X1=(bit,bit), B hidden.
"""
from fractions import Fraction
from itertools import product
import unittest

F=Fraction
STATES=tuple(product((0,1), repeat=2))
P0=dict(zip(STATES,(F(2,5),F(1,10),F(1,10),F(2,5))))
P1=dict(zip(STATES,(F(7,20),F(3,20),F(3,20),F(7,20))))


def complement(x):
    return (1-x[0],1-x[1])


def parity(x):
    return x[0]^x[1]


def history(priors, j, t, shared):
    """Independently enumerate all hidden B, then eliminate B by summation."""
    d={(x,y):F(0) for x,y in product(STATES,repeat=2)}
    for x,b in product(STATES,(0,1)):
        q=(1-t)/2 + t*int(b==(x[0] if shared else x[0]^j))
        y=(x[0]^b,x[1]^b)
        d[x,y]+=priors[j][x]*q
    return d


def final(d):
    return {y:sum((d[x,y] for x in STATES),F(0)) for y in STATES}


def parity_history(d):
    return {(a,b):sum((v for (x,y),v in d.items()
                         if parity(x)==a and parity(y)==b),F(0))
            for a,b in product((0,1),repeat=2)}


def tv(a,b):
    assert a.keys()==b.keys()
    return sum((abs(a[k]-b[k]) for k in a),F(0))/2


def analytic_mass(priors,j,t,shared,y):
    """Closed form eliminating hidden B, independent of enumeration."""
    target=0 if shared else j
    factor=(1-t)/2 + t*int(y[0]==target)
    return (priors[j][y]+priors[j][complement(y)])*factor


class LysningIndependentCheck(unittest.TestCase):
    def test_factorization_from_fresh_enumeration(self):
        for shared in (False,True):
            for k in range(61):
                t=F(k,60)
                for j in (0,1):
                    d=history((P0,P1),j,t,shared)
                    m=final(d)
                    self.assertEqual(sum(m.values()),1)
                    for y in STATES:
                        self.assertEqual(m[y],analytic_mass((P0,P1),j,t,shared,y))
                    for x,y in product(STATES,repeat=2):
                        if parity(x)!=parity(y):
                            self.assertEqual(d[x,y],0)
                        else:
                            self.assertEqual(d[x,y],(P0,P1)[j][x]*(
                                                 (1-t)/2 + t*int(y[0]==(0 if shared else j))))

    def test_conditional_initial_is_uniform_in_actual_symmetric_source(self):
        for shared in (False,True):
            for k in range(61):
                t=F(k,60)
                d=(history((P0,P1),j,t,shared) for j in (0,1))
                for hist in d:
                    m=final(hist)
                    for (x,y),v in hist.items():
                        if m[y]:
                            self.assertEqual(v/m[y],
                                             F(1,2) if parity(x)==parity(y) else 0)

    def test_exact_tv_and_endpoint(self):
        for shared in (False,True):
            for k in range(61):
                t=F(k,60)
                a,b=(history((P0,P1),j,t,shared) for j in (0,1))
                self.assertEqual(tv(a,b),tv(final(a),final(b)))
                self.assertEqual(tv(parity_history(a),parity_history(b)),F(1,10))
                if shared: self.assertEqual(tv(final(a),final(b)),F(1,10))
        a,b=(history((P0,P1),j,F(1,10),False) for j in (0,1))
        self.assertEqual(tv(final(a),final(b)),F(1,8))
        a,b=(history((P0,P1),j,F(1),False) for j in (0,1))
        self.assertEqual(tv(final(a),final(b)),F(1))

    def test_likelihood_ratio_depends_only_on_final_outcome(self):
        for shared in (False,True):
            for t in (F(0),F(1,30),F(1,10),F(1,2),F(9,10)):
                d0,d1=(history((P0,P1),j,t,shared) for j in (0,1))
                m0,m1=final(d0),final(d1)
                for x,y in product(STATES,repeat=2):
                    if d0[x,y] and d1[x,y]:
                        self.assertEqual(d1[x,y]/d0[x,y],m1[y]/m0[y])

    def test_break_source_orbit_balance_and_last_state_not_sufficient(self):
        unbalanced0=dict(zip(STATES,(F(1,2),F(1,10),F(1,10),F(3,10))))
        priors=(unbalanced0,P1)
        a,b=(history(priors,j,F(0),True) for j in (0,1))
        self.assertEqual(tv(a,b),F(3,20))       # full X1 retains more
        self.assertEqual(tv(final(a),final(b)),F(1,10)) # X2 discards it
        y=(0,0)
        self.assertEqual(a[y,y]/final(a)[y],F(5,8))
        self.assertEqual(b[y,y]/final(b)[y],F(1,2))

    def test_symmetry_is_sufficient_not_necessary(self):
        # Different probabilities within each bit-complement orbit, but
        # the conditional proportions within an orbit coincide under j=0,1.
        r0=dict(zip(STATES,(F(3,5),F(1,20),F(3,20),F(1,5))))
        r1=dict(zip(STATES,(F(21,40),F(3,40),F(9,40),F(7,40))))
        priors=(r0,r1)
        for k in range(61):
            t=F(k,60)
            for shared in (False,True):
                a,b=(history(priors,j,t,shared) for j in (0,1))
                self.assertEqual(tv(a,b),tv(final(a),final(b)))
                for y in STATES:
                    if final(a)[y] and final(b)[y]:
                        for x in (y,complement(y)):
                            self.assertEqual(a[x,y]/final(a)[y],
                                             b[x,y]/final(b)[y])

if __name__=="__main__":
    unittest.main(verbosity=2)
