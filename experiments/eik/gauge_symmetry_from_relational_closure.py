#!/usr/bin/env python3
"""Eik R96 — finite gauge symmetry derived from relational closure.

Compare two anonymous 7-locus relational regimes:

A) Cycle C7
   - 7 participant-loci
   - 7 dyadic events
   - graph automorphisms are the relabelings that preserve adjacency.

B) Fano plane PG(2,2)
   - 7 participant-loci
   - 7 ternary events/lines
   - point relabelings are physical gauge candidates only if they preserve the
     full set of event triples.

Exhaust all 7! = 5040 permutations.

Exact counts:
- Aut(C7) = 14 = |D7|
- Aut(Fano) = 168

Thus the admissible label-gauge group is fixed by relational incidence itself
once the regime is given; richer incidence supports richer symmetry.

This does NOT derive continuous gauge fields or Standard Model groups.

Status: finite group/incidence DER / exhaustive DEM / GTRCM interpretation.
"""

from itertools import permutations
import json

V=tuple(range(7))
PERMS=tuple(permutations(V))


def canon_edge(a,b):
    return tuple(sorted((a,b)))


CYCLE_EDGES=frozenset(
    canon_edge(i,(i+1)%7)
    for i in V
)


# Fano lines from the standard cyclic difference-set construction.
# Lines: {i, i+1, i+3} mod 7.
FANO_LINES=frozenset(
    tuple(sorted((i%7,(i+1)%7,(i+3)%7)))
    for i in V
)
assert len(FANO_LINES)==7


def cycle_preserved(p):
    image=frozenset(canon_edge(p[a],p[b]) for a,b in CYCLE_EDGES)
    return image==CYCLE_EDGES


def fano_preserved(p):
    image=frozenset(
        tuple(sorted(p[x] for x in line))
        for line in FANO_LINES
    )
    return image==FANO_LINES


def compose(p,q):
    # p after q
    return tuple(p[q[i]] for i in V)


def inverse(p):
    out=[0]*7
    for i,j in enumerate(p):
        out[j]=i
    return tuple(out)


def is_abelian(group):
    G=set(group)
    assert all(inverse(g) in G for g in group)
    for a in group:
        for b in group:
            if compose(a,b)!=compose(b,a):
                return False
    return True


def verify():
    aut_cycle=[p for p in PERMS if cycle_preserved(p)]
    aut_fano=[p for p in PERMS if fano_preserved(p)]

    assert len(aut_cycle)==14
    assert len(aut_fano)==168

    # Closure sanity.
    for G in (aut_cycle,aut_fano):
        S=set(G)
        ident=tuple(V)
        assert ident in S
        assert all(inverse(g) in S for g in G)
        # Full O(|G|^2) closure is small enough.
        assert all(compose(a,b) in S for a in G for b in G)

    # D7 is nonabelian for n=7; Fano automorphism group is also nonabelian.
    assert not is_abelian(aut_cycle)
    assert not is_abelian(aut_fano)

    # Both act transitively on the 7 loci.
    for G in (aut_cycle,aut_fano):
        orbit0={g[0] for g in G}
        assert orbit0==set(V)

    result={
        "status":"PASS",
        "permutations_exhausted":len(PERMS),
        "cycle_C7":{
            "relations":7,
            "event_arity":2,
            "automorphisms":len(aut_cycle),
            "group_order_expected_D7":14,
            "transitive_on_loci":True,
            "abelian":False,
        },
        "fano_PG2_2":{
            "relations":7,
            "event_arity":3,
            "automorphisms":len(aut_fano),
            "known_group_order":168,
            "transitive_on_loci":True,
            "abelian":False,
        },
        "claim":(
            "Once a relational incidence regime is fixed, the label changes that "
            "are physically invisible are not arbitrary: they form its "
            "automorphism group. Different self-dual closures generate different "
            "finite gauge-symmetry candidates without naming a group in advance."
        ),
        "gtrcm_consequence":(
            "Gauge-like relabeling freedom can be downstream of individuation "
            "structure. The dyadic cycle sector naturally carries D_N symmetry; "
            "higher-arity self-dual sectors can carry much richer non-Abelian "
            "symmetry. The remaining physics problem is what relational regime "
            "is generated and how/if a continuum local gauge theory emerges."
        ),
        "not_claimed":[
            "Aut(Fano) is a Standard Model gauge group",
            "finite automorphism symmetry is already Yang-Mills gauge symmetry",
            "nature uses seven loci",
            "self-duality alone selects the physical sector",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
