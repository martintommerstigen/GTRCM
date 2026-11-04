#!/usr/bin/env python3
"""Eik R98 — automorphism is not the whole label-gauge group.

Correction to an overstrong reading of R96.

If temporary labels are pure coordinates, the full relabeling group S_7 acts on
a labelled representation X.  Every relabelled copy p.X represents the SAME
unlabelled relational structure after quotienting by coordinate labels.

The automorphism group Aut(X) is only the stabilizer:
    Aut(X) = { p in S_7 : p.X = X }.

Orbit-stabilizer:
    |Orbit(X)| = |S_7| / |Aut(X)|.

For C7:
    |Aut|=14, labelled orbit size=360.
For the Fano plane:
    |Aut|=168, labelled orbit size=30.

Thus 14 or 168 must NOT be called "the gauge group" merely because labels are
unphysical.  The label-coordinate redundancy is the whole S_7 action across
representatives; Aut(X) is an intrinsic symmetry/stabilizer of one relational
state/type.

Status: elementary group action DER / exhaustive DEM / NEG correction.
"""

from itertools import permutations
import json

N=7
V=tuple(range(N))
PERMS=tuple(permutations(V))


def canon_edge(a,b):
    return tuple(sorted((a,b)))


CYCLE=frozenset(canon_edge(i,(i+1)%N) for i in V)
FANO=frozenset(
    tuple(sorted((i%7,(i+1)%7,(i+3)%7)))
    for i in V
)


def act_cycle(X,p):
    return frozenset(canon_edge(p[a],p[b]) for a,b in X)


def act_fano(X,p):
    return frozenset(tuple(sorted(p[x] for x in line)) for line in X)


def audit(X,action,expected_aut,expected_orbit):
    images={}
    stabilizer=[]
    for p in PERMS:
        Y=action(X,p)
        images.setdefault(Y,0)
        images[Y]+=1
        if Y==X:
            stabilizer.append(p)

    assert len(stabilizer)==expected_aut
    assert len(images)==expected_orbit
    assert len(PERMS)==len(stabilizer)*len(images)

    # Every labelled representative has exactly |Aut(X)| relabelings mapping
    # the chosen representative to it.
    multiplicities=set(images.values())
    assert multiplicities=={len(stabilizer)}

    return {
        "S7_relabelings":len(PERMS),
        "automorphism_stabilizer_order":len(stabilizer),
        "distinct_labelled_representatives_in_orbit":len(images),
        "relabelings_per_representative":next(iter(multiplicities)),
        "orbit_stabilizer_product":len(stabilizer)*len(images),
    }


def verify():
    cycle=audit(CYCLE,act_cycle,14,360)
    fano=audit(FANO,act_fano,168,30)

    result={
        "status":"PASS",
        "cycle_C7":cycle,
        "fano_PG2_2":fano,
        "correction":(
            "R96's finite groups 14 and 168 are automorphism/stabilizer groups "
            "of the relational structures, not by themselves the full coordinate "
            "gauge freedom associated with anonymous temporary labels."
        ),
        "claim":(
            "When labels are representational coordinates, all S7 relabelings "
            "move among equivalent labelled representatives. Aut(X) measures "
            "intrinsic relational symmetry of X, while the unlabelled physical "
            "object is the entire S7 orbit / isomorphism class."
        ),
        "gtrcm_consequence":(
            "Do not identify 'selective indifference to names' with the symmetry "
            "group of one state. Gauge redundancy and state/regime symmetry must "
            "remain separate in later emergence arguments."
        ),
        "not_claimed":[
            "physical gauge theory is literally S7",
            "automorphism groups are irrelevant to emergent physics",
            "local gauge transformations have been constructed",
            "continuum gauge fields follow from finite relabeling quotient",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
