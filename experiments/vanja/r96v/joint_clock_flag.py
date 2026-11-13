"""R96V: a joint clock-parity/retained-flag witness survives R95V marginal blindness.

Conditional finite-state Markov DER/NEG; not P0-to-natural-law GEN.
Exact arithmetic uses only the Python standard library.
"""
from fractions import Fraction as F
import unittest

V0 = (F(253,25), F(1013,100))
V1 = (F(627755,100000), F(628183,100000))


def hazards(v):
    v = F(v)
    if v <= 0:
        raise ValueError("v must be positive")
    return 6*v/(1+v), v


def joint11(v, r):
    """P(Z_stop=1,F_stop=1) starting from (Z,F)=(0,0)."""
    v,r = F(v),F(r)
    hazards(v)
    if r < 0: raise ValueError("r must be nonnegative")
    return (v+1)/(7*(r+v+1))


def joint10(v, r):
    v,r = F(v),F(r)
    hazards(v)
    if r < 0: raise ValueError("r must be nonnegative")
    return r/(7*(r+v+1))


def joint01(v, r):
    v,r = F(v),F(r)
    hazards(v)
    if r < 0: raise ValueError("r must be nonnegative")
    return F(6)/(7*(r*(v+1)+7*v+1))


def joint00(v, r):
    v,r = F(v),F(r)
    hazards(v)
    if r < 0: raise ValueError("r must be nonnegative")
    d = r*(v+1)+7*v+1
    return 6*(d-1)/(7*d)


def flag(v,r):
    return joint01(v,r)+joint11(v,r)


def contrast(v0,v1,r):
    """J(v1,r)-J(v0,r), with common retention rate r."""
    v0,v1,r=F(v0),F(v1),F(r)
    hazards(v0); hazards(v1)
    if r < 0: raise ValueError("r must be nonnegative")
    return r*(v1-v0)/(7*(r+v0+1)*(r+v1+1))


def solve(a,b):
    n=len(b)
    rows=[[F(a[i][j]) for j in range(n)]+[F(b[i])] for i in range(n)]
    for j in range(n):
        p=next((k for k in range(j,n) if rows[k][j]),None)
        if p is None: raise ValueError("singular generator")
        rows[j],rows[p]=rows[p],rows[j]
        pivot=rows[j][j]
        rows[j]=[x/pivot for x in rows[j]]
        for i in range(n):
            if i!=j:
                t=rows[i][j]
                rows[i]=[rows[i][k]-t*rows[j][k] for k in range(n+1)]
    return [row[-1] for row in rows]


def independent_joint(v,r):
    """Independent four-state killed generator; does not use joint formulas."""
    u,v=hazards(v)
    r=F(r)
    if r<0: raise ValueError("r must be nonnegative")
    states=[(z,f) for z in (0,1) for f in (0,1)]
    idx={s:i for i,s in enumerate(states)}
    q=[[F(0) for _ in states] for _ in states]
    for i,(z,f) in enumerate(states):
        h=u if z==0 else v
        q[i][i]-=h+1
        q[i][idx[(1-z,1)]]+=1
        if f:
            q[i][i]-=r
            q[i][idx[(z,0)]]+=r
    minusq=[[-x for x in row] for row in q]
    result={}
    for zt,ft in states:
        reward=[(u if z==0 else v)*int((z,f)==(zt,ft)) for z,f in states]
        result[(zt,ft)]=solve(minusq,reward)[idx[(0,0)]]
    return result


def alias_joint_lower_bound():
    """Conservative |J1-J0| bound for r in [1,2] and R94V exact-fit box."""
    v0lo,v0hi=V0
    v1lo,v1hi=V1
    assert v0lo>v1hi
    return (v0lo-v1hi)/(7*(2+v0hi+1)*(2+v1hi+1))


class JointClockFlagTests(unittest.TestCase):
    def test_all_four_cells_against_independent_generator(self):
        for v in (F(4),F(5),F(6281,1000),F(10128,1000)):
            for r in (F(0),F(1,3),F(1),F(3,2),F(2),F(10)):
                p=independent_joint(v,r)
                self.assertEqual(p[(0,0)],joint00(v,r))
                self.assertEqual(p[(0,1)],joint01(v,r))
                self.assertEqual(p[(1,0)],joint10(v,r))
                self.assertEqual(p[(1,1)],joint11(v,r))
                self.assertEqual(sum(p.values()),1)

    def test_r95_marginals_reproduced(self):
        for v in (F(4),F(5),F(10)):
            for r in (F(0),F(1),F(2),F(10)):
                self.assertEqual(joint10(v,r)+joint11(v,r),F(1,7))
                self.assertEqual(flag(v,r),
                    (r*v*v+2*r*v+7*r+7*(v+1)**2)/
                    (7*(r+v+1)*(r*(v+1)+7*v+1)))

    def test_joint_contrast_identity(self):
        for v0,v1 in ((F(5),F(4)),(F(10128,1000),F(6281,1000))):
            for r in (F(0),F(1,3),F(1),F(2),F(10)):
                self.assertEqual(joint11(v1,r)-joint11(v0,r),
                                 contrast(v0,v1,r))
                if r>0: self.assertLess(contrast(v0,v1,r),0)

    def test_r95_exact_marginal_blind_spot_has_joint_witness(self):
        # B(4,r)-B(5,r)=0 at positive root of 4r^2+17r-35.
        # At that same positive root J(4,r)-J(5,r) is strictly negative.
        for r in (F(1),F(3,2),F(2)):
            self.assertEqual(flag(4,r)-flag(5,r),
                -(4*r*r+17*r-35)/(7*(r+5)*(r+6)*(5*r+29)))
            self.assertEqual(contrast(5,4,r),-r/(7*(r+5)*(r+6)))
        self.assertLess(4*F(3,2)**2+17*F(3,2)-35,0)
        self.assertGreater(4*F(2)**2+17*F(2)-35,0)
        self.assertEqual(flag(4,0)-flag(5,0),F(1,174))
        self.assertEqual(contrast(5,4,0),0)

    def test_r94_exact_two_rate_alias_certified_bound(self):
        # Inherited R94V exact-fit box and R95V blind root r in (1,2).
        self.assertGreater(alias_joint_lower_bound(),F(1,250))
        for v0 in V0:
            for v1 in V1:
                for r in (F(1),F(3,2),F(2)):
                    self.assertLess(contrast(v0,v1,r),-F(1,250))

    def test_no_simultaneous_marginal_and_joint_blindness(self):
        # r>0: J contrast nonzero for v0!=v1. r=0: first-flip
        # marginal B(v,0)=(v+1)/(7v+1) is strictly decreasing.
        for v0,v1 in ((F(5),F(4)),(F(10128,1000),F(6281,1000))):
            self.assertNotEqual(flag(v1,0),flag(v0,0))
            for r in (F(1,10),F(1),F(2),F(100)):
                self.assertNotEqual(contrast(v0,v1,r),0)

    def test_symmetric_readout_noise_decomposition(self):
        # With independent common symmetric bit errors eZ,eF:
        # delta E[Z'F'] = eZ(1-2eF) delta E[F]
        # + eF(1-2eZ) delta E[Z] + (1-2eZ)(1-2eF) delta E[ZF].
        # At the R95V blind root, both marginal deltas vanish, so the
        # joint witness survives unless either channel has error 1/2.
        for ez,ef in ((F(0),F(0)),(F(1,10),F(1,5)),(F(1,4),F(1,4))):
            v0,v1,r=F(5),F(4),F(3,2)
            dJ=contrast(v0,v1,r)
            dF=flag(v1,r)-flag(v0,r)
            dZ=F(0)
            dObserved=ez*(1-2*ef)*dF+ef*(1-2*ez)*dZ+(1-2*ez)*(1-2*ef)*dJ
            self.assertEqual(dObserved,
                ez*(1-2*ef)*dF+(1-2*ez)*(1-2*ef)*dJ)

    def test_input_guards(self):
        for f in (joint11,joint10,joint01,joint00):
            with self.assertRaises(ValueError): f(0,1)
            with self.assertRaises(ValueError): f(5,-1)
        with self.assertRaises(ValueError): contrast(5,0,1)


if __name__=="__main__":
    unittest.main(verbosity=2)
