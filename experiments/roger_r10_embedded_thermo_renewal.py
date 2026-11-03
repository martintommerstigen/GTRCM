#!/usr/bin/env python3
"""Roger R10 — exact reversible embedded recorder, entropy, and renewal control.
All microstates exhaustively checked. No fundamental time, heat, energy or
entropy law is inferred from GTRCM. Finite REPRESENTATION and conditional DER.
"""
from fractions import Fraction as Q
from itertools import product
from math import log
import json

STATES=tuple(product((0,1),repeat=2))
def contact(w):
    x,m=w
    return (x ^ m,m)

def entropy(p):
    return -sum(float(v)*log(float(v),2) for v in p if v)

def dist_x(world):
    return (sum(prob for (x,m),prob in world.items() if x==0),
            sum(prob for (x,m),prob in world.items() if x==1))

def dist_m(world):
    return (sum(prob for (x,m),prob in world.items() if m==0),
            sum(prob for (x,m),prob in world.items() if m==1))

def evolve(world):
    next_world={w:Q(0) for w in STATES}
    for w,p in world.items():
        next_world[contact(w)]+=p
    return next_world

def stationary_K():
    # Each contact with independently prepared hidden meter m ~ (3/4,1/4)
    return [[Q(3,4),Q(1,4)],[Q(1,4),Q(3,4)]]

def apply_k(p,K):
    return tuple(sum(p[i]*K[i][j] for i in (0,1)) for j in (0,1))

def kl_to_equilibrium(p):
    return sum(float(z)*log(float(z)/.5,2) for z in p if z)

def main():
    assert len(set(contact(w) for w in STATES))==4
    assert all(contact(contact(w))==w for w in STATES)
    initial={
        (0,0):Q(3,4),(0,1):Q(1,4),(1,0):Q(0),(1,1):Q(0)
    }
    first=evolve(initial)
    second_same_meter=evolve(first)
    assert first=={(0,0):Q(3,4),(0,1):Q(0),(1,0):Q(0),(1,1):Q(1,4)}
    assert second_same_meter==initial
    hx=[entropy(dist_x(z)) for z in (initial,first,second_same_meter)]
    hm=[entropy(dist_m(z)) for z in (initial,first,second_same_meter)]
    hwhole=[entropy(tuple(z.values())) for z in (initial,first,second_same_meter)]
    assert hwhole==[hwhole[0]]*3
    assert abs(hx[0])<1e-12 and abs(hx[2])<1e-12
    assert hx[1]>0.8 and hx[1]<0.82
    assert abs(hm[0]-hm[1])<1e-12
    # Local entropy rises only when the meter is hidden; globally it is unchanged
    assert abs((hx[1]+hm[1]-hwhole[1])-hx[1])<1e-12

    # Compare a fresh, independent meter each time to the SAME correlated meter.
    K=stationary_K()
    p0=(Q(1),Q(0))
    p1=apply_k(p0,K)
    p2=apply_k(p1,K)
    assert p1==(Q(3,4),Q(1,4))
    assert p2==(Q(5,8),Q(3,8))
    d=[kl_to_equilibrium(p) for p in (p0,p1,p2)]
    assert d[0]>d[1]>d[2]
    assert dist_x(second_same_meter)==p0
    assert kl_to_equilibrium(dist_x(second_same_meter))==d[0]
    # relative entropy contraction holds whenever same stationary K applies
    assert apply_k((Q(1,2),Q(1,2)),K)==(Q(1,2),Q(1,2))

    result={
      "status":"REP/DER/DEM/NEG, no thermodynamic GEN",
      "full_microstates":4,
      "contact_is_reversible_involution":True,
      "initial_local_source_entropy_bits":hx[0],
      "after_one_contact_local_source_entropy_bits":hx[1],
      "after_same_meter_second_contact_source_entropy_bits":hx[2],
      "joint_entropy_constant_bits":hwhole[0],
      "mutual_information_after_one_contact_bits":hx[1]+hm[1]-hwhole[1],
      "fresh_meter_source_dist_after_first":[str(x) for x in p1],
      "fresh_meter_source_dist_after_second":[str(x) for x in p2],
      "KL_to_stationary_bits_fresh_baths":d,
      "same_meter_second_contact_restores_initial":True,
      "claim":"An apparent entropy arrow depends on physically accessible correlations and renewing/ignoring the apparatus, not on reversible relational contact alone"
    }
    print(json.dumps(result,indent=2))
    print("R10 EXACT PASS")
if __name__=="__main__":
    main()
