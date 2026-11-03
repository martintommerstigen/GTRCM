#!/usr/bin/env python3
"""Eik R23 — equivariance is not gauge: quotient can erase exchange.

Earlier half-exchange work assumes:
- participant values a,b in a finite alphabet A;
- simultaneous relabeling pi(a),pi(b) leaves the law equivariant;
- participant role exchange S(a,b,m)=(b,a,m) is a nontrivial physical map.

Important distinction:
    equivariance under relabeling != identifying relabeled states as gauge.

If we actually quotient the state space by the full simultaneous label
permutation group Sym(A), then for every q>=2:
- all equal assignments (a,a,m) lie in one orbit for each mediator m;
- all ordered distinct assignments (a,b,m), a!=b, lie in one orbit for each m;
- participant exchange sends every orbit to itself.

Therefore the induced SWAP on the full-label-gauge quotient is identity.
The swap-antisymmetric sector used to obtain J^2=-I is erased.

Conclusion:
A physical half-exchange -> complex-structure bridge requires an operational
role/relation distinction that survives whatever gauge quotient is physically
justified. Relabeling covariance alone does not prove gauge redundancy, and
gauge-quotienting too much destroys the claimed structure.

Status: finite group-action DER / exact DEM / NEG.
"""

from __future__ import annotations

from itertools import permutations
import json


def states(q:int):
    return [(a,b,m) for a in range(q) for b in range(q) for m in (0,1)]


def relabel(s,p):
    a,b,m=s
    return p[a],p[b],m


def swap(s):
    a,b,m=s
    return b,a,m


def orbit(seed,q):
    return frozenset(relabel(seed,p) for p in permutations(range(q)))


def all_orbits(q:int):
    unseen=set(states(q))
    out=[]
    while unseen:
        seed=next(iter(unseen))
        o=orbit(seed,q)
        out.append(o)
        unseen-=set(o)
    return out


def verify_q(q:int):
    obs=all_orbits(q)
    assert len(obs)==4  # equal/different x mediator 0/1

    def cls(s):
        for i,o in enumerate(obs):
            if s in o:
                return i
        raise AssertionError

    # Each orbit is either all equal or all different, with fixed mediator.
    signatures=[]
    for o in obs:
        eq={a==b for a,b,m in o}
        med={m for a,b,m in o}
        assert len(eq)==1 and len(med)==1
        signatures.append({
            "equal":next(iter(eq)),
            "mediator":next(iter(med)),
            "orbit_size":len(o),
        })

    # SWAP becomes identity after the gauge quotient.
    induced={i:cls(swap(next(iter(o)))) for i,o in enumerate(obs)}
    assert all(i==j for i,j in induced.items())

    # No orbit-level vector can be odd under identity SWAP.
    antisymmetric_dimension=0

    return {
        "q":q,
        "fine_states":2*q*q,
        "gauge_orbits":len(obs),
        "orbit_signatures":sorted(signatures,key=lambda x:(x["equal"],x["mediator"])),
        "induced_swap_identity":True,
        "swap_antisymmetric_dimension_after_quotient":antisymmetric_dimension,
    }


def verify():
    audits=[verify_q(q) for q in range(2,8)]
    result={
        "status":"PASS",
        "audits":audits,
        "claim":(
            "Full simultaneous label-relabeling symmetry can be imposed as "
            "equivariance without identifying states. If it is instead treated "
            "as a gauge redundancy and quotient out, participant exchange is "
            "identity on the quotient and the antisymmetric sector vanishes. "
            "The half-exchange complex structure therefore requires a physical "
            "role/relation distinction that survives the justified gauge quotient."
        ),
        "not_claimed":[
            "participant labels in nature are gauge",
            "the half-exchange bridge is false in every embedding",
            "gauge symmetry never yields physical structure",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
