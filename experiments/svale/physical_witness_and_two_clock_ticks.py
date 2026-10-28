#!/usr/bin/env python3
"""Svale / GTRCM: finite resource-carrying physical witness and internal clock.

All states, hazards, event types and clock rates are REP, not a GTRCM GEN.
The source's cessation is not the cessation of relationing: its occupancy
token is carried by the represented environment after termination.
Exact resolvent and independent full-state absorbing-CTMC calculations.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
import math
import random
import sympy as sp

A, M, D = 0, 1, 2
LABELS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def microscopic_rates(state, death, erasure, contact):
    if state == A:
        return [(M, contact*death), (D, (1-contact)*death)]
    if state == M:
        return [(D, erasure)]
    return []


def source_generator(death, erasure, contact):
    return sp.Matrix([
        [-death, contact*death, (1-contact)*death],
        [0, -erasure, erasure],
        [0, 0, 0],
    ])


def clock_rates(clock, feedback):
    return [clock, clock*(1+feedback), clock]


def snapshot_kernel(death, erasure, contact, clock, feedback=sp.Integer(0)):
    """One actual clock tick: source can terminate, marker can erase."""
    Q = source_generator(death, erasure, contact)
    L = sp.diag(*clock_rates(clock, feedback))
    return sp.simplify((L-Q).inv()*L)


def statistics_by_resolvent(death, erasure, contact, clock, feedback=sp.Integer(0)):
    P = snapshot_kernel(death, erasure, contact, clock, feedback)
    first = sp.Matrix([[1,0,0]])*P
    second = first*P
    joint = {}
    for b1,b2 in LABELS:
        mask = sp.diag(*[int((s == M)==bool(b1)) for s in (A,M,D)])
        mask2 = sp.diag(*[int((s == M)==bool(b2)) for s in (A,M,D)])
        joint[(b1,b2)] = sp.simplify((first*mask*P*mask2*sp.ones(3,1))[0])
    return {
        "first": sp.simplify(first[0,1]),
        "second": sp.simplify(second[0,1]),
        "joint11": joint[(1,1)],
        "joint": joint,
    }


def statistics_by_absorbing_generator(death, erasure, contact, clock, feedback=sp.Integer(0)):
    """Independent full 9-state physical-source/clock/memory computation."""
    states = [(0,s,None) for s in (A,M,D)] + [
        (1,s,b1) for b1 in (0,1) for s in (A,M,D)
    ]
    ix = {x:i for i,x in enumerate(states)}
    T = sp.zeros(9)
    B = sp.zeros(9,4)
    tick = clock_rates(clock, feedback)
    for i,(phase,state,b1) in enumerate(states):
        fuel = 3-phase-int(state==M)
        source_live = int(state==A)
        environment = 1-source_live
        total = fuel + phase + int(state==M) + source_live + environment
        assert total == 4 and fuel >= 1
        for next_s,rate in microscopic_rates(state,death,erasure,contact):
            j=ix[(phase,next_s,b1)]
            T[i,j] += rate
            T[i,i] -= rate
        cr=tick[state]
        if phase==0:
            target=(1,state,int(state==M))
            T[i,ix[target]] += cr
        else:
            outcome=(b1,int(state==M))
            B[i,LABELS.index(outcome)] += cr
        T[i,i] -= cr
    assert all(sum(T.row(i))+sum(B.row(i)) == 0 for i in range(9))
    ans=((-T).inv()*B)
    return {key:sp.simplify(ans[0,i]) for i,key in enumerate(LABELS)}


def sample_one(death, erasure, contact, clock, feedback, rng):
    """Physical event race, with no outsider deciding source/record outcomes."""
    state=A
    phase=0
    records=[]
    while phase<2:
        events=[("source",ns,float(rate)) for ns,rate in microscopic_rates(
            state,death,erasure,contact)]
        events.append(("clock",None,float(clock_rates(clock,feedback)[state])))
        total=sum(rate for _,_,rate in events)
        u=rng.random()*total
        for typ,nxt,rate in events:
            u-=rate
            if u<0:
                if typ=="clock":
                    records.append(int(state==M))
                    phase+=1
                else:
                    state=nxt
                break
    assert len(records)==2
    return tuple(records)


def require_equal(a,b,name):
    assert sp.simplify(a-b)==0,(name,a,b)


def main():
    death, erasure, contact, clock=sp.symbols("d e p k",positive=True)
    one=sp.Integer(1)
    raw=statistics_by_resolvent(death,erasure,contact,clock)
    m1=contact*death*clock/((clock+death)*(clock+erasure))
    m2=contact*death*clock**2*(2*clock+death+erasure)/(
        (clock+death)**2*(clock+erasure)**2)
    j11=m1*clock/(clock+erasure)
    for name,formula in [("first",m1),("second",m2),("joint11",j11)]:
        require_equal(raw[name],formula,name+" analytic")
    require_equal(sum(raw["joint"].values()),1,"total probability")
    require_equal(sum(v for (x,y),v in raw["joint"].items() if x==1),m1,"first marginal")
    require_equal(sum(v for (x,y),v in raw["joint"].items() if y==1),m2,"second marginal")

    # Recover only rates relative to the physically prepared clock rate.
    f, sec, j=sp.symbols("f sec j",positive=True)
    ratio=sec/f
    mark_survival=j/f
    reconstructed_erasure=clock*(1/mark_survival-1)
    k_plus_erasure=clock+reconstructed_erasure
    k_plus_death=clock*k_plus_erasure/(ratio*k_plus_erasure-clock)
    reconstructed_death=k_plus_death-clock
    reconstructed_contact=f*k_plus_death*k_plus_erasure/(reconstructed_death*clock)
    substitutions={f:m1, sec:m2, j:j11}
    for val,original,name in [
        (reconstructed_death,death,"source hazard"),
        (reconstructed_erasure,erasure,"marker decay"),
        (reconstructed_contact,contact,"contact efficiency")]:
        require_equal(sp.cancel(val.subs(substitutions)),original,"inversion: "+name)

    cases=[
        {"name":"law_A","d":one,"e":2*one,"p":sp.Rational(1,2)},
        {"name":"law_B","d":2*one,"e":one,"p":sp.Rational(1,4)}
    ]
    results={}
    for feedback in (0,1):
        for c in cases:
            name=c["name"]
            d,e,p=c["d"],c["e"],c["p"]
            analytic=statistics_by_resolvent(d,e,p,one,sp.Integer(feedback))
            exact=statistics_by_absorbing_generator(d,e,p,one,sp.Integer(feedback))
            for key in LABELS:
                require_equal(analytic["joint"][key],exact[key],
                              "full physical generator "+name+str(feedback)+str(key))
            results[f"{name}_feedback_{feedback}"]={
                "first":str(analytic["first"]),
                "second":str(analytic["second"]),
                "joint11":str(analytic["joint11"]),
                "joint":{str(k):str(v) for k,v in analytic["joint"].items()},
                "source_survival_at_log2":str(sp.Rational(1,2)**d),
            }
        a=results[f"law_A_feedback_{feedback}"]
        b=results[f"law_B_feedback_{feedback}"]
        if feedback==0:
            assert a["first"]==b["first"]=="1/12"
            assert a["second"]==b["second"]=="5/72"
            assert a["joint11"]=="1/36" and b["joint11"]=="1/24"
        else:
            assert a["first"]=="1/8" and b["first"]=="1/9"

    # Check that marginal equality persists for arbitrarily many independent
    # one-time clock readings at any of the same clock rates, not joint sampling.
    for k in (sp.Rational(1,3),one,2*one,7*one):
        for n in range(1,9):
            u=(sp.Matrix([[1,0,0]])*snapshot_kernel(one,2,sp.Rational(1,2),k)**n)[0,1]
            v=(sp.Matrix([[1,0,0]])*snapshot_kernel(2,one,sp.Rational(1,4),k)**n)[0,1]
            require_equal(u,v,"all single-tick marginals: n="+str(n))
    # Monte Carlo is independent of both exact matrix computations.
    N=120000
    for feedback in (0,1):
        for c in cases:
            rng=random.Random(260280+feedback*11+int(c["d"]))
            count=Counter(sample_one(float(c["d"]),float(c["e"]),
                          float(c["p"]),1.0,float(feedback),rng) for _ in range(N))
            expected=results[f'{c["name"]}_feedback_{feedback}']["joint"]
            for k in LABELS:
                prob=float(sp.Rational(expected[str(k)]))
                observed=count[k]/N
                # Conservative 7 sigma + discreteness.
                allowed=7*math.sqrt(max(prob*(1-prob),1e-6)/N)+1/N
                assert abs(observed-prob)<allowed,(c["name"],feedback,k,observed,prob)
            results[f'{c["name"]}_feedback_{feedback}']["monte_carlo"]={
                str(k):count[k] for k in LABELS
            }

    # The recorder is not an externally reading observer: physical mark
    # writes and clock ticks each require local fuel; all allowed reachable
    # states respect F+physical_mark+clock_marks+source+environment=4.
    print("PASS: symbolic physical witness, memory, internal clock")
    print("PASS: entire 9-state absorbing generators independently match resolvents")
    print("PASS: exact reconstruction from two-tick joint observations")
    print("PASS: 32 higher-tick isolated marginals remain aliased")
    print("PASS: feedback changes first physical-tick response")
    print("PASS: four independent 120,000-path stochastic holdouts")
    print(json.dumps(results,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
