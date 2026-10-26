#!/usr/bin/env python3
"""Ronja: one reversible contextual law, two effective transport laws.

Date: 2026-10-26. Status REP/DER/DEM/NEG, not physical GTRCM GEN.
A represented microscopic state is (j,v,m,e) with:
  j in Z8: particle position, v in {-1,+1}: an internal orientation;
  m in {0,1}: operative context / interface mode;
  e in Z8: current oriented edge label (e, e+1).
Total 8*2*2*8 = 256 states.

A SINGLE deterministic map F consists of two invertible stages.
Stage I, depending on CURRENT m:
  m=1: advance j by v (coherent chirality-coupled propagation).
  m=0: swap the particle across selected edge e if incident.
Stage II: change internal context m if the updated particle position
touches the selected edge; this occurs *after* Stage I. The context
therefore really responds to the event, not to an external selector.

The full map is a bijection, commutes with reflection
  (j,v,m,e) -> (-j,-v,m,-e-1)
and has strict one-edge local position support per event.
The chosen globally discrete event index is REPRESENTATIONAL only.

With SAME preparation j=0, v uniform, e uniform and m fixed:
  m=1: p(j'=+1)=p(j'=-1)=1/2; p(stay)=0.
  m=0: p(j'=+1)=p(j'=-1)=1/8; p(stay)=3/4.
Crucial intrinsic correlation C=E[v * signed_increment]:
  m=1 => C=1; m=0 => C=0; despite exact reflection invariance.

If m itself is prepared with Pr(m=1)=r independent of v,e, then
  C=r and P(stay)=3(1-r)/4, so C+4 P(stay)/3 = 1.
Independent measurements of orientation-coupling and stay rate
can falsify this SPECIFIED common-law model with a parameter-free
cross-check, rather than fitting two unrelated transport laws.

All computations use exact Fraction and exhaustively audit 256 states.
This does not select F from ontology. m, v, e, and uniform preparations
are additional assumed differentiations. Nor is it a proof that every
actual regime has a unique microscopic continuation.
"""
from fractions import Fraction as Q
from itertools import product

N=8
STATES=tuple(product(range(N),(-1,+1),(0,1),range(N)))


def reflection(s):
    j,v,m,e=s
    return ((-j)%N,-v,m,(-e-1)%N)


def stage1(s):
    j,v,m,e=s
    if m:
        j=(j+v)%N
    elif j==e:
        j=(e+1)%N
    elif j==(e+1)%N:
        j=e
    return (j,v,m,e)


def transition(s):
    j,v,m,e=stage1(s)
    flip=int(j==e or j==(e+1)%N)
    return (j,v,m ^ flip,e)


def position_ensemble(mode):
    """For each (v,e) equiprobable, calculate observables after 1 update."""
    pos={j:Q(0) for j in range(N)}
    corr=Q(0)
    flips=Q(0)
    conditional={v:{-1:Q(0),0:Q(0),1:Q(0)} for v in (-1,+1)}
    for v,e in product((-1,+1),range(N)):
        old=(0,v,mode,e)
        new=transition(old)
        j2=new[0]
        assert j2 in (0,1,N-1)
        delta=0 if j2==0 else (+1 if j2==1 else -1)
        weight=Q(1,2*N)
        pos[j2]+=weight
        corr+=weight*v*delta
        flips+=weight*(new[2]!=mode)
        conditional[v][delta]+=Q(1,N)
    assert sum(pos.values())==1
    return pos,corr,flips,conditional


def main():
    outputs=[transition(s) for s in STATES]
    assert len(STATES)==256 and len(set(outputs))==len(STATES)
    assert all(transition(reflection(s))==reflection(transition(s))
               for s in STATES)

    for old,new in zip(STATES,outputs):
        j,j2=old[0],new[0]
        d=min((j2-j)%N,(j-j2)%N)
        assert d<=1
        assert old[1]==new[1] and old[3]==new[3]

    # This single law preserves uniform counting measure on full states.
    # No external random choice exists in transition(); uniform e is a
    # preparation ensemble over hidden physically present context.
    p1,c1,f1,cond1=position_ensemble(1)
    p0,c0,f0,cond0=position_ensemble(0)
    assert p1[0]==0 and p1[1]==p1[N-1]==Q(1,2)
    assert p0[0]==Q(3,4) and p0[1]==p0[N-1]==Q(1,8)
    assert (c1,c0)==(1,0)
    assert (f1,f0)==(Q(1,4),Q(1,4))
    assert cond1[+1][+1]==1 and cond1[-1][-1]==1
    assert cond0[+1]==cond0[-1]
    tv=sum(abs(p1[j]-p0[j]) for j in range(N))/2
    assert tv==Q(3,4)

    for r in (Q(0),Q(1,7),Q(1,2),Q(5,7),Q(1)):
        C=r*c1+(1-r)*c0
        stay=r*p1[0]+(1-r)*p0[0]
        assert C + Q(4,3)*stay==1

    # A coarse state 'position alone' has no autonomous deterministic
    # successor under the single law, because interface histories matter:
    assert transition((0,+1,1,2))[0]==1
    assert transition((0,+1,0,2))[0]==0

    print("PASS | one shared reversible 256-state F, exact bijection")
    print("PASS | global reflection equivariance, for ALL 256 states")
    print("PASS | strictly local one-event transitions, conserved particle")
    print("PASS | internal mode can change; P(flip after 1 event)=1/4")
    print("m=1 coherent: P(stay, +1,-1) = (0,1/2,1/2), E[v Dj] = 1")
    print("m=0 edge swap: P(stay, +1,-1) = (3/4,1/8,1/8), E[v Dj] = 0")
    print("TV of position outcome distributions = 3/4")
    print("PASS | all r in {0,1/7,1/2,5/7,1}: C + 4/3 P(stay) = 1")
    print("NEG | position-only is not a dynamically autonomous quotient")
    print("OPEN | physical origin of F, context m, orientation v, and")
    print("       constraints on its physically realizable preparations")


if __name__=="__main__":
    main()
