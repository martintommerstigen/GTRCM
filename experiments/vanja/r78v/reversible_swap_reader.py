"""R78V: finite-rate reversible SWAP reader of PR #144's source-clock bit.

REP: selected finite CTMC, chosen rates, analyst time and labeled initial
preparations. A reader SWAP (m,r)->(r,m) transfers information AND changes
m. Detailed balance of the *unprepared* 16-state process is exact; this
is NOT a closed energy-conserving apparatus or a derivation of nature's laws.
"""
from collections import deque
from fractions import Fraction as F
from math import exp
import unittest

STATES = tuple((k, c, m, r) for k in range(2) for c in range(2)
               for m in range(2) for r in range(2))


def edges(a=1, b=1, d=1, *, contextual=True):
    """Undirected-rate 16-state source/clock/register/reader graph."""
    a, b, d = F(a), F(b), F(d)
    if a < 0 or b <= 0 or d < 0:
        raise ValueError('a,d >= 0 and b > 0 required')
    out = {}
    for k, c, m, r in STATES:
        nxt = {}
        if a:
            nxt[(1-k, c, m, r)] = a
        mm = m ^ (k if contextual else 1)
        nxt[(k, 1-c, mm, r)] = b
        if d and m != r:
            nxt[(k, c, r, m)] = d
        out[(k, c, m, r)] = nxt
    return out


def generator_on(q, f):
    return {x: sum((rate * (f[y]-f[x]) for y, rate in q[x].items()), F(0))
            for x in STATES}


def readout_derivatives(a=1, b=1, d=1, order=4, *, contextual=True):
    """D^(n)(0), D=P(r_t=1|m_0=1)-P(r_t=1|m_0=0).

    Both initial preparations have k,c independently uniform and r=0.
    The signed row p1-p0 is applied to Q^n 1[r=1].
    """
    if not isinstance(order, int) or isinstance(order, bool) or not 0 <= order <= 12:
        raise ValueError('invalid derivative order')
    q = edges(a,b,d,contextual=contextual)
    f = {s:F(s[3]) for s in STATES}
    out = []
    for _ in range(order+1):
        out.append(sum((F(1,4) * (1 if s[2] else -1) * f[s]
                        for s in STATES if s[3] == 0), F(0)))
        f = generator_on(q,f)
    return tuple(out)


def uniformized_readout(a=1,b=1,d=1,t=1,*,contextual=True,terms=180):
    """Independent forward uniformization, no symbolic derivative formulas."""
    if t < 0 or terms < 1:
        raise ValueError('invalid time or truncation')
    q = edges(a,b,d,contextual=contextual)
    exit_rate = max(float(sum(row.values())) for row in q.values())
    if exit_rate == 0:
        return (0.0,0.0)
    result = []
    for m0 in (0,1):
        p = {s:(0.25 if s[2] == m0 and s[3] == 0 else 0.0)
             for s in STATES}
        w = exp(-exit_rate*t)
        accum = 0.0
        for n in range(terms):
            accum += w*sum(prob for s,prob in p.items() if s[3] == 1)
            nxt = {s:p[s]*(1-float(sum(q[s].values()))/exit_rate)
                   for s in STATES}
            for s,row in q.items():
                for y,rate in row.items():
                    nxt[y] += p[s]*float(rate)/exit_rate
            p = nxt
            w *= exit_rate*t/(n+1)
        if w > 1e-12:
            raise RuntimeError('Poisson truncation insufficient')
        result.append(accum)
    return tuple(result)


def marginal_m_derivative(a=1,b=1,d=1):
    """Initial m uniform, r=0: d/dt P(m_t=1)|0."""
    q = edges(a,b,d)
    f = generator_on(q,{s:F(s[2]) for s in STATES})
    return sum((F(1,8)*f[s] for s in STATES if s[3]==0),F(0))


def connected_size(q,start=STATES[0]):
    seen={start}; todo=deque([start])
    while todo:
        x=todo.popleft()
        for y in q[x]:
            if y not in seen:
                seen.add(y); todo.append(y)
    return len(seen)


class ReversibleSwapReaderTests(unittest.TestCase):
    def test_exact_reciprocity_and_full_connectedness(self):
        for a,b,d in ((1,1,1),(2,1,1),(F(1,2),F(3,2),F(2,3))):
            q=edges(a,b,d)
            self.assertEqual(len(q),16)
            self.assertEqual(connected_size(q),16)
            for x,row in q.items():
                for y,rate in row.items():
                    self.assertEqual(rate,q[y][x])
                    self.assertEqual(F(1,16)*rate,F(1,16)*q[y][x])

    def test_exact_derivatives_and_fourth_order_gate(self):
        for a,b,d in ((F(1),F(1),F(1)),(F(2),F(1),F(1)),
                      (F(1,2),F(3,2),F(2,3))):
            v=readout_derivatives(a,b,d,4)
            self.assertEqual(v[0],0)
            self.assertEqual(v[1],d)
            self.assertEqual(v[2],-d*(b+2*d))
            self.assertEqual(v[3],d*(2*b*b+3*b*d+4*d*d))
            self.assertEqual(v[4],-2*d*(a*b*b+2*b**3+4*b*b*d+4*b*d*d+4*d**3))
        x=readout_derivatives(1,1,1,4)
        y=readout_derivatives(2,1,1,4)
        self.assertEqual(x[:4],y[:4])
        self.assertEqual(y[4]-x[4],-2)

    def test_recover_rate_ratios_conditional_on_calibrated_probe(self):
        for a,b,d in ((F(1),F(1),F(1)),(F(2),F(1),F(1)),
                      (F(1,2),F(3,2),F(2,3))):
            v=readout_derivatives(a,b,d,4)
            dd=v[1]
            bb=-v[2]/dd-2*dd
            aa=(-v[4]/(2*dd)-2*bb**3-4*bb*bb*dd-4*bb*dd*dd-4*dd**3)/(bb*bb)
            self.assertEqual((aa,bb,dd),(a,b,d))

    def test_reader_backaction_is_first_order(self):
        for d in (F(1,2),F(1),F(3)):
            self.assertEqual(marginal_m_derivative(1,1,d),-d/2)
        self.assertEqual(marginal_m_derivative(1,1,0),0)

    def test_finite_time_distinguishes_laws_with_swap_reader(self):
        p1=uniformized_readout(1,1,1,1)
        p2=uniformized_readout(2,1,1,1)
        self.assertAlmostEqual(p1[0],0.0913723655839589,places=11)
        self.assertAlmostEqual(p1[1],0.3876322320661868,places=11)
        self.assertAlmostEqual(p2[0],0.09542992624218248,places=11)
        self.assertAlmostEqual(p2[1],0.3852072579789918,places=11)
        self.assertGreater(p1[1]-p1[0],p2[1]-p2[0])
        self.assertAlmostEqual(p1[1]-p1[0],0.2962598664822279,places=11)
        self.assertAlmostEqual(p2[1]-p2[0],0.2897773317368093,places=11)

    def test_short_time_taylor_independent_of_uniformization(self):
        from math import factorial
        for a in (1,2):
            ds=readout_derivatives(a,1,1,10)
            for t in (0.01,0.02):
                approx=sum(float(ds[n])*t**n/factorial(n) for n in range(11))
                p=uniformized_readout(a,1,1,t)
                self.assertAlmostEqual(approx,p[1]-p[0],places=12)

    def test_source_blind_control(self):
        for a in (F(1,2),F(1),F(2)):
            v=readout_derivatives(a,1,1,6,contextual=False)
            self.assertEqual(v,readout_derivatives(1,1,1,6,contextual=False))
            p=uniformized_readout(a,1,1,1,contextual=False)
            self.assertAlmostEqual(p[1]-p[0],uniformized_readout(1,1,1,1,contextual=False)[1]-uniformized_readout(1,1,1,1,contextual=False)[0],places=12)

    def test_no_reader_no_readout(self):
        self.assertEqual(readout_derivatives(1,1,0,5),(F(0),)*6)
        self.assertEqual(uniformized_readout(1,1,0,1),(0.0,0.0))

    def test_common_rate_scale_is_a_clock_gauge(self):
        for t in (0.1,1,2):
            p=uniformized_readout(1,2,3,t)
            q=uniformized_readout(5,10,15,t/5)
            for x,y in zip(p,q):
                self.assertAlmostEqual(x,y,places=12)

    def test_projection_to_inherited_eight_state_model(self):
        # R77V/PR #144 source-clock-bit graph is unchanged at d=0.
        q=edges(2,3,0)
        for k,c,m in ((k,c,m) for k in range(2) for c in range(2) for m in range(2)):
            row=q[(k,c,m,0)]
            self.assertEqual(row, {(1-k,c,m,0):F(2),
                                   (k,1-c,m^k,0):F(3)})

    def test_prepared_reader_is_one_bit_out_of_equilibrium(self):
        # Uniform 16-state pi vs uniform k,c,m with r=0: D_KL=ln 2.
        # This is a state-preparation resource, NOT a measured work cost.
        from math import log2
        pi={s:F(1,16) for s in STATES}
        prep={s:(F(1,8) if s[3]==0 else F(0)) for s in STATES}
        divergence_bits=sum(float(p)*log2(float(p/pi[s]))
                            for s,p in prep.items() if p)
        self.assertEqual(divergence_bits,1.0)

    def test_input_controls(self):
        for a,b,d in ((-1,1,1),(1,0,1),(1,1,-1)):
            with self.assertRaises(ValueError): edges(a,b,d)
        with self.assertRaises(ValueError):readout_derivatives(order=-1)
        with self.assertRaises(ValueError):readout_derivatives(order=True)
        with self.assertRaises(ValueError):uniformized_readout(t=-1)


if __name__=='__main__':
    unittest.main(verbosity=2)
