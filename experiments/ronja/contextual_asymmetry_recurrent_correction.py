#!/usr/bin/env python3
"""Ronja's self-audit of asymmetric contextual dynamics, version 2.

A correction to experiments/ronja/one_reversible_contextual_dynamics.py.
That first common-law representation has 96 fixed points in its 256
FULL modeled microstates: it cannot stand alone as an example of the
GTRCM claim that all real existence keeps relationing.

Here the local context edge e is also advanced by the existing
orientation v at every represented event. This update is selected,
not derived. It removes static *full microstates* without inserting a
preferred global handed direction; every orbit is still periodic.
This reveals a second problem: motion does not equal irreversible
history, learning, or selection of fundamental physical laws.

Microstate (j,v,m,e) ∈ Z_8 × {−1,1} × {0,1} × Z_8.
ONE F is a reversible composition of three stages:
  1. m=1: j += v; m=0: swap j if it lies on edge e.
  2. m ^= indicator(j now touches endpoints of edge e).
  3. e += v. The v is physically part of this modeled state.
F respects reflection (j,v,m,e) -> (-j,-v,m,-e-1).
Every full microstate changes; F has exactly 32 cycles of length 8.

With uniform (v,e), fixed initial m and j=0, one-step observed
position laws:
  m=1: P(stay)=0, P(±1)=1/2, E[v Δj]=1.
  m=0: P(stay)=3/4, P(±1)=1/8, E[v Δj]=0.
For a hidden mixture P(m=1)=r independent of v,e:
    E[v Δj] + (4/3) P(stay) = 1.
This is a cross-observable falsifier of the whole chosen toy, NOT a
derivation that a physically observable v or an unbiased preparation
actually exists. The readout apparatus is not included.

A simultaneous reflected preparation (v=± equally) has no global
handedness. Yet the reflection-even correlation v*Δj distinguishes
the two operative coupling regimes, rather than an exogenous selector
of two competing primitive physical laws.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

N=8
STATES=tuple(product(range(N),(-1,1),(0,1),range(N)))


def reflect(s):
    j,v,m,e=s
    return (-j%N,-v,m,(-e-1)%N)


def base(s):
    j,v,m,e=s
    if m:
        j=(j+v)%N
    elif j==e:
        j=(e+1)%N
    elif j==(e+1)%N:
        j=e
    m ^= int(j in (e,(e+1)%N))
    return (j,v,m,e)


def full(s):
    j,v,m,e=base(s)
    return (j,v,m,(e+v)%N)


def cycle_hist(f):
    unseen=set(STATES)
    lengths=Counter()
    while unseen:
        start=next(iter(unseen))
        here=start
        size=0
        while here in unseen:
            unseen.remove(here)
            here=f(here)
            size+=1
        assert here==start
        lengths[size]+=1
    return dict(sorted(lengths.items()))


def one_step(initial_mode):
    obs={j:Q(0) for j in range(N)}
    corr=Q(0)
    flip=Q(0)
    cond={v:{-1:Q(0),0:Q(0),1:Q(0)} for v in (-1,1)}
    for v,e in product((-1,1),range(N)):
        dest=full((0,v,initial_mode,e))
        j2=dest[0]
        dr=0 if j2==0 else (1 if j2==1 else -1)
        weight=Q(1,16)
        obs[j2]+=weight
        corr+=weight*v*dr
        flip+=weight*(dest[2]!=initial_mode)
        cond[v][dr]+=Q(1,8)
    return obs,corr,flip,cond


def run():
    assert len(STATES)==256
    assert len(set(full(s) for s in STATES))==256
    assert all(full(reflect(s))==reflect(full(s)) for s in STATES)
    assert all(full(s)!=s for s in STATES)
    assert all(min((full(s)[0]-s[0])%N,(s[0]-full(s)[0])%N)<=1
               for s in STATES)

    old_cycles=cycle_hist(base)
    new_cycles=cycle_hist(full)
    assert old_cycles=={1:96,2:16,8:16}
    assert new_cycles=={8:32}

    A,cA,fA,qA=one_step(1)
    B,cB,fB,qB=one_step(0)
    assert A[0]==0 and A[1]==A[7]==Q(1,2)
    assert B[0]==Q(3,4) and B[1]==B[7]==Q(1,8)
    assert cA==1 and cB==0
    assert fA==fB==Q(1,4)
    assert qA[1][1]==1 and qA[-1][-1]==1
    assert qB[-1]==qB[1]
    assert sum(abs(A[j]-B[j]) for j in range(N))/2==Q(3,4)

    for r in (Q(0),Q(1,7),Q(1,2),Q(5,7),Q(1)):
        measured_c=r*cA+(1-r)*cB
        measured_stay=r*A[0]+(1-r)*B[0]
        assert measured_c+Q(4,3)*measured_stay==1

    print("PASS 256 full states, one reversible common F, strict local support")
    print("PASS F equivariant under reflection for ALL states")
    print("OLD F orbit histogram (period:number) =",old_cycles)
    print("NEW F orbit histogram (period:number) =",new_cycles)
    print("PASS no static full states, BUT EVERY state returns in 8 events")
    print("m=1 P(stay,+1,-1)=(0,1/2,1/2), E[vDj]=1")
    print("m=0 P(stay,+1,-1)=(3/4,1/8,1/8), E[vDj]=0")
    print("PASS one-step TV=3/4 and E[vDj]+4/3 P(stay)=1")
    print("OPEN underlying F, e-update, measurement backaction, real time")
    print("NEG no arrow of time or law uniqueness derived from these facts")


if __name__=="__main__":
    run()
