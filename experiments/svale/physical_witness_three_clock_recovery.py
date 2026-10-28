#!/usr/bin/env python3
"""Svale: a third actually costed internal clock event breaks a two-bit alias.

Three source/marker states, physical erasure of earlier recorder bits,
finite clock fuel, exact 21-transient-state CTMC, independent event races.
No fundamental time, observer, energy or law is claimed (GTRCM REP/DER).
"""
from __future__ import annotations
from collections import Counter
import itertools
import json
import math
import random
import sympy as sp

A,M,D=0,1,2
LABELS=list(itertools.product((0,1),repeat=3))


def exact_joint(d,e,p,mu,k=sp.Integer(1)):
    states=[(phase,src,bits)
            for phase in range(3)
            for src in (A,M,D)
            for bits in itertools.product((0,1),repeat=phase)]
    pos={state:i for i,state in enumerate(states)}
    T=sp.zeros(len(states))
    B=sp.zeros(len(states),len(LABELS))
    for (phase,s,bits),i in pos.items():
        source_occupancy=int(s==A)
        environmental_occupancy=1-source_occupancy
        witness_occupancy=int(s==M)
        fuel=4-phase-witness_occupancy
        assert fuel>=1 and (fuel+phase+witness_occupancy+
                            source_occupancy+environmental_occupancy)==5
        events=[]
        if s==A:
            events=[(M,p*d),(D,(1-p)*d)]
        elif s==M:
            events=[(D,e)]
        for dest,r in events:
            T[i,pos[phase,dest,bits]]+=r
            T[i,i]-=r
        for bit_index,bit in enumerate(bits):
            if bit:
                erased=bits[:bit_index]+(0,)+bits[bit_index+1:]
                T[i,pos[phase,s,erased]]+=mu
                T[i,i]-=mu
        newer=bits+(int(s==M),)
        if phase==2:
            B[i,LABELS.index(newer)]+=k
        else:
            T[i,pos[phase+1,s,newer]]+=k
        T[i,i]-=k
    assert len(states)==21
    assert all(sum(T.row(i))+sum(B.row(i))==0 for i in range(21))
    vec=(-T).inv()*B
    return {out:sp.factor(vec[0,j]) for j,out in enumerate(LABELS)}


def simulation(d,e,p,mu,k,rng):
    src=A
    bits=[]
    while len(bits)<3:
        rates=[]
        if src==A:
            rates.extend([("mark",None,p*d),("silent",None,(1-p)*d)])
        elif src==M:
            rates.append(("marker_erasure",None,e))
        for i,bit in enumerate(bits):
            if bit:
                rates.append(("bit_erasure",i,mu))
        rates.append(("tick",None,k))
        cutoff=rng.random()*sum(x[2] for x in rates)
        for typ,idx,r in rates:
            cutoff-=r
            if cutoff<0:
                if typ=="mark":src=M
                elif typ in ("silent","marker_erasure"):src=D
                elif typ=="bit_erasure":bits[idx]=0
                elif typ=="tick":bits.append(int(src==M))
                break
    return tuple(bits)


def main():
    d,e,p,mu,k=sp.symbols("d e p mu k",positive=True)
    m1=p*d*k/((k+d)*(k+e))
    expected_all_one=m1*(k/(k+e+mu))*(k/(k+e+2*mu))
    # General formula is derived by conditioning on the two actual
    # clock races; independent full-matrix check uses concrete rational
    # rates below, avoiding very costly 21x21 generic symbolic inversion.
    cases={"C":(sp.Integer(1),sp.Integer(2),sp.Rational(1,2),sp.Integer(1)),
           "D":(sp.Rational(13,32),sp.Rational(3,2),
                sp.Rational(225,416),sp.Rational(1,2))}
    results={}
    exacts={}
    for name,(di,ei,pi,mui) in cases.items():
        j=exact_joint(di,ei,pi,mui,sp.Integer(1))
        assert sum(j.values())==1
        assert sp.simplify(j[(1,1,1)]-
               expected_all_one.subs({d:di,e:ei,p:pi,mu:mui,k:1}))==0
        exacts[name]=j
        rng=random.Random(28281+int(di*32))
        N=115000
        empirical=Counter(simulation(float(di),float(ei),float(pi),
                                     float(mui),1,rng) for _ in range(N))
        for key in LABELS:
            prob=float(j[key])
            tolerance=7*math.sqrt(max(prob*(1-prob),1e-7)/N)+1/N
            assert abs(empirical[key]/N-prob)<tolerance,(name,key)
        results[name]={
            "all_one":str(j[(1,1,1)]),
            "joint":{str(key):str(j[key]) for key in LABELS},
            "monte_carlo":{str(key):empirical[key] for key in LABELS},
        }
    assert exacts["C"][(1,1,1)]==sp.Rational(1,240)
    assert exacts["D"][(1,1,1)]==sp.Rational(1,168)
    total_variation=sp.factor(sum(abs(exacts["C"][key]-exacts["D"][key])
                                  for key in LABELS)/2)
    assert total_variation==sp.Rational(11231,453600)
    results["total_variation"]=str(total_variation)
    print("PASS: 21-state clock/source/erasable-archive absorbing CTMC")
    print("PASS: physical triple-correlation formula")
    print("PASS: exact 2-bit alias becomes distinct 3-bit record")
    print("PASS: two independently seeded 115,000-run event races")
    print(json.dumps(results,indent=2))


if __name__=="__main__":
    main()
