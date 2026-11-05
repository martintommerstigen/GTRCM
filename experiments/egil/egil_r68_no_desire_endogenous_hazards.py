#!/usr/bin/env python3
"""Egil R68: consequence-driven local change rates without objectives.

Martin GTRCM P1/P1a/P6/P7/P9: physics does not desire a state;
its consequences change the rates of the possibilities that follow.
Provenance: Andreas AB6 (endogenous Gamma), Kime R73 (the post-event
instrument matters), Eik R103 (hidden lifts), Egil R58-R67 -> R68.

Finite REPRESENTATION: three chosen binary coordinates on a directed ring,
chosen CTMC rates, chosen orientation and independent exponential clocks.
The physical world is not proved to be this system; no quantum, gravitation
or consciousness is derived here. Standard library only.
"""
from fractions import Fraction as F
from math import log
from itertools import permutations

N=3
STATES=tuple(range(1<<N))
DELTA=F(1,2)

def bit(x,i):
    return (x>>i)&1

def local_rate(x,i,delta=DELTA):
    # Consequence-conditioned hazard: event i changes its rate and that
    # of predecessor i-1 by altering two neighbor comparisons.
    equal=bit(x,i)==bit(x,(i+1)%N)
    return F(1)+(delta if equal else -delta)

def generator(delta=DELTA):
    q={}
    for x in STATES:
        row={y:F(0) for y in STATES}
        for i in range(N):
            row[x^(1<<i)]=local_rate(x,i,delta)
        row[x]=-sum((row[y] for y in STATES if y!=x),F(0))
        q[x]=row
    return q

def stationary(delta=DELTA):
    # A derived stationary solution for two permutation-orbit classes.
    # Special 000/111 have a=(1-d)/(4(2+d)), others b=(1+d)/(4(2+d)).
    a=(F(1)-delta)/(4*(2+delta))
    b=(F(1)+delta)/(4*(2+delta))
    p={x:(a if x in (0,7) else b) for x in STATES}
    assert sum(p.values(),F(0))==1
    return p

def reverse(q,p):
    qrev={}
    for x in STATES:
        row={y:F(0) for y in STATES}
        for y in STATES:
            if x!=y:
                row[y]=p[y]*q[y][x]/p[x]
        row[x]=-sum((row[y] for y in STATES if y!=x),F(0))
        qrev[x]=row
    return qrev

def midpoint(a,b):
    return {x:{y:(a[x][y]+b[x][y])/2 for y in STATES}
            for x in STATES}

def flux(q,p,x,y):
    return p[x]*q[x][y]-p[y]*q[y][x]

def unordered_traffic(q,p,x,y):
    return p[x]*q[x][y]+p[y]*q[y][x]

def stationary_check(q,p):
    for x in STATES:
        assert sum((p[y]*q[y][x] for y in STATES),F(0))==0
        assert sum(q[x].values(),F(0))==0
        assert all(q[x][y]>=0 for y in STATES if y!=x)

def oriented_entropy_production(q,p):
    total=0.
    for x in STATES:
        for y in STATES:
            if y<=x or q[x][y]==0:
                continue
            forward=p[x]*q[x][y]
            backward=p[y]*q[y][x]
            assert forward>0 and backward>0
            total+=float(forward-backward)*log(float(forward/backward))
    return total

def relabel(x,perm):
    result=0
    for old,new in enumerate(perm):
        result|=bit(x,old)<<new
    return result

def relabel_generator(q,perm):
    return {relabel(x,perm):
            {relabel(y,perm):q[x][y] for y in STATES}
            for x in STATES}

def event_rate_feedback_check(q):
    checked=0
    for x in STATES:
        for i in range(N):
            y=x^(1<<i)
            assert q[x][y]>0
            changed={j for j in range(N) if local_rate(x,j)!=local_rate(y,j)}
            assert changed=={i,(i-1)%N},(x,i,changed)
            assert local_rate(x,(i+1)%N)==local_rate(y,(i+1)%N)
            checked+=1
    return checked

def all_observation_equivalences(q,p,qr,qs):
    # Two opposite irreversible fluxes and detailed-balance symmetrization
    # are identical under many static tests, yet DIFFER when observing
    # ORDERED physical consequences.
    families=(q,qr,qs)
    for f in families:
        stationary_check(f,p)
    for x in STATES:
        for y in STATES:
            if y>x:
                expected=unordered_traffic(q,p,x,y)
                for f in families[1:]:
                    assert unordered_traffic(f,p,x,y)==expected
                assert flux(qr,p,x,y)==-flux(q,p,x,y)
                assert flux(qs,p,x,y)==0
        for f in families[1:]:
            assert f[x][x]==q[x][x]     # same escape hazards
        assert sum((f[x][y] for y in STATES if y!=x),F(0))== -q[x][x]
    # Therefore a static observer sees identical occupancies, escape rates
    # and unordered edge traffics for three distinct dynamics.
    assert q!=qr and q!=qs and qr!=qs

def main():
    q=generator()
    p=stationary()
    qr=reverse(q,p)
    qs=midpoint(q,qr)
    assert event_rate_feedback_check(q)==24
    all_observation_equivalences(q,p,qr,qs)
    avg_activity=sum((-p[x]*q[x][x] for x in STATES),F(0))
    assert avg_activity==F(27,10)
    epr=oriented_entropy_production(q,p)
    epr_rev=oriented_entropy_production(qr,p)
    epr_sym=oriented_entropy_production(qs,p)
    assert abs(epr-0.9*log(3))<1e-12
    assert abs(epr_rev-epr)<1e-12
    assert abs(epr_sym)<1e-12
    print("24/24 actual local flips change their own and predecessor "
          "event hazards PASS")
    print("Three distinct K: SAME stationary distribution, escape hazards, "
          "and undirected edge traffics PASS")
    print(f"Constant stationary occupancy P000=P111={p[0]}, "
          f"each mixed={p[1]}")
    print(f"Stationary mean events per unit time={avg_activity} >0")
    print(f"Forward nonequilibrium entropy production={epr:.12f}")
    print(f"Time-reversed process entropy production={epr_rev:.12f}")
    print(f"Current-cancelled process entropy production={epr_sym:.12f}")
    # A chiral difference cannot be asserted without physically identifying
    # an orientation. Mirror relabeling of the ring is a representation change.
    mirror=(0,2,1)
    reflected=relabel_generator(q,mirror)
    # Reflection does not directly generate the *time reversed CTMC* due
    # to p-dependence; check only its distinct flux vs qs.
    assert reflected!=qs
    print("Gauge warning: no orientation-free 'forward' sign is derived; "
          "absolute nonzero vs zero current is operational.")
    print("Stationarity is not no change; a steady-state law can carry "
          "nonzero event flow and state-dependent event-rate changes.")
    print("NEG three distinct dynamic laws pass all static tests: "
          "no teleological actual K selected.")
    print("ALL R68 CHECKS PASS")

if __name__=="__main__":
    main()
