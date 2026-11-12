"""R72V: reversible coupled clock can reverse an R71V race contrast.
Exact finite-state rational DER/NEG. Imported rates, preparation and readout.
"""
from fractions import Fraction as F
from math import comb
import unittest


def params(variant):
    if variant == "A":
        return (F(1), F(1), F(1), F(1))
    if variant == "B":
        return (F(2), F(10, 13), F(1), F(1))
    raise ValueError("unknown register law")


def generator(variant, g=F(2), h=F(1), scale=F(1)):
    """Full reversible Q on k=0..4, clock c=0..2 (15 states).
    Register edge rates: (4-k)a_k*g_c, (k+1)a_k*g_c.
    Clock edge rates: (2-c)h_k, (c+1)h_k.
    g_c=(1,g,1), h_k=(1,h,1,1,1).
    """
    g, h, scale = F(g), F(h), F(scale)
    if min(g, h, scale) <= 0:
        raise ValueError("positive rates required")
    a = params(variant)
    states = tuple((k, c) for k in range(5) for c in range(3))
    ix = {s: i for i, s in enumerate(states)}
    q = [[F(0) for _ in states] for _ in states]
    for i, (k, c) in enumerate(states):
        gc = g if c == 1 else F(1)
        hk = h if k == 1 else F(1)
        moves = []
        if k < 4:
            moves.append(((k + 1, c), F(4-k)*a[k]*gc))
        if k > 0:
            moves.append(((k - 1, c), F(k)*a[k-1]*gc))
        if c < 2:
            moves.append(((k, c + 1), F(2-c)*hk))
        if c > 0:
            moves.append(((k, c - 1), F(c)*hk))
        for target, rate in moves:
            rate *= scale
            q[i][ix[target]] += rate
            q[i][i] -= rate
    return states, q


def solve_exact(a, b):
    """Rational Gaussian elimination."""
    n = len(b)
    m = [[F(v) for v in row] + [F(b[i])] for i, row in enumerate(a)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if m[i][j]), None)
        if pivot is None:
            raise ValueError("singular system")
        m[j], m[pivot] = m[pivot], m[j]
        p = m[j][j]
        m[j] = [x/p for x in m[j]]
        for i in range(n):
            if i != j:
                r = m[i][j]
                m[i] = [x-r*y for x, y in zip(m[i], m[j])]
    return [row[-1] for row in m]


def race(variant, g=F(2), h=F(1), scale=F(1), register_first=True):
    """P(first reach k=2 before c=2), starting (0,0); or converse."""
    states, q = generator(variant, g, h, scale)
    ix = {s: i for i, s in enumerate(states)}
    trans = [(k,c) for k in range(2) for c in range(2)]
    mat, rhs = [], []
    for k,c in trans:
        i = ix[(k,c)]
        mat.append([-q[i][ix[s]] for s in trans])
        target = (2,c) if register_first else (k,2)
        rhs.append(q[i][ix[target]])
    result = solve_exact(mat,rhs)[0]
    assert 0 <= result <= 1
    return result


def closed_form(variant,h,g=F(2)):
    """Independently eliminated 4x4 backward equations."""
    h,g=F(h),F(g)
    if g==1:
        if variant=="A":
            return 6*(15*h+14)/(17*h*h+108*h+92)
        if variant=="B":
            return 120*(299*h+232)/(8281*h*h+41600*h+29408)
    if g==2:
        if variant=="A":
            return 48*(5*h+6)/(29*h*h+272*h+304)
        if variant=="B":
            return 1920*(52*h+51)/(15041*h*h+110552*h+101056)
    raise ValueError("unsupported closed form")


def isolated_mean(variant):
    a=params(variant)
    lam0,lam1,mu1=4*a[0],3*a[1],a[0]
    return (lam0+lam1+mu1)/(lam0*lam1)


class R72VTests(unittest.TestCase):
    def test_isolated_means(self):
        self.assertEqual(isolated_mean("A"),F(2,3))
        self.assertEqual(isolated_mean("B"),F(2,3))

    def test_joint_detailed_balance(self):
        for v in ("A","B"):
            for g,h in ((F(1),F(1)),(F(2),F(1,10)),(F(2),F(10))):
                states,q=generator(v,g,h)
                self.assertEqual(len(states),15)
                pi=[F(comb(4,k)*comb(2,c),64) for k,c in states]
                self.assertEqual(sum(pi),1)
                for i in range(15):
                    self.assertEqual(sum(q[i]),0)
                    self.assertLess(q[i][i],0)
                    for j in range(15):
                        if i!=j:
                            self.assertGreaterEqual(q[i][j],0)
                        self.assertEqual(pi[i]*q[i][j],pi[j]*q[j][i])

    def test_closed_forms(self):
        for v in ("A","B"):
            for g in (F(1),F(2)):
                for h in (F(1,10),F(1,2),F(1),F(3),F(10)):
                    self.assertEqual(race(v,g,h),closed_form(v,h,g))

    def test_two_way_coupling(self):
        states,q=generator("A",2,F(1,10))
        ix={s:i for i,s in enumerate(states)}
        self.assertEqual(q[ix[(0,1)]][ix[(1,1)]],
                         2*q[ix[(0,0)]][ix[(1,0)]])
        self.assertEqual(q[ix[(1,0)]][ix[(1,1)]],
                         F(1,10)*q[ix[(0,0)]][ix[(0,1)]])

    def test_exact_reversal(self):
        slow=(race("A",2,F(1,10)),race("B",2,F(1,10)))
        fast=(race("A",2,F(10)),race("B",2,F(10)))
        self.assertEqual(slow,(F(31200,33149),F(10790400,11226161)))
        self.assertEqual(fast,(F(672,1481),F(274080,677669)))
        self.assertGreater(slow[1],slow[0])
        self.assertLess(fast[1],fast[0])

    def test_one_way_control_preserves_marginal_mean(self):
        self.assertGreater(race("B",1,F(1,10)),race("A",1,F(1,10)))
        self.assertLess(race("B",1,F(10)),race("A",1,F(10)))

    def test_single_race_blind_spot(self):
        delta=lambda h:race("B",2,h)-race("A",2,h)
        self.assertGreater(delta(F(99,100)),0)
        self.assertLess(delta(F(1)),0)
        def poly(h):
            return 14885*h**3+18086*h*h-18608*h-13824
        for h in (F(1,10),F(1),F(10)):
            den=(29*h*h+272*h+304)*(15041*h*h+110552*h+101056)
            self.assertEqual(delta(h),-48*poly(h)/den)

    def test_complementary_first_events(self):
        for v in ("A","B"):
            for h in (F(1,10),F(1),F(10)):
                self.assertEqual(race(v,2,h)+race(v,2,h,register_first=False),1)

    def test_common_clock_scale(self):
        for v in ("A","B"):
            base=race(v,2,F(10))
            for scale in (F(1,7),F(3),F(100)):
                self.assertEqual(race(v,2,F(10),scale),base)

    def test_no_physical_latch(self):
        states,q=generator("A",2,10)
        ix={s:i for i,s in enumerate(states)}
        self.assertGreater(q[ix[(2,0)]][ix[(1,0)]],0)
        self.assertGreater(q[ix[(0,2)]][ix[(0,1)]],0)
        with self.assertRaises(ValueError):
            generator("A",0,1)
        with self.assertRaises(ValueError):
            generator("A",2,-1)


if __name__=="__main__":
    for g in (F(1),F(2)):
        for h in (F(1,10),F(1),F(10)):
            a,b=race("A",g,h),race("B",g,h)
            print("g",g,"h",h,"A",a,"B",b,"B-A",b-a)
    unittest.main(verbosity=2)
