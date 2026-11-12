"""R74V: finite reversible source/clock/ready-gate/flag with genuine bidirectional kinetic backaction.
All microstates, rates, clock and bath are REP, not GTRCM-GEN.
Standard library; rigorous uniformization signs for transient internal flag readout.
"""
from collections import deque
from fractions import Fraction as F
from functools import reduce
from math import comb, factorial, lcm
import unittest

STATES = tuple((k,c,d,w) for k in range(5) for c in range(3)
               for d in range(2) for w in range(3))
IX = {s:i for i,s in enumerate(STATES)}
START = IX[(0,0,0,0)]
LAMBDA = F(34)


def rates(variant, epsilon=10, kappa=2, eta=F(1,5), g=2, h=F(11,10)):
    """90-state reversible CTMC; w=0 unmarked, 1=R, 2=C; d=ready bit."""
    epsilon,kappa,eta,g,h = map(F,(epsilon,kappa,eta,g,h))
    if variant not in ('A','B') or min(epsilon,kappa,g,h)<=0 or eta<0:
        raise ValueError('invalid variant or rates')
    a = (F(1),)*4 if variant=='A' else (F(2),F(10,13),F(1),F(1))
    out=[]
    for k,c,d,w in STATES:
        f = (g if c==1 else 1)*(1+eta*d)*(F(1),F(3,2),F(5,4))[w]
        hf = h if k==1 else F(1)
        edges=[]
        if k<4: edges.append(((k+1,c,d,w), (4-k)*a[k]*f))
        if k>0: edges.append(((k-1,c,d,w), k*a[k-1]*f))
        if c<2: edges.append(((k,c+1,d,w), (2-c)*hf))
        if c>0: edges.append(((k,c-1,d,w), c*hf))
        edges.append(((k,c,1-d,w), kappa*(1+F(k+c,10))))
        if d==1:
            if k>=2 and w in (0,1): edges.append(((k,c,d,1-w),epsilon))
            if c>=2 and w in (0,2): edges.append(((k,c,d,2-w),epsilon))
        out.append({IX[t]:F(r) for t,r in edges})
    return out


def stationary():
    return [F(comb(4,k)*comb(2,c),384) for k,c,d,w in STATES]


def uniformization_pair(epsilon=10):
    a,b = rates('A',epsilon),rates('B',epsilon)
    exit_rates = [sum(row.values()) for rows in (a,b) for row in rows]
    if max(exit_rates)>LAMBDA: raise ValueError('uniformization rate too small')
    # Construct exact stochastic P = I + Q/LAMBDA for both laws.
    matrices=[]
    for rows in (a,b):
        P=[]
        for i,edges in enumerate(rows):
            p={j:r/LAMBDA for j,r in edges.items()}
            p[i]=1-sum(p.values())
            P.append(p)
        matrices.append(P)
    D=reduce(lcm,(v.denominator for P in matrices for row in P for v in row.values()),1)
    M=[tuple(tuple((j,int(v*D)) for j,v in row.items() if v) for row in P) for P in matrices]
    return D,M


def certified_difference(t, N, epsilon=10):
    """Return exact unnormalized truncated B-A and an absolute tail bound.
    Since e^(-lambda*t)>0, |sum-tail| < tail proves the probability sign.
    """
    t=F(t)
    if t<=0 or N<0 or LAMBDA*t>=N+2: raise ValueError('bad truncation')
    D,M=uniformization_pair(epsilon)
    v=[]
    for _ in range(2):
        x=[0]*len(STATES);x[START]=1;v.append(x)
    coeff=F(1);acc=F(0)
    for n in range(N+1):
        counts=[sum(x[i] for i,s in enumerate(STATES) if s[3]==1) for x in v]
        acc+=coeff*(counts[1]-counts[0])
        if n==N:break
        nxt=[]
        for x,rows in zip(v,M):
            y=[0]*len(STATES)
            for i,xi in enumerate(x):
                if xi:
                    for j,z in rows[i]:y[j]+=xi*z
            nxt.append(y)
        v=nxt
        coeff*=LAMBDA*t/(D*(n+1))
    x=LAMBDA*t
    first=x**(N+1)/factorial(N+1)
    tail=first/(1-x/F(N+2))
    return acc,tail


class R74VTests(unittest.TestCase):
    def test_full_90_state_detailed_balance_and_common_equilibrium(self):
        pi=stationary();self.assertEqual(sum(pi),1)
        for v in 'AB':
            q=rates(v)
            for i,edges in enumerate(q):
                for j,r in edges.items():
                    self.assertEqual(pi[i]*r,pi[j]*q[j][i])
            self.assertEqual(sum(pi[i] for i,s in enumerate(STATES) if s[3]==1),F(1,3))

    def test_irreducible_and_both_directions_of_gate_backaction(self):
        q=rates('A')
        reached={START};todo=deque([START])
        while todo:
            i=todo.popleft()
            for j in q[i]:
                if j not in reached:reached.add(j);todo.append(j)
        self.assertEqual(len(reached),90)
        # Gate readiness changes source kinetics; source state changes gate kinetics.
        self.assertNotEqual(q[IX[(0,0,0,0)]][IX[(1,0,0,0)]],q[IX[(0,0,1,0)]][IX[(1,0,1,0)]])
        self.assertNotEqual(q[IX[(0,0,0,0)]][IX[(0,0,1,0)]],q[IX[(1,0,0,0)]][IX[(1,0,1,0)]])
        # Flag itself changes subsequent source kinetics; and can be reset.
        self.assertNotEqual(q[IX[(2,0,1,0)]][IX[(3,0,1,0)]],q[IX[(2,0,1,1)]][IX[(3,0,1,1)]])
        self.assertEqual(q[IX[(2,0,1,0)]][IX[(2,0,1,1)]],q[IX[(2,0,1,1)]][IX[(2,0,1,0)]])

    def test_exact_finite_time_sign_reversal(self):
        early,te=certified_difference(F(3,10),100)
        late,tl=certified_difference(F(1),180)
        self.assertGreater(early,te)
        self.assertLess(late,-tl)

    def test_uniformization_is_stochastic(self):
        D,matrices=uniformization_pair()
        for P in matrices:
            for row in P:self.assertEqual(sum(v for j,v in row),D)

    def test_negative_controls(self):
        for args in [('A',0),('A',10,0),('A',10,2,-1),('X',10)]:
            with self.assertRaises(ValueError):rates(*args)
        with self.assertRaises(ValueError):certified_difference(1,1)
        with self.assertRaises(ValueError):uniformization_pair(1000)


if __name__=='__main__':
    unittest.main(verbosity=2)
