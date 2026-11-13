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

    def test_rational_nonblind_control(self):
        # R95V's exact blind root is NOT r=3/2. The old test used
        # r=3/2 while calling it the blind root and was tautological.
        r=F(3,2)
        self.assertEqual(flag(4,r)-flag(5,r),F(4,99645))
        self.assertNotEqual(flag(4,r)-flag(5,r),0)

    def test_input_guards(self):
        for f in (joint11,joint10,joint01,joint00):
            with self.assertRaises(ValueError): f(0,1)
            with self.assertRaises(ValueError): f(5,-1)
        with self.assertRaises(ValueError): contrast(5,0,1)



# Independent R96V correction: exact algebraic blind-root noise audit.
# r* is the positive root of 4*r^2+17*r-35=0.
class BlindRoot:
    """Exact Q(r*) arithmetic; a+b*r*, r*^2=(35-17*r*)/4."""
    __slots__ = ('a','b')
    def __init__(self,a=0,b=0):
        if isinstance(a,BlindRoot):
            self.a,self.b=a.a,a.b
        else:
            self.a,self.b=F(a),F(b)
    @staticmethod
    def asroot(x): return x if isinstance(x,BlindRoot) else BlindRoot(x)
    def __add__(self,other):
        o=self.asroot(other);return BlindRoot(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return BlindRoot(-self.a,-self.b)
    def __sub__(self,other):return self+-self.asroot(other)
    def __rsub__(self,other):return self.asroot(other)+-self
    def __mul__(self,other):
        o=self.asroot(other)
        return BlindRoot(self.a*o.a+F(35,4)*self.b*o.b,
                         self.a*o.b+self.b*o.a-F(17,4)*self.b*o.b)
    __rmul__=__mul__
    def __truediv__(self,other):
        o=self.asroot(other)
        # Conjugate root r'=-17/4-r; exact quadratic field norm.
        conj=BlindRoot(o.a-F(17,4)*o.b,-o.b)
        norm=o.a*o.a-F(17,4)*o.a*o.b-F(35,4)*o.b*o.b
        if not norm:raise ZeroDivisionError
        return self*BlindRoot(conj.a/norm,conj.b/norm)
    def __rtruediv__(self,other):return self.asroot(other)/self
    def __eq__(self,other):
        o=self.asroot(other);return self.a==o.a and self.b==o.b
    def __bool__(self):return bool(self.a or self.b)
    def __float__(self):
        from math import sqrt
        return float(self.a)+float(self.b)*(sqrt(849)-17)/8
    def __repr__(self):return f'BlindRoot({self.a!r},{self.b!r})'


def independent_joint_at_blind_root(v):
    """Independent killed-generator solve, not closed R96V cell formulas."""
    v=F(v);u=6*v/(1+v);r=BlindRoot(0,1)
    states=[(z,f) for z in (0,1) for f in (0,1)]
    idx={s:i for i,s in enumerate(states)}
    q=[[BlindRoot() for _ in states] for _ in states]
    for i,(z,f) in enumerate(states):
        h=u if z==0 else v
        q[i][i]-=h+1
        q[i][idx[(1-z,1)]]+=1
        if f:
            q[i][i]-=r
            q[i][idx[(z,0)]]+=r
    minusq=[[-x for x in row] for row in q]
    def solve_exact(reward):
        n=len(reward)
        a=[list(minusq[i])+[BlindRoot(reward[i])] for i in range(n)]
        for j in range(n):
            k=next(k for k in range(j,n) if a[k][j])
            a[j],a[k]=a[k],a[j]
            pivot=a[j][j]
            a[j]=[x/pivot for x in a[j]]
            for i in range(n):
                if i!=j:
                    fac=a[i][j]
                    a[i]=[a[i][m]-fac*a[j][m] for m in range(n+1)]
        return a[0][-1]
    return {s:solve_exact([(u if z==0 else v)*int((z,f)==s)
                            for z,f in states]) for s in states}


def enumerate_noisy_joint(p,ez,ef):
    """Independent two-bit readout channel: enumerate all 16 transitions."""
    ez,ef=F(ez),F(ef)
    if not (0<=ez<=1 and 0<=ef<=1):raise ValueError('error rates')
    out={(z,f):BlindRoot() for z in (0,1) for f in (0,1)}
    for (z,f),prob in p.items():
        for (zo,fo) in out:
            out[(zo,fo)]+=prob*(1-ez if zo==z else ez)*(1-ef if fo==f else ef)
    return out


class ExactBlindRootReadoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p0=independent_joint_at_blind_root(5)
        cls.p1=independent_joint_at_blind_root(4)
        cls.delta={s:cls.p1[s]-cls.p0[s] for s in cls.p0}
        cls.d=cls.delta[(1,1)]

    def test_algebraic_root_and_independent_generator(self):
        r=BlindRoot(0,1)
        self.assertEqual(4*r*r+17*r-35,0)
        for v,p in ((5,self.p0),(4,self.p1)):
            self.assertEqual(sum(p.values()),1)
            # Independently assembled 4-state generator versus analytic cells.
            expected={
                (1,1):(v+1)/(7*(r+v+1)),
                (1,0):r/(7*(r+v+1)),
                (0,1):6/(7*(r*(v+1)+7*v+1)),
                (0,0):6*(r*(v+1)+7*v)/(7*(r*(v+1)+7*v+1)),
            }
            self.assertEqual(p,expected)
            self.assertEqual(p[(1,0)]+p[(1,1)],F(1,7))

    def test_exact_blind_root_marginals_and_nonzero_joint(self):
        d=self.d
        self.assertNotEqual(d,0)
        self.assertLess(float(d),0)
        self.assertEqual(self.delta[(0,0)],d)
        self.assertEqual(self.delta[(0,1)],-d)
        self.assertEqual(self.delta[(1,0)],-d)
        self.assertEqual(self.delta[(1,1)],d)
        self.assertEqual(sum(self.delta[(1,f)] for f in (0,1)),0)
        self.assertEqual(sum(self.delta[(z,1)] for z in (0,1)),0)
        self.assertAlmostEqual(float(d),-0.004424128498278,places=12)

    def test_independently_enumerated_noisy_readout_at_true_root(self):
        for ez,ef in ((F(0),F(0)),(F(1,10),F(1,5)),
                      (F(1,2),F(1,5)),(F(1,5),F(1,2)),(F(1,2),F(1,2))):
            a=enumerate_noisy_joint(self.p0,ez,ef)
            b=enumerate_noisy_joint(self.p1,ez,ef)
            self.assertEqual(sum(a.values()),1)
            self.assertEqual(sum(b.values()),1)
            self.assertEqual(b[(1,1)]-a[(1,1)],(1-2*ez)*(1-2*ef)*self.d)
            if ez==F(1,2) or ef==F(1,2):
                # With equal single-bit marginals, maximal noise in
                # either bit erases the entire observed joint contrast.
                self.assertEqual(a,b)
            else:self.assertNotEqual(b[(1,1)]-a[(1,1)],0)

    def test_one_bit_xor_is_optimal_for_single_shot_tv(self):
        # At matched marginals the four differences are (d,-d,-d,d).
        # Thus TV=2*|d| and XOR's Bernoulli TV equals full joint TV.
        xor0=self.p0[(0,1)]+self.p0[(1,0)]
        xor1=self.p1[(0,1)]+self.p1[(1,0)]
        self.assertEqual(xor1-xor0,-2*self.d)
        self.assertAlmostEqual(float(xor1-xor0),0.008848256996557,places=12)
        self.assertEqual(sum(abs(float(x)) for x in self.delta.values())/2,
                         2*abs(float(self.d)))
        # Reversible CNOT into a prepared blank witness, NOT a free reset.
        mapping={(z,f,w):(z,f,w^(z^f)) for z in (0,1) for f in (0,1) for w in (0,1)}
        self.assertEqual(len(set(mapping.values())),8)
        self.assertTrue(all(mapping[mapping[x]]==x for x in mapping))


if __name__=="__main__":
    unittest.main(verbosity=2)
