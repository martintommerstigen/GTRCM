"""R73V: exact finite-bandwidth readout of R72V's coupled register/clock.
All rates, state spaces, latch, and preparation are imported REP assumptions.
"""
from fractions import Fraction as F
from math import comb
import unittest


def generator(variant, g=2, h=1):
    g, h = F(g), F(h)
    if min(g, h) <= 0 or variant not in ("A", "B"):
        raise ValueError("positive rates and A/B variant required")
    a = (F(1),)*4 if variant == "A" else (F(2), F(10,13), F(1), F(1))
    states = tuple((k,c) for k in range(5) for c in range(3))
    ix = {s:i for i,s in enumerate(states)}
    q = [[F(0) for _ in states] for _ in states]
    for i,(k,c) in enumerate(states):
        edges = []
        gc, hk = (g if c == 1 else F(1)), (h if k == 1 else F(1))
        if k < 4: edges.append(((k+1,c), (4-k)*a[k]*gc))
        if k > 0: edges.append(((k-1,c), k*a[k-1]*gc))
        if c < 2: edges.append(((k,c+1), (2-c)*hk))
        if c > 0: edges.append(((k,c-1), c*hk))
        for target,rate in edges:
            q[i][ix[target]] += rate
            q[i][i] -= rate
    return states,q


def solve(a,b):
    n = len(b)
    m = [[F(x) for x in row]+[F(b[i])] for i,row in enumerate(a)]
    for j in range(n):
        p = next((i for i in range(j,n) if m[i][j]), None)
        if p is None: raise ValueError("singular")
        m[j],m[p] = m[p],m[j]
        d = m[j][j]
        m[j] = [x/d for x in m[j]]
        for i in range(n):
            if i != j and m[i][j]:
                d = m[i][j]
                m[i] = [x-d*y for x,y in zip(m[i],m[j])]
    return [row[-1] for row in m]


def readout(variant, epsilon=1, g=2, h=1, ar=1, ac=1):
    """Exact P(register detected before clock), starting (k,c)=(0,0).
    While unlatched, register detection rate epsilon*ar if k>=2;
    clock detection rate epsilon*ac if c>=2. Once detected, absorb.
    """
    eps,ar,ac = F(epsilon),F(ar),F(ac)
    if min(eps,ar,ac) <= 0: raise ValueError("positive detector rates required")
    states,q = generator(variant,g,h)
    r = [eps*ar*int(k>=2) for k,c in states]
    c = [eps*ac*int(c>=2) for k,c in states]
    a = [[-q[i][j]+(r[i]+c[i] if i==j else 0)
          for j in range(15)] for i in range(15)]
    return solve(a,r)[0]


def ideal(variant, g=2, h=1):
    states,q = generator(variant,g,h)
    ix = {s:i for i,s in enumerate(states)}
    t = ((0,0),(0,1),(1,0),(1,1))
    return solve([[-q[ix[s]][ix[z]] for z in t] for s in t],
                 [q[ix[s]][ix[(2,s[1])]] for s in t])[0]


def slow_limit(ar=1,ac=1):
    ar,ac = F(ar),F(ac)
    if min(ar,ac) <= 0: raise ValueError("positive gains required")
    return 11*ar/(11*ar+4*ac)


class R73VTests(unittest.TestCase):
    def test_detailed_balance_before_readout(self):
        for v in ("A","B"):
            states,q = generator(v)
            pi = [F(comb(4,k)*comb(2,c),64) for k,c in states]
            self.assertEqual(sum(pi),1)
            for i in range(15):
                self.assertEqual(sum(q[i]),0)
                for j in range(15):
                    self.assertEqual(pi[i]*q[i][j],pi[j]*q[j][i])

    def test_exact_bandwidth_reversal(self):
        a1,b1 = readout("A",1),readout("B",1)
        a100,b100 = readout("A",100),readout("B",100)
        self.assertEqual(a1,F(38846223678,49112968141))
        self.assertEqual(b1,F(775026591834840,979067811080257))
        self.assertEqual(a100,F(5075497803734122254,5830710744319419545))
        self.assertEqual(b100,F(219500013760170847144512,252175914179247381182155))
        self.assertGreater(b1-a1,0)
        self.assertLess(b100-a100,0)

    def test_crossing_bracket(self):
        d = lambda e: readout("B",e)-readout("A",e)
        self.assertGreater(d(68),0)
        self.assertLess(d(69),0)

    def test_fast_detector_matches_r72(self):
        self.assertEqual(ideal("A"),F(48,55))
        self.assertEqual(ideal("B"),F(197760,226649))
        for v in ("A","B"):
            self.assertLess(abs(readout(v,100000)-ideal(v)),F(1,1000))

    def test_slow_detector_averages_shared_equilibrium(self):
        self.assertEqual(slow_limit(),F(11,15))
        self.assertEqual(slow_limit(2,1),F(11,13))
        for v in ("A","B"):
            self.assertLess(abs(readout(v,F(1,10000))-slow_limit()),F(1,1000))
            self.assertLess(abs(readout(v,F(1,10000),ar=2)-slow_limit(2,1)),F(1,1000))

    def test_nontrivial_two_way_coupling_still_reverses(self):
        # g=2 and h=11/10: BOTH clock->register and register->clock
        # alter rates. A finite detector can still invert the contrast.
        h = F(11,10)
        states,q = generator("A",2,h)
        ix = {s:i for i,s in enumerate(states)}
        self.assertEqual(q[ix[(0,1)]][ix[(1,1)]],
                         2*q[ix[(0,0)]][ix[(1,0)]])
        self.assertEqual(q[ix[(1,0)]][ix[(1,1)]],
                         h*q[ix[(0,0)]][ix[(0,1)]])
        a1,b1 = readout("A",1,h=h),readout("B",1,h=h)
        a10,b10 = readout("A",10,h=h),readout("B",10,h=h)
        self.assertEqual(a1,F(12713304847098,16137728584805))
        self.assertEqual(b1,F(12126325102349640,15390613720253039))
        self.assertEqual(a10,F(3709020364409256,4373316860754775))
        self.assertEqual(b10,F(874365083730232608,1032384496668475231))
        self.assertGreater(b1-a1,0)
        self.assertLess(b10-a10,0)

    def test_negative_controls(self):
        with self.assertRaises(ValueError): generator("A",0,1)
        with self.assertRaises(ValueError): readout("A",0)
        with self.assertRaises(ValueError): readout("A",1,ar=-1)
        for h in (F(1,10),F(1),F(10)):
            for e in (F(1,10),F(1),F(10)):
                for v in ("A","B"):
                    self.assertTrue(0<readout(v,e,h=h)<1)


if __name__ == "__main__":
    for e in (F(1,100),F(1),F(10),F(68),F(69),F(100)):
        a,b = readout("A",e),readout("B",e)
        print("epsilon",e,"A",float(a),"B",float(b),"B-A",float(b-a))
    unittest.main(verbosity=2)
