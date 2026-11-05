#!/usr/bin/env python3
"""Kime R111: a sensor is part of an operational Core/world feedback loop.
Exact rational Bayesian filtering, closed-loop control, and
noninvasive sensor extension. Known POMDP/active perception math, not
an ontological theory of electrons or phenomenal experience.

Representational source x_t∈Z4, natural Markov kernel P:
stay 1/2, clockwise 3/8, counterclockwise 1/8.
Two physically MODELED instruments:
  H: report coarse half f_H(x)=floor(x/2).
  E: report BOTH half and parity f_E(x)=(floor(x/2),x mod2).
Neither probe itself changes x; E is therefore a strict informative
refinement of H in the same-preparation experiment.

Core holds belief b_t(x)=Pr(x_t=x | actual sensor HISTORY) and
chooses a physical intervention a_t∈{0,+1}:
  a_t=+1 iff b_t(x=1)>3/5.
The intervention moves source x→x+a mod4 BEFORE natural Markov
transition. Instrument then reports y=f_a(x') and Core updates via:
 q(x')=Σ_x b(x) P((x+a) mod4,x')
 b'(x')=1[f(x')=y] q(x') / Σ_z 1[f(z)=y]q(z).
This is not a passive projection O(x). Source, core, instrument form a
coupled causal circuit. The observation changes Core belief; the new
belief selects a later physical action, changing actual source laws.

Exact enumeration of all positive-probability trajectories for t=1..4
verifies every posterior b(x) equals the TRUE conditional distribution
of x given the actual observation history. H and E initially see the
same x0 source prior; after first observation E Core knows 2 bits,
H Core knows only1, but physical source marginal is the SAME. After
the Core's next choice, physical source marginals DIFFER; any claim
that 'increasing resolution only creates extra knowledge' is false
for the actual closed loop.

No machine-generated new sensor or natural dynamical law is claimed.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import log2,isclose

X=range(4)
P0=F(1,2)
PCW=F(3,8)
PCCW=F(1,8)
PRIOR=(F(1,4),)*4
THRESHOLD=F(3,5)

def kernel(x):
    return {(x+delta)%4:w for delta,w in ((0,P0),(1,PCW),(-1,PCCW))}
def observe(mode,x):
    h=x//2
    return h if mode=="H" else (h,x%2)
def action(belief):
    return int(belief[1]>THRESHOLD)
def predict(b,shift):
    q=[F(0)]*4
    for x,p in enumerate(b):
        for xnext,t in kernel((x+shift)%4).items():
            q[xnext]+=p*t
    assert sum(q)==1
    return tuple(q)
def update(q,mode,y):
    raw=[q[x] if observe(mode,x)==y else F(0) for x in X]
    total=sum(raw)
    assert total>0
    return tuple(p/total for p in raw)
def ent(p):
    return -sum(float(x)*log2(float(x)) for x in p if x>0)

def enumerate_paths(mode,steps):
    # Carry world, actual previous observations, belief from Core,
    # probability over physically coupled source-and-Core trajectories.
    paths={(x,(),PRIOR):PRIOR[x] for x in X}
    audits=[]
    for t in range(1,steps+1):
        nxt=defaultdict(F)
        for (x,h,b),weight in paths.items():
            a=action(b)
            q=predict(b,a)
            for xnext,trans in kernel((x+a)%4).items():
                y=observe(mode,xnext)
                bp=update(q,mode,y)
                nxt[(xnext,h+(y,),bp)]+=weight*trans
        paths=dict(nxt)
        assert sum(paths.values(),F(0))==1
        # Verify sufficient state: Core's posterior agrees exactly with
        # the distribution of hidden world conditioned on real reports.
        by_history=defaultdict(lambda:[F(0)]*4)
        beliefs={}
        for (x,h,b),w in paths.items():
            by_history[h][x]+=w
            if h in beliefs:assert beliefs[h]==b
            beliefs[h]=b
        for h,arr in by_history.items():
            z=sum(arr)
            normalized=tuple(p/z for p in arr)
            assert normalized==beliefs[h],(h,normalized,beliefs[h])
        world=[F(0)]*4
        uncertainty=0.
        for (x,h,b),w in paths.items():
            world[x]+=w
            uncertainty+=float(w)*ent(b)
        audits.append((t,tuple(world),uncertainty,len(by_history),len(paths)))
        print(mode,"step",t,"source marginal",tuple(str(p) for p in world),
              "Core expected residual uncertainty bits",round(uncertainty,9),
              "accessible distinct report histories",len(by_history))
    return audits

def total_variation(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2

def main():
    for x in X:
        assert sum(kernel(x).values(),F(0))==1
    coarse=enumerate_paths("H",4)
    extended=enumerate_paths("E",4)
    assert coarse[0][1]==extended[0][1]==PRIOR
    assert isclose(coarse[0][2],1.0)
    assert isclose(extended[0][2],0.0)
    assert total_variation(coarse[0][1],extended[0][1])==0
    # With extra immediate sensory access Core can now choose to shift
    # source state x=1; H Core cannot discriminate x=1 after its report.
    delta=total_variation(coarse[1][1],extended[1][1])
    assert delta==F(1,8),(delta,coarse[1][1],extended[1][1])
    print("EXACT closed-loop world difference at t2 TV=",str(delta))
    print("first-step Core uncertainty H=1bit, E=0bits; "
          "first-step source state remains identical.")
    print("PASS all exact posterior conditional probabilities, feedback"
          " policies, physical transition probabilities, and closed-loop TV.")
    print("WARNING: noninvasive sensor extension was ASSUMED; a microscope"
          " or telescope may have different actual instrument dynamics.")
    print("LIMIT: finite alphabet, single clock, Markov kernel, policy,"
          " observation definitions, and prior all supplied.")
if __name__=="__main__":
    main()
