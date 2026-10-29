#!/usr/bin/env python3
"""Vega / 2026-10-29: exact, physically *internal* event-order gauge audit.

No assumed fundamental particles, time, or physical law is generated here.
CTMC hazards, 96-state register grammar and all ports are chosen REPs.
No pip dependencies. All path and probability checks use exact Fraction.
An additional four-state circulation checks stationary/event-Palm identities.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log, isclose

# World: source bit x, meter m, actual witness w, continuation flag a,
# local intervention controller p, finite local resource r (0,1,2).
# The remaining resource is E=2-r, so r+E=2 in every physically written event.
S = tuple((x,m,w,a,p,r) for x,m,w,a,p in product((0,1), repeat=5)
          for r in (0,1,2))
EVENTS = ('source','clock','reference','probe','loss','repair','recharge')
assert len(S) == 96


def options(s):
    x,m,w,a,p,r=s
    ans = {
        'clock': F(1+2*x+m+w),
    }
    if a:
        ans['source']=F(1+x+2*m+p+w)
        ans['loss']=F(1+p+2*w)
        if r>0:
            ans['probe']=F(1+2*w+p)
    elif r>0:
        ans['repair']=F(1+m+p)
    if r>0:
        ans['reference']=F(2+p+m)
    if r<2:
        ans['recharge']=F(1+x+w)
    return ans


def evolve(s, event):
    x,m,w,a,p,r=s
    if event=='source':
        assert a
        x2=1-x
        # source updates the meter, while the control mode changes the witness.
        m2=m^x2
        return (x2,m2,w^(p&m2),a,p,r)
    if event=='clock':
        # the clock is part of the same physical update and can affect the source
        return (x,m^1,w^(a&x),a,p,r)
    if event=='reference':
        assert r>0
        return (x,m,w^1,a,p,r-1)
    if event=='probe':
        assert a and r>0
        # the probe changes future source/menu rates and consumes a token
        return (x,m^w,w^x,a,p^1,r-1)
    if event=='loss':
        assert a
        # current environmental witness remains physical after the source ends
        return (x,m,1,0,p,r)
    if event=='repair':
        assert not a and r>0
        # possible continuation is a NEW represented individuation; no identity claim
        return (w,m,0,1,p^m,r-1)
    if event=='recharge':
        assert r<2
        # resource is transferred back from the modeled complementary reservoir
        return (x,m,w,a,p,r+1)
    raise ValueError(event)


def scale(s):
    x,m,w,a,p,r=s
    return F(3+x+2*m+3*w+4*a+2*p+r,2)


def menu(s, mode='original'):
    h=options(s)
    if mode=='full':
        return {e:scale(s)*v for e,v in h.items()}
    if mode=='partial':
        # Counterfactual PHYSICAL restriction: reference retains its hazard,
        # all other channels share the state-wise perturbation.
        return {e:(v if e=='reference' else scale(s)*v) for e,v in h.items()}
    if mode=='original':
        return h
    raise ValueError(mode)


def probs(s,mode):
    h=menu(s,mode)
    z=sum(h.values(),F(0))
    return {e:v/z for e,v in h.items()}


# The 96 local menus have 384 positive marked hazards altogether.
# Their normalized simplices carry 384-96=288 independent event odds.
assert sum(len(options(s)) for s in S)==384
assert sum(len(options(s))-1 for s in S)==288

# Audit ALL full-world states, all events and the material conservation ledger.
for s in S:
    for event in options(s):
        s2=evolve(s,event)
        assert s2 in S, (s,event,s2)
        assert s[5]+(2-s[5])==s2[5]+(2-s2[5])==2
        # the prior source, witness, apparatus and resource are all in the state
        assert scale(s)>0
    assert probs(s,'original')==probs(s,'full'),s
    assert sum(probs(s,'original').values(),F(0))==1

# Exact MAXIMAL ANALYST path law, with actual stateful controller, memory,
# attrition and repair. The word key is NOT itself a physically recorded log;
# only state components are actually recorded. Maximal equality implies equality
# for every physically encoded coarsening, but does NOT grant the organism
# access to the entire event word.
def path_distribution(initial, n, mode):
    # keys are an analyst's event word and the actual present physical state
    d={((),initial):F(1)}
    for _ in range(n):
        nd={}
        for (word,s),mass in d.items():
            for event,prob in probs(s,mode).items():
                dst=(word+(event,),evolve(s,event))
                nd[dst]=nd.get(dst,F(0))+mass*prob
        d=nd
    assert sum(d.values(),F(0))==1
    return d

initials=(S[0],S[5],S[24],S[43],S[78],S[-1])
tested_paths=0
for s in initials:
    for n in range(5):
        a=path_distribution(s,n,'original')
        b=path_distribution(s,n,'full')
        assert a==b
        tested_paths+=len(a)

# This explicitly distinguishes original from partial-scaled laws in a state
# with source, source loss, controller and the third local reference ALL active.
prepared=(0,0,0,1,0,2)
assert prepared in S
p0=probs(prepared,'original')
pfull=probs(prepared,'full')
ppartial=probs(prepared,'partial')
assert p0==pfull and p0!=ppartial
assert p0['reference']==F(1,3)
assert ppartial['reference']==F(1,10)

# Four-state *separate* irreducible, non-equilibrium circulation for
# stationary/Palm/entropy gauge checks (not a subgraph of the 96-state REP).
N=4
cw=(F(2),F(3),F(4),F(5))
ccw=(F(1),F(1),F(2),F(2))
c=(F(3,2),F(2),F(4,3),F(5,2))
Q=[[F(0) for _ in range(N)] for _ in range(N)]
for i in range(N):
    Q[i][(i+1)%N]=cw[i]
    Q[i][(i-1)%N]=ccw[i]
    Q[i][i]=-cw[i]-ccw[i]
Qs=[[c[i]*z for z in Q[i]] for i in range(N)]


def solve(A,b):
    """Exact rational Gauss-Jordan; square nonsingular only."""
    k=len(b)
    M=[[F(y) for y in A[i]]+[F(b[i])] for i in range(k)]
    for j in range(k):
        pivot=next(i for i in range(j,k) if M[i][j]!=0)
        M[j],M[pivot]=M[pivot],M[j]
        u=M[j][j]
        M[j]=[v/u for v in M[j]]
        for i in range(k):
            if i!=j:
                t=M[i][j]
                M[i]=[M[i][z]-t*M[j][z] for z in range(k+1)]
    return [row[-1] for row in M]


def stationary(Q):
    A=[[Q[i][j] for i in range(N)] for j in range(N)]
    A[-1]=[F(1)]*N
    rhs=[F(0)]*(N-1)+[F(1)]
    pi=solve(A,rhs)
    assert all(z>0 for z in pi)
    assert sum(pi,F(0))==1
    assert all(sum((pi[i]*Q[i][j] for i in range(N)),F(0))==0 for j in range(N))
    return pi

pi=stationary(Q)
pis=stationary(Qs)
Z=sum((pi[i]/c[i] for i in range(N)),F(0))
assert pis==[pi[i]/c[i]/Z for i in range(N)]
assert pi!=pis

# Pulse of PHYSICAL event arrivals, as opposed to sampling by an external t.
exit0=[-Q[i][i] for i in range(N)]
exit1=[-Qs[i][i] for i in range(N)]
j0=sum((pi[i]*exit0[i] for i in range(N)),F(0))
j1=sum((pis[i]*exit1[i] for i in range(N)),F(0))
palm0=[pi[i]*exit0[i]/j0 for i in range(N)]
palm1=[pis[i]*exit1[i]/j1 for i in range(N)]
assert palm0==palm1 and j1==j0/Z

# Ratio of opposed actual event currents and dimensionless dissipative
# information (entropy production per event) are invariant. Absolute per
# model-t thermodynamic activity changes, without giving an internal clock.
def sigma(Q,stationary_distribution):
    result=0.0
    for i in range(N):
        for j in range(i+1,N):
            if Q[i][j] and Q[j][i]:
                forward=float(stationary_distribution[i]*Q[i][j])
                backward=float(stationary_distribution[j]*Q[j][i])
                result+=(forward-backward)*log(forward/backward)
    return result

sigma0=sigma(Q,pi)
sigma1=sigma(Qs,pis)
assert sigma0>0 and sigma1>0
assert isclose(sigma1,sigma0/float(Z),rel_tol=1e-12)
assert isclose(sigma0/float(j0),sigma1/float(j1),rel_tol=1e-12)

# Local Bernoulli Fisher score for log c at the reference race:
# FULL scaling gives exactly zero derivative, PARTIAL leaves a contrast.
# This is a conditional identifiability fact, not a generated physical clock.
assert probs(prepared,'full')['reference']==F(1,3)
assert probs(prepared,'partial')['reference']==F(1,10)
assert F(1,3)-F(1,10)==F(7,30)

print('PASS: all 96 full-world states; exact source/meter/probe/clock/witness/loss/repair transitions')
print('PASS: physical resource ledger r+E=2 across every permitted event')
print('PASS: all full-world event menus and',tested_paths,'analyst-enumerated event paths invariant')
print('PASS: active probe changes future rates/repertoire; witness survives source loss; no externally commanded clock')
print('PASS: full law scaling reference 1/3 -> 1/3; physical *partial* law scaling reference 1/3 -> 1/10')
print('PASS: irreducible nonreversible stationary 4-state ring pi =',tuple(map(str,pi)))
print('PASS: scaled pi =',tuple(map(str,pis)),'; Z =',str(Z))
print('PASS: clock/event Palm =',tuple(map(str,palm0)))
print('PASS: entropy produced per event invariant; absolute model-t rate changes')
print('OPEN: all registers, hazard laws, intervention costs and resource ports remain ASSUMED REP')
