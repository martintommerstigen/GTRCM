"""R81V: a reversible paired witness reveals R80V's unlabelled kinetic alias.

Conditional 16-state CTMC: k,c,m,r. At externally selected t1=1,
CNOT copies r to initially blank w; at t2=11/10 compare (w,r).
No autonomous clock, energy-neutral apparatus or GTRCM-GEN claimed.
"""
from fractions import Fraction as F
from itertools import product
from math import exp
import unittest

STATES=tuple(product((0,1),repeat=4))
INDEX={s:i for i,s in enumerate(STATES)}
LAM=F(4)
T1=F(1)
LAG=F(1,10)


def jump_rows(a,d=1,contextual=True):
    """Exact uniformized P=I+Q/4; b=1, a in {1,2}, d in {0,1}."""
    if a not in (1,2) or d not in (0,1):
        raise ValueError('restricted certificate domain')
    rows=[]
    for k,c,m,r in STATES:
        transitions=[((1-k,c,m,r),F(a)),
                     ((k,1-c,m^(k if contextual else 1),r),F(1))]
        if m!=r and d:
            transitions.append(((k,c,r,m),F(d)))
        total=sum((v for _,v in transitions),F(0))
        row={INDEX[(k,c,m,r)]:F(1)-total/LAM}
        for s,v in transitions:
            i=INDEX[s]
            row[i]=row.get(i,F(0))+v/LAM
        assert sum(row.values())==1 and min(row.values())>=0
        rows.append(row)
    return tuple(rows)


def step(p,rows):
    nxt=[F(0)]*16
    for i,pi in enumerate(p):
        if pi:
            for j,v in rows[i].items():
                nxt[j]+=pi*v
    return nxt


def polynomial_propagate(p,rows,z,terms):
    """Positive truncated Poisson series, with rational tail bound."""
    result=[F(0)]*16
    weight=F(1)
    for n in range(terms+1):
        for i,pi in enumerate(p):
            result[i]+=weight*pi
        p=step(p,rows)
        weight*=z/F(n+1)
    assert z<terms+2
    tail=weight/(1-z/F(terms+2))
    return result,tail


def exp_negative_interval(z,order=80):
    """Exact alternating Taylor enclosure for exp(-z), z>=0."""
    if z<0 or order%2 or order<2:
        raise ValueError('positive z and even order required')
    term=acc=F(1)
    upper=lower=None
    for n in range(1,order+2):
        term*=-z/F(n)
        acc+=term
        if n==order:upper=acc
        if n==order+1:lower=acc
    if not 0<lower<upper:
        raise ValueError('Taylor order insufficient')
    return lower,upper


def prepared(m0):
    if m0 not in (0,1):raise ValueError('m0')
    return [F(1,4) if s[2]==m0 and s[3]==0 else F(0) for s in STATES]


def certificate(a,m0,terms1=60,terms2=45):
    """Rational bounds for r(t1) and paired (w,r)(t1+lag).

    Filtering by first r is just bookkeeping for the reversible CNOT
    (s,w)->(s,w xor r) on a blank witness, not a projective collapse.
    """
    rows=jump_rows(a)
    p1,tail1=polynomial_propagate(prepared(m0),rows,LAM*T1,terms1)
    e1lo,e1hi=exp_negative_interval(LAM*T1)
    reader_raw=sum(p1[i] for i,s in enumerate(STATES) if s[3]==1)
    first=(e1lo*reader_raw,e1hi*reader_raw+tail1)
    elo,ehi=exp_negative_interval(LAM*(T1+LAG))
    joint={}
    for w in (0,1):
        subset=[v if STATES[i][3]==w else F(0) for i,v in enumerate(p1)]
        p2,tail2=polynomial_propagate(subset,rows,LAM*LAG,terms2)
        for r in (0,1):
            raw=sum(p2[i] for i,s in enumerate(STATES) if s[3]==r)
            joint[(w,r)]=(elo*raw,ehi*raw+tail1+tail2)
    return first,joint


def mixture_q_interval(certs):
    """Certify q* cancelling the first reader marginal for both laws."""
    def contrast(m):
        l1,u1=certs[(1,m)][0]
        l2,u2=certs[(2,m)][0]
        return l2-u1,u2-l1
    l0,u0=contrast(0)
    l1,u1=contrast(1)
    assert l0>0 and u1<0
    return l0/(l0-l1),u0/(u0-u1)


def mix_interval(a,cell,certs,qbounds):
    loq,hiq=qbounds
    l0,u0=certs[(a,0)][1][cell]
    l1,u1=certs[(a,1)][1][cell]
    return (min((1-q)*l0+q*l1 for q in (loq,hiq)),
            max((1-q)*u0+q*u1 for q in (loq,hiq)))


def certified_joint_differences():
    certs={(a,m):certificate(a,m) for a in (1,2) for m in (0,1)}
    qbounds=mixture_q_interval(certs)
    deltas={}
    for cell in product((0,1),repeat=2):
        l1,u1=mix_interval(1,cell,certs,qbounds)
        l2,u2=mix_interval(2,cell,certs,qbounds)
        deltas[cell]=(l2-u1,u2-l1)
    return qbounds,deltas


def float_propagate(p,rows,t,terms=100):
    """Separate floating-point forward Poisson summation."""
    z=float(LAM)*float(t)
    p=[float(v) for v in p]
    total=[0.]*16
    w=exp(-z)
    for n in range(terms):
        for i,v in enumerate(p):total[i]+=w*v
        nxt=[0.]*16
        for i,pi in enumerate(p):
            for j,v in rows[i].items():nxt[j]+=pi*float(v)
        p=nxt
        w*=z/(n+1)
    if w>1e-14:raise RuntimeError('truncation insufficient')
    return total


def float_joint(a,m0,lag=LAG,d=1,contextual=True):
    rows=jump_rows(a,d=d,contextual=contextual)
    p1=float_propagate(prepared(m0),rows,T1)
    out={}
    for w in (0,1):
        p2=float_propagate(
            [v if STATES[i][3]==w else 0. for i,v in enumerate(p1)],
            rows,lag)
        for r in (0,1):
            out[(w,r)]=sum(v for i,v in enumerate(p2) if STATES[i][3]==r)
    return out


def float_result(lag=LAG):
    J={(a,m):float_joint(a,m,lag=lag) for a in (1,2) for m in (0,1)}
    p=lambda a,m:sum(J[(a,m)][(1,r)] for r in (0,1))
    d0=p(2,0)-p(1,0)
    d1=p(2,1)-p(1,1)
    q=d0/(d0-d1)
    A={}
    for a in (1,2):
        A[a]={cell:(1-q)*J[(a,0)][cell]+q*J[(a,1)][cell]
              for cell in product((0,1),repeat=2)}
    delta={cell:A[2][cell]-A[1][cell] for cell in A[1]}
    tv=sum(abs(v) for v in delta.values())/2
    final_tv=abs(sum(delta[(w,1)] for w in (0,1)))
    return q,A,delta,tv,final_tv


class TwoTimeWitnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qb,cls.dc=certified_joint_differences()
        cls.q,cls.A,cls.delta,cls.tv,cls.final_tv=float_result()

    def test_reversible_cnot_is_a_permutation(self):
        mapping={(s,w):(s,w^s[3]) for s in STATES for w in (0,1)}
        self.assertEqual(len(set(mapping.values())),32)
        for x,y in mapping.items():self.assertEqual(mapping[y],x)

    def test_first_marginal_is_blind(self):
        self.assertAlmostEqual(self.q,.6259219298579449,places=11)
        for a in (1,2):
            self.assertAlmostEqual(sum(self.A[a][(1,r)] for r in (0,1)),
                                   .2768079129519721,places=11)

    def test_q_has_rational_certificate(self):
        self.assertAlmostEqual(self.q,float((self.qb[0]+self.qb[1])/2),
                               places=12)
        self.assertLess(self.qb[1]-self.qb[0],F(1,10**20))

    def test_joint_signs_certified(self):
        self.assertLess(self.dc[(0,1)][1],0)
        self.assertLess(self.dc[(1,0)][1],0)
        self.assertGreater(self.dc[(0,0)][0],0)
        self.assertGreater(self.dc[(1,1)][0],0)

    def test_interval_contains_float_results(self):
        for cell,(lo,hi) in self.dc.items():
            self.assertLessEqual(float(lo),self.delta[cell]+1e-14)
            self.assertGreaterEqual(float(hi),self.delta[cell]-1e-14)

    def test_joint_strictly_better_than_final_marginal(self):
        self.assertAlmostEqual(self.tv,.000462745277659,delta=2e-12)
        self.assertAlmostEqual(self.final_tv,.000109928698128,delta=2e-12)
        self.assertGreater(self.tv/self.final_tv,4.2)

    def test_rational_joint_advantage_exceeds_fourfold(self):
        l01,u01=self.dc[(0,1)]
        l10,u10=self.dc[(1,0)]
        self.assertGreater(l01-u10,0)
        # Delta = [[x,-x],[-y,y]] exactly because first marginal is blind.
        self.assertGreater(-u01-u10,F(42,10)*(u01-l10))

    def test_probabilities_and_row_cancellation(self):
        for a in (1,2):
            self.assertAlmostEqual(sum(self.A[a].values()),1.,places=12)
            self.assertTrue(all(0<v<1 for v in self.A[a].values()))
        for w in (0,1):
            self.assertAlmostEqual(self.delta[(w,0)]+self.delta[(w,1)],
                                   0.,places=12)

    def test_independent_no_source_control(self):
        for m in (0,1):
            for kwargs in ({"d":0},{"contextual":False}):
                x,y=float_joint(1,m,**kwargs),float_joint(2,m,**kwargs)
                for cell in x:
                    self.assertAlmostEqual(x[cell],y[cell],delta=1e-13)
        self.assertNotEqual(float_joint(1,0),float_joint(2,0))

    def test_equal_time_witness_cannot_break_alias(self):
        q,A,delta,tv,final_tv=float_result(lag=F(0))
        self.assertAlmostEqual(tv,0.,delta=1e-12)
        for a in (1,2):
            self.assertAlmostEqual(A[a][(0,1)]+A[a][(1,0)],0.,
                                   delta=1e-12)


if __name__=='__main__':
    unittest.main(verbosity=2)
