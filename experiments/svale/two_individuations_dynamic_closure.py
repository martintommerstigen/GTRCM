#!/usr/bin/env python3
"""Svale / GTRCM: simultaneous individuations and necessary dynamic closure.

Exact finite CTMC counterexample plus a physically represented two-tick recorder.
Each individual binary view is autonomously Markov; their joint coarse view
is not. A stable algebra of all dynamically effective present differences
must include the hidden context. All bits, exponential rates, contact rules
and record resources are chosen REP, not generation of physical laws.
"""
from __future__ import annotations

from collections import Counter
import itertools
import json
import math
import random

import sympy as sp

STATES = list(itertools.product((0, 1), repeat=3))  # (a,b,h)
INDEX = {state: i for i, state in enumerate(STATES)}
KAPPA = sp.Integer(1)
RHO = sp.Rational(1,2)


def make_generator(rho=RHO):
    Q = sp.zeros(8)
    for i,(a,b,h) in enumerate(STATES):
        edges = [
            ((1-a,b,h),sp.Integer(1-h)),    # a-only
            ((a,1-b,h),sp.Integer(1-h)),    # b-only
            ((1-a,1-b,h),sp.Integer(h)),    # simultaneous, locally common
            ((a,b,1-h),rho),                # evolving hidden context
        ]
        for dest,rate in edges:
            if rate:
                Q[i,INDEX[dest]] += rate
                Q[i,i] -= rate
    assert all(sum(Q.row(i))==0 for i in range(8))
    assert Q==Q.T  # complete closed source is reversible under uniform weights
    assert all(Q[i,j]>=0 for i in range(8) for j in range(8) if i!=j)
    return Q


def view_vector(mask):
    return sp.Matrix([mask(s) for s in STATES])


def strong_lumping_rates(Q,projection):
    out={}
    for v in set(projection(state) for state in STATES):
        rows=[i for i,state in enumerate(STATES) if projection(state)==v]
        distributions=[]
        for i in rows:
            d={}
            for u in set(projection(state) for state in STATES):
                if u!=v:
                    d[u]=sp.simplify(sum(Q[i,j] for j,state in enumerate(STATES)
                                           if projection(state)==u))
            distributions.append(d)
        out[str(v)]=distributions
    return out


def rank_of(columns):
    return sp.Matrix.hstack(*columns).rank()


def closure_test(Q):
    one=view_vector(lambda _:1)
    a=view_vector(lambda v:(-1)**v[0])
    b=view_vector(lambda v:(-1)**v[1])
    ab=sp.matrix_multiply_elementwise(a,b)
    z=view_vector(lambda v:(-1)**v[2])
    abz=sp.matrix_multiply_elementwise(ab,z)
    initial=[one,a,b,ab]
    assert rank_of(initial)==4
    linear=list(initial)
    while True:
        old=len(linear)
        for x in list(linear):
            v=Q*x
            if rank_of(linear+[v])>len(linear):
                linear.append(v)
        if len(linear)==old: break
    assert len(linear)==5
    assert rank_of(linear+[abz])==5

    # A physical recorder's conditional histories require products of
    # observable functions, not just expected values of their marginals.
    algebra=list(initial)
    while True:
        old=len(algebra)
        for f in list(algebra):
            candidate=[Q*f]+[sp.matrix_multiply_elementwise(f,g)
                                for g in list(algebra)]
            for v in candidate:
                if rank_of(algebra+[v])>len(algebra):
                    algebra.append(v)
        if len(algebra)==old:break
    assert len(algebra)==8
    assert rank_of(algebra+[z])==8
    return len(linear),len(algebra)


def exact_two_clock(Q,kappa=KAPPA):
    # A clock tick is a physical source -> recorder interaction. Its
    # marginal phase kernel is the resolvent of *the same* source CTMC.
    R=sp.simplify((kappa*sp.eye(8)-Q).inv()*kappa)
    assert all(sp.simplify(sum(R.row(i))-1)==0 for i in range(8))
    results={}
    for h in (0,1):
        start=INDEX[(0,0,h)]
        joint=sp.zeros(4,4) # rows physical first (a,b), columns second (a,b)
        for i,(a1,b1,_) in enumerate(STATES):
            for j,(a2,b2,_) in enumerate(STATES):
                row=2*a1+b1
                col=2*a2+b2
                joint[row,col]+=R[start,i]*R[i,j]
        assert sum(joint)==1
        both=sp.simplify(sum(joint[2*a+b,2*(1-a)+(1-b)]
            for a,b in itertools.product((0,1),repeat=2)))
        single_a=sp.simplify(sum(joint[2*a+b,2*(1-a)+v]
            for a,b,v in itertools.product((0,1),repeat=3)))
        single_b=sp.simplify(sum(joint[2*a+b,2*v+(1-b)]
            for a,b,v in itertools.product((0,1),repeat=3)))
        at_first=sp.simplify(sum(joint[2+b,j] for b in (0,1) for j in range(4)))
        bt_first=sp.simplify(sum(joint[2*a+1,j] for a in (0,1) for j in range(4)))
        results[h]={"double_flip":both,"a_flip":single_a,
                    "b_flip":single_b,"a_first_one":at_first,
                    "b_first_one":bt_first}
    assert results[0]["double_flip"]==sp.Rational(17,96)
    assert results[1]["double_flip"]==sp.Rational(23,96)
    assert results[1]["double_flip"]-results[0]["double_flip"]==sp.Rational(1,16)
    for h in (0,1):
        assert all(results[h][k]==sp.Rational(1,3)
            for k in ("a_flip","b_flip","a_first_one","b_first_one"))
    return results


def event_race(start_h,rng,rho=float(RHO),kappa=float(KAPPA)):
    a=b=0; h=start_h
    record=[]
    fuel=4
    while len(record)<2:
        c=float(h)
        choices=[
            (1-c,"a"),(1-c,"b"),(c,"both"),(rho,"hidden"),
            (kappa,"tick")
        ]
        total=sum(rate for rate,_ in choices)
        draw=rng.random()*total
        for rate,name in choices:
            draw-=rate
            if draw<0:
                if name=="a":a^=1
                elif name=="b":b^=1
                elif name=="both":a^=1;b^=1
                elif name=="hidden":h^=1
                elif name=="tick":
                    assert fuel>=2
                    record.append((a,b))  # real current copying to two ports
                    fuel-=2
                break
    assert fuel==0
    return record[0],record[1]


def independent_stochastic_checks(exact,N=120000):
    counts={}
    for h in (0,1):
        rng=random.Random(20261028+h*197)
        freq=Counter()
        for _ in range(N):
            r1,r2=event_race(h,rng)
            freq["a_flip"]+=r1[0]!=r2[0]
            freq["b_flip"]+=r1[1]!=r2[1]
            freq["both"]+=r1[0]!=r2[0] and r1[1]!=r2[1]
            freq["a_first_one"]+=r1[0]==1
            freq["b_first_one"]+=r1[1]==1
        for key,pr in [
            ("both",exact[h]["double_flip"]),
            ("a_flip",exact[h]["a_flip"]),
            ("b_flip",exact[h]["b_flip"]),
            ("a_first_one",exact[h]["a_first_one"]),
            ("b_first_one",exact[h]["b_first_one"]),
        ]:
            q=float(pr); obs=freq[key]/N
            tolerance=7*math.sqrt(q*(1-q)/N)+1/N
            assert abs(obs-q)<tolerance,(h,key,obs,q,tolerance)
        counts[str(h)]={key:freq[key] for key in freq}
    return counts


def main():
    Q=make_generator()
    for axis in (0,1):
        grouped=strong_lumping_rates(Q,lambda x:x[axis])
        assert all(all(list(d.values())==[1] for d in arr)
                   for arr in grouped.values())
    joint=strong_lumping_rates(Q,lambda x:(x[0],x[1]))
    assert any(len(set(tuple(sorted(d.items())) for d in arr))>1
               for arr in joint.values())
    linear,algebra=closure_test(Q)
    answers=exact_two_clock(Q)
    samples=independent_stochastic_checks(answers)
    print("PASS: both individual binary processes are exact Markov quotients")
    print("PASS: joint (a,b) is not Markov-lumpable from the same full generator")
    print("PASS: linear moment closure rank 5, effective history algebra rank 8")
    print("PASS: physical two-clock exact double-flip 17/96 vs 23/96")
    print("PASS: all single-register flip/readout statistics identical (1/3)")
    print("PASS: source generator reversible, 4 physical readout tokens consumed")
    print("PASS: independent 240,000 full local event-race trials")
    print(json.dumps({
        "linear_closure_dimension":linear,
        "history_algebra_dimension":algebra,
        "joint_double_flip_difference":"1/16",
        "exact":{str(h):{key:str(value) for key,value in vals.items()}
                  for h,vals in answers.items()},
        "physical_stochastic_samples":samples,
    },indent=2))


if __name__=="__main__":
    main()
