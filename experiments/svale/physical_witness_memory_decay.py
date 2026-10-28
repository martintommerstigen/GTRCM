#!/usr/bin/env python3
"""Svale: two-tick physically stored witness with finite erasure of first bit.

The source A/M/D and two clock events are in the same CTMC (REP).
The previously written first physical memory bit can erase before second tick.
Independent exact 9-state absorption and stochastic event race checks.
"""
from __future__ import annotations

from collections import Counter
import json
import math
import random
import sympy as sp

A,M,D=0,1,2
LABELS=[(0,0),(0,1),(1,0),(1,1)]


def model_matrix(d,e,p,k,mu):
    states=[(0,s,None) for s in (A,M,D)]+[(1,s,b) for b in (0,1) for s in (A,M,D)]
    ids={v:i for i,v in enumerate(states)}
    T=sp.zeros(9)
    U=sp.zeros(9,4)
    for state,ix in ids.items():
        phase,s,b=state
        options=[]
        if s==A:
            options += [(M,p*d),(D,(1-p)*d)]
        if s==M:
            options.append((D,e))
        for ns,rate in options:
            target=(phase,ns,b)
            T[ix,ids[target]]+=rate
            T[ix,ix]-=rate
        if phase==1 and b==1:
            T[ix,ids[(phase,s,0)]]+=mu
            T[ix,ix]-=mu
        if phase==0:
            T[ix,ids[(1,s,int(s==M))]]+=k
        else:
            U[ix,LABELS.index((b,int(s==M)))]+=k
        T[ix,ix]-=k
    assert all(sum(T.row(i))+sum(U.row(i))==0 for i in range(9))
    absorptions=(-T).inv()*U
    return {k:sp.factor(absorptions[0,j]) for j,k in enumerate(LABELS)}


def formulas(d,e,p,k,mu):
    m1=p*d*k/((k+d)*(k+e))
    m2=p*d*k*k*(2*k+d+e)/((k+d)**2*(k+e)**2)
    first_still_saved=m1*k/(k+mu)
    j=m1*k/(k+e+mu)
    return {
        (1,1):sp.factor(j),
        (1,0):sp.factor(first_still_saved-j),
        (0,1):sp.factor(m2-j),
        (0,0):sp.factor(1-first_still_saved-m2+j),
    }


def simulate(d,e,p,k,mu,rng):
    state=A
    phase=0
    b=0
    while phase<2:
        opts=[]
        if state==A:
            opts.extend([("M",p*d),("D",(1-p)*d)])
        elif state==M:
            opts.append(("D",e))
        if phase==1 and b==1:
            opts.append(("erase_bit",mu))
        opts.append(("tick",k))
        total=sum(w for _,w in opts)
        v=rng.random()*total
        for kind,w in opts:
            v-=w
            if v<0:
                if kind=="M":state=M
                elif kind=="D":state=D
                elif kind=="erase_bit":b=0
                elif kind=="tick":
                    if phase==0:b=int(state==M)
                    else:return b,int(state==M)
                    phase+=1
                break
    raise AssertionError("simulation did not record two ticks")


def main():
    d,e,p,k,mu=sp.symbols("d e p k mu",positive=True)
    exact=model_matrix(d,e,p,k,mu)
    form=formulas(d,e,p,k,mu)
    for label in LABELS:
        assert sp.simplify(exact[label]-form[label])==0,label
    assert sp.simplify(sum(exact.values())-1)==0
    assert sp.simplify(sum(exact[key] for key in LABELS if key[1]==1)
         -p*d*k*k*(2*k+d+e)/((k+d)**2*(k+e)**2))==0

    # Recover rates only if the internal archive-erasure hazard is
    # independently calibrated or included in the physically accessible model.
    first=sp.factor(form[(1,0)]+form[(1,1)])
    second=sp.factor(form[(0,1)]+form[(1,1)])
    both=form[(1,1)]
    original_m1=first*(k+mu)/k
    e_hat=k*original_m1/both-k-mu
    R=second/original_m1
    B=k*(k+e_hat)/(R*(k+e_hat)-k)
    d_hat=B-k
    p_hat=original_m1*(k+d_hat)*(k+e_hat)/(d_hat*k)
    assert sp.simplify(e_hat-e)==0
    assert sp.simplify(d_hat-d)==0
    assert sp.simplify(p_hat-p)==0

    # Uncalibrated memory permits EXACT full-two-bit aliases even when
    # both readout bits and their cross-correlation are retained.
    # All four hazards/efficiency values are genuinely different.
    alias_1=formulas(sp.Integer(1),sp.Integer(2),sp.Rational(1,2),
                     sp.Integer(1),sp.Integer(1))
    alias_2=formulas(sp.Rational(13,32),sp.Rational(3,2),
                     sp.Rational(225,416),sp.Integer(1),sp.Rational(1,2))
    assert all(sp.simplify(alias_1[x]-alias_2[x])==0 for x in LABELS)
    assert alias_1[(0,0)]==sp.Rational(131,144)
    assert alias_1[(0,1)]==sp.Rational(7,144)
    assert alias_1[(1,0)]==sp.Rational(1,48)
    assert alias_1[(1,1)]==sp.Rational(1,48)

    # A continuous, physically valid one-parameter family of COMPLETE
    # joint-record aliases, not just an isolated matching pair.
    u=sp.symbols("u",positive=True)
    d_u=(3*u*u+7*u-1)/(2*u+7)
    e_u=1+u
    p_u=(u+1)**2*(u+2)**2/(8*(3*u*u+7*u-1))
    joint_u=formulas(d_u,e_u,p_u,sp.Integer(1),u)
    for event in LABELS:
        assert sp.simplify(joint_u[event]-alias_1[event])==0
    for sample_u in (sp.Rational(1,2),sp.Integer(1),
                     sp.Rational(3,2),sp.Integer(2),sp.Rational(5,2)):
        assert d_u.subs(u,sample_u)>0 and 0<p_u.subs(u,sample_u)<=1
        assert e_u.subs(u,sample_u)>0

    data={}
    laws={"A":(1,2,sp.Rational(1,2)),
          "B":(2,1,sp.Rational(1,4))}
    for memory_loss in (0,1,4,16):
        rec={}
        for label,(D0,E0,P0) in laws.items():
            substitutions={d:D0,e:E0,p:P0,k:1,mu:memory_loss}
            q={str(key):str(sp.factor(value.subs(substitutions))) for key,value in form.items()}
            exact_q=model_matrix(D0,E0,P0,1,memory_loss)
            assert q=={str(key):str(value) for key,value in exact_q.items()}
            rng=random.Random(280000+memory_loss*100+ D0)
            N=75000
            sampled=Counter(simulate(D0,E0,float(P0),1.0,float(memory_loss),rng)
                            for _ in range(N))
            for key in LABELS:
                prob=float(exact_q[key])
                measured=sampled[key]/N
                tol=7*math.sqrt(max(prob*(1-prob),1e-6)/N)+1/N
                assert abs(measured-prob)<tol,(label,memory_loss,key,measured,prob)
            rec[label]={"exact_joint":q,"sampled":{str(key):sampled[key] for key in LABELS}}
        jA=sp.Rational(rec["A"]["exact_joint"][str((1,1))])
        jB=sp.Rational(rec["B"]["exact_joint"][str((1,1))])
        delta=sp.simplify(jB-jA)
        assert delta==sp.Rational(1,12*(memory_loss+2)*(memory_loss+3))
        tv=2*delta
        assert tv==sp.Rational(1,6*(memory_loss+2)*(memory_loss+3))
        rec["total_variation"]=str(tv)
        data["memory_erasure_"+str(memory_loss)]=rec

    print("PASS: exact nine-state joint CTMC and symbolically derived formulas")
    print("PASS: calibrated-erasure inverse from physical two-tick joint registers")
    print("PASS: 8 independent 75,000-path Monte Carlo checks")
    print("PASS: finite-memory distinguishability 1/[6*(mu+2)*(mu+3)]")
    print(json.dumps(data,indent=2))


if __name__=="__main__":
    main()
