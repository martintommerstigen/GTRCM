#!/usr/bin/env python3
"""Kaja Rolf — Staticity as regime/probe-specific invariance.
All matrices, states, indices and inputs are REP, not ontological GEN.
Python standard library only; exact Fractions for algebraic checks.
"""
from fractions import Fraction as F
from math import gcd, log
from itertools import product


def mat_vec_left(v, m):
    return tuple(sum(v[i]*m[i][j] for i in range(len(v))) for j in range(len(v)))


def ring_transition(p):
    q=1-p
    m=[[F(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        m[i][(i+1)%3]=p
        m[i][(i-1)%3]=q
    return tuple(tuple(r) for r in m)


def static_distribution_and_current():
    pi=(F(1,3),)*3
    biased=ring_transition(F(3,4))
    reversible=ring_transition(F(1,2))
    for p in (biased,reversible):
        assert mat_vec_left(pi,p)==pi
    J=pi[0]*biased[0][1]-pi[1]*biased[1][0]
    assert J==F(1,6)
    assert pi[0]*reversible[0][1]-pi[1]*reversible[1][0]==0
    sigma=3*float(J)*log(F(3,1))
    assert abs(sigma-.5*log(3))<1.e-14
    assert biased[0][1]==F(3,4) and reversible[0][1]==F(1,2)
    assert all(pi[i]==F(1,3) for i in range(3))
    print('R1 same stationary pi, different circulation: J=',J,'entropy rate=',round(sigma,12))


def stroboscopic_alias():
    L=6
    for k in range(1,19):
        states=[(k*n)%L for n in range(18)]
        period=L//gcd(L,k)
        assert len(set(states))==period
        assert states[0]==states[period]
    assert len(set((n*6)%L for n in range(100)))==1
    assert len(set((n*2)%L for n in range(100)))==3
    assert len(set((n*1)%L for n in range(100)))==6
    assert len(set((n*2)%L%2 for n in range(100)))==1
    print('R2 6-cycle: sampling periods k=1,2,6 give observed state periods 6,3,1')


def balanced_traffic():
    a,b=F(1),F(0)
    history=[]
    for n in range(12):
        history.append((a,b))
        assert a+b==1
        a,b=b,a
    assert len(set(history))==2
    assert all(history[i]!=history[i+1] for i in range(11))
    print('R3 total conserved while microscopic occupation changes 11/11 steps')


def two_kernels():
    A=[(F(1,10),F(1,3)), (F(1,10),F(2,3))]
    B=[(F(3,80),F(1,4)), (F(1,8),F(1,2)), (F(3,80),F(3,4))]
    def kval(terms,j):return sum(w*r**j for w,r in terms)
    assert kval(A,0)==kval(B,0)==F(1,5)
    assert kval(A,1)==kval(B,1)==F(1,10)
    def gain(terms):return sum(w/(1-r) for w,r in terms)
    assert gain(A)==gain(B)==F(9,20)
    assert kval(A,2)-kval(B,2)==F(1,1152)
    def response(terms,N=13):
        xs=[F(0)]
        for n in range(N):
            u=F(1) if n==0 else F(0)
            xn=F(1,4)*xs[n]+sum(kval(terms,j)*xs[n-1-j] for j in range(n))+u
            xs.append(xn)
        return xs
    a=response(A);b=response(B)
    assert a[:5]==b[:5]
    assert a[5]-b[5]==F(1,1152)
    assert a[6]!=b[6]
    print('R4 same static gain and first transient responses; x5 difference:',a[5]-b[5])


def delayed_feedback():
    eps=F(1,7)
    def output(u,n,delay):
        z=lambda t: u.get(t,F(0))
        return z(n)+eps*(z(n-(delay+1))-z(n-(delay+2)))
    for delay in [1,2,4,8,13]:
        for inp in product([F(0),F(1)], repeat=min(delay+1,8)):
            u={n:v for n,v in enumerate(inp)}
            assert all(output(u,t,delay)==u.get(t,F(0)) for t in range(delay+1))
        pulse={0:F(1)}
        assert output(pulse,delay+1,delay)==eps
        assert output(pulse,delay+2,delay)==-eps
        constant={n:F(2) for n in range(-100,101)}
        assert all(output(constant,t,delay)==F(2) for t in range(10))
    print('R5 no finite observation horizon rules out arbitrarily delayed transient; identical constant response')


def operative_staticity():
    states=list(product((0,1),repeat=2))
    P=lambda x: (x[0],x[1]^x[0])
    M=lambda x: (x[0]^x[1],x[1])
    obs=lambda x:x[0]
    assert all(obs(P(s))==obs(s) for s in states)
    assert obs(M((0,1)))!=obs((0,1))
    assert all(P(P(s))==s for s in states)
    print('R6 invariant for chosen actual operation P, but not accessible alternative M')


def identical_observations_not_hidden_stasis():
    fixed=[1]*9
    rotating=[(n%3) for n in range(9)]
    read=lambda _: 1
    assert [read(z) for z in rotating]==fixed
    assert len(set(rotating))==3
    print('R7 constant observation is consistent with either latent cycle or static model')


if __name__=='__main__':
    static_distribution_and_current()
    stroboscopic_alias()
    balanced_traffic()
    two_kernels()
    delayed_feedback()
    operative_staticity()
    identical_observations_not_hidden_stasis()
    print('ALL SEVEN EXACT GTRCM REPRESENTATIONAL CONTROLS PASSED')
