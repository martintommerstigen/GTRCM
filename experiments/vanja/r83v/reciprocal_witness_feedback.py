"""GTRCM R83V: exact reversible witness-to-source backaction.

REP: 32-state source/clock/register/reader/witness CTMC extending R82V.
DER: at t=1 an unlabelled preparation can hide a source-rate contrast
     from the reader while a joint witness remains informative despite
     nonzero, bidirectional witness-to-source feedback.
NEG: does not derive the kinetic laws, energy/reset, time or preparation.
Run: python3 -m unittest -v experiments.vanja.r83v.reciprocal_witness_feedback
"""
from fractions import Fraction as F
from itertools import product
from math import exp
import unittest

S = tuple(product((0, 1), repeat=5))
INDEX = {s: i for i, s in enumerate(S)}
ETA = F(1, 2)
L = F(6)
T = F(1)


def transitions(s, a, eta=ETA, witness_rate=F(1), contextual=True):
    """Bidirectional edges: k-rate depends on the *current* witness bit."""
    k, c, m, r, w = s
    events = [((1-k, c, m, r, w), F(a) * (1 + F(eta)*w*c*r)),
              ((k, 1-c, m ^ (k if contextual else 1), r, w), F(1))]
    if m != r:
        events.append(((k, c, r, m, w), F(1)))
    if c == r == 1 and witness_rate:
        events.append(((k, c, m, r, 1-w), F(witness_rate)))
    return events


def rows(a, eta=ETA, witness_rate=F(1), contextual=True):
    if a not in (1, 2) or eta not in (F(0), ETA) or witness_rate not in (0, 1):
        raise ValueError('Certificate only for a=1,2; eta=0,1/2; witness rate=0,1')
    out = []
    for s in S:
        events = transitions(s, a, eta, witness_rate, contextual)
        total = sum((rate for _, rate in events), F(0))
        row = {INDEX[s]: 1-total/L}
        for dest, rate in events:
            j = INDEX[dest]
            row[j] = row.get(j, F(0)) + rate/L
        assert min(row.values()) >= 0 and sum(row.values()) == 1
        out.append(row)
    return tuple(out)


def prepare(m0):
    return [F(1, 4) if m == m0 and r == 0 and w == 0 else F(0)
            for k, c, m, r, w in S]


def step(p, transition_rows):
    nxt = [F(0)] * len(S)
    for i, weight in enumerate(p):
        if weight:
            for j, pij in transition_rows[i].items():
                nxt[j] += weight*pij
    return nxt


def poisson_polynomial(p, transition_rows, N=90):
    """Return unnormalised positive Poisson sum and certified tail bound."""
    out = [F(0)]*len(S)
    weight = F(1)
    z = L*T
    for n in range(N+1):
        for i, v in enumerate(p):
            out[i] += weight*v
        p = step(p, transition_rows)
        weight *= z/F(n+1)
    assert z < N+2
    tail = weight/(1-z/F(N+2))
    return out, tail


def exp_minus_interval(z=L*T, N=120):
    """Alternating rational Taylor enclosure for e^-z (N even)."""
    assert N % 2 == 0 and z > 0
    term = acc = F(1)
    high = low = None
    for n in range(1, N+2):
        term *= -z/F(n)
        acc += term
        if n == N:
            high = acc
        if n == N+1:
            low = acc
    assert 0 < low < high
    return low, high


def joint_certificate(a, m0, **kwargs):
    poly, tail = poisson_polynomial(prepare(m0), rows(a, **kwargs))
    elo, ehi = exp_minus_interval()
    return {(w, r): (elo*v, ehi*v + tail)
            for w, r in product((0, 1), repeat=2)
            for v in [sum(poly[i] for i, s in enumerate(S)
                          if s[3] == r and s[4] == w)]}


def reader_delta_interval(certs, m0):
    def reader(a):
        return (sum(certs[(a, m0)][(w, 1)][0] for w in (0, 1)),
                sum(certs[(a, m0)][(w, 1)][1] for w in (0, 1)))
    lo1, hi1 = reader(1)
    lo2, hi2 = reader(2)
    return lo2-hi1, hi2-lo1


def blind_q_interval(certs):
    d0lo, d0hi = reader_delta_interval(certs, 0)
    d1lo, d1hi = reader_delta_interval(certs, 1)
    assert d0lo > 0 and d1hi < 0
    return (d0lo/(d0lo-d1lo), d0hi/(d0hi-d1hi))


def mixed_interval(certs, a, cell, qb):
    l0, u0 = certs[(a, 0)][cell]
    l1, u1 = certs[(a, 1)][cell]
    return (min((1-q)*l0 + q*l1 for q in qb),
            max((1-q)*u0 + q*u1 for q in qb))


def certify():
    certs = {(a, m): joint_certificate(a, m)
             for a in (1, 2) for m in (0, 1)}
    qb = blind_q_interval(certs)
    differences = {}
    for cell in product((0, 1), repeat=2):
        l1, u1 = mixed_interval(certs, 1, cell, qb)
        l2, u2 = mixed_interval(certs, 2, cell, qb)
        differences[cell] = (l2-u1, u2-l1)
    assert differences[(0, 0)][0] > 0
    assert differences[(1, 1)][0] > 0
    assert differences[(0, 1)][1] < 0
    assert differences[(1, 0)][1] < 0
    tv_lower = (differences[(0, 0)][0] - differences[(0, 1)][1]
                - differences[(1, 0)][1] + differences[(1, 1)][0])/2
    assert tv_lower > F(1, 5000)
    return qb, differences, tv_lower


def float_joint(a, m0, **kwargs):
    p = [float(v) for v in prepare(m0)]
    transition_rows = rows(a, **kwargs)
    out = [0.0]*len(S)
    z = float(L*T)
    weight = exp(-z)
    for n in range(115):
        for i, v in enumerate(p):
            out[i] += weight*v
        nxt = [0.0]*len(S)
        for i, v in enumerate(p):
            if v:
                for j, pij in transition_rows[i].items():
                    nxt[j] += v*float(pij)
        p = nxt
        weight *= z/(n+1)
    assert weight < 1e-30
    return {(w, r): sum(out[i] for i, s in enumerate(S)
                        if s[4] == w and s[3] == r)
            for w, r in product((0, 1), repeat=2)}


def numerical(**kwargs):
    js = {(a, m): float_joint(a, m, **kwargs)
          for a in (1, 2) for m in (0, 1)}
    d = [sum(js[(2, m)][(w, 1)]-js[(1, m)][(w, 1)]
             for w in (0, 1)) for m in (0, 1)]
    q = d[0]/(d[0]-d[1])
    mixed = {a: {cell: (1-q)*js[(a, 0)][cell] + q*js[(a, 1)][cell]
                 for cell in product((0, 1), repeat=2)} for a in (1, 2)}
    delta = {cell: mixed[2][cell]-mixed[1][cell] for cell in mixed[1]}
    tv = sum(abs(v) for v in delta.values())/2
    reader_tv = abs(sum(delta[(w, 1)] for w in (0, 1)))
    return q, mixed, delta, tv, reader_tv, js


class BackreactionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qb, cls.db, cls.tvb = certify()
        cls.q, cls.mix, cls.diff, cls.tv, cls.reader_tv, cls.js = numerical()

    def test_reversible_uniform_stationarity(self):
        for a in (1, 2):
            edges = {(s, dest): rate for s in S
                     for dest, rate in transitions(s, a)}
            for (s, dest), rate in edges.items():
                self.assertEqual(rate, edges[(dest, s)])
            self.assertEqual(len(rows(a)), 32)

    def test_feedback_is_actual_and_bidirectional(self):
        for a in (1, 2):
            s0 = (0, 1, 0, 1, 0)
            s1 = (0, 1, 0, 1, 1)
            rate = lambda s: next(v for dest, v in transitions(s, a)
                                  if dest[0] != s[0])
            self.assertEqual(rate(s0), F(a))
            self.assertEqual(rate(s1), F(3*a, 2))
            for s in S:
                for dest, v in transitions(s, a):
                    if dest[0] != s[0]:
                        self.assertEqual(v, dict(transitions(dest, a))[s])

    def test_reader_projection_no_longer_closed(self):
        s0 = (0, 1, 0, 1, 0)
        s1 = (0, 1, 0, 1, 1)
        self.assertNotEqual(dict(transitions(s0, 2))[(1, 1, 0, 1, 0)],
                            dict(transitions(s1, 2))[(1, 1, 0, 1, 1)])
        base = float_joint(1, 1, eta=F(0))
        back = float_joint(1, 1)
        self.assertGreater(abs(sum(back[(w, 1)]-base[(w, 1)]
                                   for w in (0, 1))), 3e-5)

    def test_blind_mixture_is_physical_probability(self):
        self.assertGreater(self.qb[0], F(0))
        self.assertLess(self.qb[1], F(1))
        self.assertLess(self.qb[1]-self.qb[0], F(1, 10**20))
        self.assertAlmostEqual(self.q, .6257689231454, places=10)
        self.assertLess(self.reader_tv, 1e-12)

    def test_exact_joint_contrast_with_backaction(self):
        self.assertGreater(self.tvb, F(1, 5000))
        self.assertAlmostEqual(self.tv, .000204575877799, delta=2e-12)
        for cell, (lo, hi) in self.db.items():
            self.assertLessEqual(float(lo), self.diff[cell]+1e-13)
            self.assertGreaterEqual(float(hi), self.diff[cell]-1e-13)

    def test_no_witness_contact_is_blind(self):
        _, _, _, tv, rtv, _ = numerical(witness_rate=F(0))
        self.assertLess(tv, 1e-12)
        self.assertLess(rtv, 1e-12)

    def test_no_source_to_clock_contact_is_blind(self):
        _, _, _, tv, rtv, _ = numerical(contextual=False)
        self.assertLess(tv, 1e-12)
        self.assertLess(rtv, 1e-12)

    def test_zero_feedback_reproduces_r82v(self):
        q, _, _, tv, rtv, _ = numerical(eta=F(0))
        self.assertAlmostEqual(q, .625921929857945, places=11)
        self.assertAlmostEqual(tv, .000205944403742, delta=2e-12)
        self.assertLess(rtv, 1e-12)

    def test_blank_witness_and_readout_still_assumed(self):
        for m0 in (0, 1):
            self.assertEqual(sum(prepare(m0)), F(1))
            self.assertTrue(all(not v or S[i][4] == 0
                                for i, v in enumerate(prepare(m0))))


if __name__ == '__main__':
    q, mix, diff, tv, rtv, _ = numerical()
    print('q*:', q, 'TV_joint:', tv, 'TV_reader:', rtv)
    for cell in sorted(diff):
        print('w,r=', cell, 'P_a=1=', mix[1][cell],
              'P_a=2=', mix[2][cell], 'difference=', diff[cell])
    unittest.main()
