"""R82V: reversible clock-gated witness in R80V's reader-blind preparation.

REP: original 16-state source/clock/register/SWAP-reader CTMC plus w.
Contact: w toggles at rate 1 iff c=r=1; reverse transition has
identical rate. No externally scheduled CNOT is applied.
DER: at t=1, q* makes r blind to a=1 vs a=2, while (w,r) differs.
NEG/OPEN: preparation, kinetic rates, time and final readout remain
assumed. Detailed balance is not a thermodynamic reset/energy proof.
"""
from fractions import Fraction as F
from itertools import product
from math import exp
import unittest

S = tuple(product((0, 1), repeat=5))
IDX = {s: i for i, s in enumerate(S)}
L = F(5)
T = F(1)


def transitions(s, a, witness_rate=1, contextual=True, gate=True):
    k,c,m,r,w = s
    out = [((1-k,c,m,r,w), F(a)),
           ((k,1-c,m ^ (k if contextual else 1),r,w), F(1))]
    if m != r:
        out.append(((k,c,r,m,w), F(1)))
    if gate and c == 1 and r == 1 and witness_rate:
        out.append(((k,c,m,r,1-w), F(witness_rate)))
    return out


def rows(a, witness_rate=1, contextual=True, gate=True):
    if a not in (1,2) or witness_rate not in (0,1):
        raise ValueError('certificate restricted to a=1,2 and witness rate=0,1')
    ans=[]
    for s in S:
        trans=transitions(s,a,witness_rate,contextual,gate)
        total=sum((v for _,v in trans),F(0))
        row={IDX[s]:1-total/L}
        for target,rate in trans:
            j=IDX[target]
            row[j]=row.get(j,F(0))+rate/L
        assert min(row.values())>=0 and sum(row.values())==1
        ans.append(row)
    return tuple(ans)


def prepare(m0):
    return [F(1,4) if m==m0 and r==0 and w==0 else F(0)
            for k,c,m,r,w in S]


def step(p, transition_rows):
    out=[F(0)]*len(S)
    for i,v in enumerate(p):
        if v:
            for j,pij in transition_rows[i].items():
                out[j]+=v*pij
    return out


def poisson_poly(p, transition_rows, z=L*T, N=80):
    """Positive unnormalised Poisson polynomial with upper tail bound."""
    out=[F(0)]*len(S)
    weight=F(1)
    for n in range(N+1):
        for i,v in enumerate(p):
            out[i]+=weight*v
        p=step(p,transition_rows)
        weight*=z/F(n+1)
    assert z<N+2
    tail=weight/(1-z/F(N+2))
    return out,tail


def exp_minus_interval(z=L*T,N=100):
    assert N%2==0 and z>0
    term=acc=F(1)
    hi=lo=None
    for n in range(1,N+2):
        term*=-z/F(n)
        acc+=term
        if n==N:hi=acc
        if n==N+1:lo=acc
    assert 0<lo<hi
    return lo,hi


def joint_certificate(a,m0,**kwargs):
    poly,tail=poisson_poly(prepare(m0),rows(a,**kwargs))
    elo,ehi=exp_minus_interval()
    out={}
    for w,r in product((0,1),repeat=2):
        v=sum(poly[i] for i,s in enumerate(S) if s[3]==r and s[4]==w)
        out[(w,r)]=(elo*v,ehi*v+tail)
    return out


def blind_q_certificate(certs):
    """q* from exact reader marginals; witness cannot affect (k,c,m,r)."""
    def contrast(m):
        lo1=sum(certs[(1,m)][(w,1)][0] for w in (0,1))
        hi1=sum(certs[(1,m)][(w,1)][1] for w in (0,1))
        lo2=sum(certs[(2,m)][(w,1)][0] for w in (0,1))
        hi2=sum(certs[(2,m)][(w,1)][1] for w in (0,1))
        return lo2-hi1,hi2-lo1
    l0,u0=contrast(0)
    l1,u1=contrast(1)
    assert l0>0 and u1<0
    return l0/(l0-l1),u0/(u0-u1)


def mixed_interval(certs,a,cell,qbounds):
    loq,hiq=qbounds
    l0,u0=certs[(a,0)][cell]
    l1,u1=certs[(a,1)][cell]
    return (min((1-q)*l0+q*l1 for q in (loq,hiq)),
            max((1-q)*u0+q*u1 for q in (loq,hiq)))


def certify():
    certs={(a,m):joint_certificate(a,m) for a in (1,2) for m in (0,1)}
    qb=blind_q_certificate(certs)
    diff={}
    for cell in product((0,1),repeat=2):
        l1,u1=mixed_interval(certs,1,cell,qb)
        l2,u2=mixed_interval(certs,2,cell,qb)
        diff[cell]=(l2-u1,u2-l1)
    assert diff[(0,0)][0]>0 and diff[(1,1)][0]>0
    assert diff[(0,1)][1]<0 and diff[(1,0)][1]<0
    tv_lower=(diff[(0,0)][0]-diff[(0,1)][1]
              -diff[(1,0)][1]+diff[(1,1)][0])/2
    assert tv_lower>F(2,10000)
    return qb,diff,tv_lower


def float_propagate(p,transition_rows,t=1,N=110):
    z=float(L)*t
    p=[float(v) for v in p]
    out=[0.]*len(S)
    weight=exp(-z)
    for n in range(N):
        for i,v in enumerate(p):out[i]+=weight*v
        nxt=[0.]*len(S)
        for i,v in enumerate(p):
            if v:
                for j,pij in transition_rows[i].items():
                    nxt[j]+=v*float(pij)
        p=nxt
        weight*=z/(n+1)
    assert weight<1e-14
    return out


def float_joint(a,m0,**kwargs):
    p=float_propagate(prepare(m0),rows(a,**kwargs))
    return {(w,r):sum(p[i] for i,s in enumerate(S) if s[3]==r and s[4]==w)
            for w,r in product((0,1),repeat=2)}


def numerical(q=None,**kwargs):
    J={(a,m):float_joint(a,m,**kwargs) for a in (1,2) for m in (0,1)}
    if q is None:
        p=lambda a,m:sum(J[(a,m)][(w,1)] for w in (0,1))
        d0=p(2,0)-p(1,0)
        d1=p(2,1)-p(1,1)
        q=d0/(d0-d1)
    mix={a:{cell:(1-q)*J[(a,0)][cell]+q*J[(a,1)][cell]
            for cell in product((0,1),repeat=2)} for a in (1,2)}
    D={cell:mix[2][cell]-mix[1][cell] for cell in mix[1]}
    tv=sum(abs(v) for v in D.values())/2
    rtv=abs(D[(0,1)]+D[(1,1)])
    return q,mix,D,tv,rtv


class AutonomousWitnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qbounds,cls.bounds,cls.tv_bound=certify()
        cls.q,cls.mix,cls.diff,cls.tv,cls.rtv=numerical()

    def test_detailed_balance_and_uniform_stationary(self):
        for a in (1,2):
            edge={}
            for s in S:
                for dest,rate in transitions(s,a):edge[(s,dest)]=rate
            for (s,dest),rate in edge.items():
                self.assertEqual(rate,edge[(dest,s)])
            self.assertEqual(len(rows(a)),32)

    def test_witness_contact_has_no_external_trigger(self):
        for s in S:
            new=[t for t,v in transitions(s,1) if t[4]!=s[4]]
            self.assertEqual(len(new),int(s[1]==1 and s[3]==1))

    def test_original_reader_marginal_exactly_preserved(self):
        # Aggregate witness states; compare with independently built 16-state P.
        for a in (1,2):
            full=rows(a)
            for s in S:
                k,c,m,r,w=s
                old={}
                events=[((1-k,c,m,r),F(a)),
                        ((k,1-c,m^k,r),F(1))]
                if m!=r:events.append(((k,c,r,m),F(1)))
                old[(k,c,m,r)]=1-sum(v for _,v in events)/L
                for dest,v in events:old[dest]=old.get(dest,F(0))+v/L
                for dest,expected in old.items():
                    actual=sum(v for jj,v in full[IDX[s]].items() if S[jj][:4]==dest)
                    self.assertEqual(actual,expected)

    def test_blind_q_same_as_r80(self):
        self.assertAlmostEqual(self.q,.625921929857945,places=11)
        self.assertLess(self.qbounds[1]-self.qbounds[0],F(1,10**20))
        self.assertAlmostEqual(self.rtv,0.,delta=1e-12)

    def test_positive_joint_contrast_certified(self):
        self.assertGreater(self.tv_bound,F(2,10000))
        self.assertAlmostEqual(self.tv,.000205944403742,delta=2e-12)
        for cell,(lo,hi) in self.bounds.items():
            self.assertLessEqual(float(lo),self.diff[cell]+1e-13)
            self.assertGreaterEqual(float(hi),self.diff[cell]-1e-13)

    def test_pair_is_strictly_more_informative(self):
        self.assertGreater(self.tv,0.0002)
        self.assertLess(self.rtv,1e-12)

    def test_no_witness_contact_control(self):
        q,_,D,tv,rtv=numerical(witness_rate=0)
        self.assertLess(tv,1e-12)
        self.assertLess(rtv,1e-12)

    def test_source_independent_clock_control(self):
        for m in (0,1):
            A=float_joint(1,m,contextual=False)
            B=float_joint(2,m,contextual=False)
            for cell in A:
                self.assertAlmostEqual(A[cell],B[cell],delta=1e-12)

    def test_independent_feynman_kac_parity(self):
        # Separate 16-state tilted substochastic kernel reproduces
        # the 32-state witness parity (occupation-time Feynman-Kac).
        s4=tuple(product((0,1),repeat=4))
        ix={s:i for i,s in enumerate(s4)}
        for a in (1,2):
            tilted=[]
            for k,c,m,r in s4:
                events=[((1-k,c,m,r),a),((k,1-c,m^k,r),1)]
                if m!=r:events.append(((k,c,r,m),1))
                killing=2*int(c==1 and r==1)
                row={ix[(k,c,m,r)]:1-(sum(v for _,v in events)+killing)/6}
                for dest,rate in events:
                    j=ix[dest]
                    row[j]=row.get(j,0)+rate/6
                self.assertTrue(all(v>=0 for v in row.values()))
                tilted.append(row)
            p=[((1-self.q) if m==0 else self.q)/4 if r==0 else 0.
               for k,c,m,r in s4]
            total=[0.]*16
            weight=exp(-6.)
            for n in range(110):
                for i,v in enumerate(p):total[i]+=weight*v
                nxt=[0.]*16
                for i,pi in enumerate(p):
                    for j,v in tilted[i].items():nxt[j]+=pi*v
                p=nxt
                weight*=6./(n+1)
            for r in (0,1):
                h=sum(v for i,v in enumerate(total) if s4[i][3]==r)
                joint=self.mix[a]
                witness_parity=joint[(0,r)]-joint[(1,r)]
                self.assertAlmostEqual(h,witness_parity,delta=1e-12)

    def test_initial_blank_witness(self):
        for m in (0,1):
            self.assertEqual(sum(prepare(m)),1)
            self.assertTrue(all(prepare(m)[i]==0 for i,s in enumerate(S) if s[4]))

if __name__=='__main__':
    unittest.main(verbosity=2)
