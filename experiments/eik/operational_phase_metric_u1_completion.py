#!/usr/bin/env python3
r"""Eik R56 — operational event-depth metric completes dyadic phases to U(1).

R55 left a precise gap:
    C4 -> C8 -> ... 
is algebraically only a countable dyadic torsion group. Continuous U(1)
requires a topology/metric.

GTRCM-motivated construction
----------------------------
At level n, let phase states be the cycle C_N with N=2^n.
The primitive phase generator moves one edge:
    k -> k+1 mod N.

Define operational distance by minimum generator-event depth, normalized by one
complete cycle:

    d_n(k,l) = min(|k-l|, N-|k-l|) / N.

This is not an externally chosen Euclidean coordinate distance. It is built from
the actual adjacency/generator graph plus the convention that one full phase
cycle has unit circumference.

Refinement embeds old phase k as 2k at the next level. Then exactly

    d_{n+1}(2k,2l) = d_n(k,l).

Thus all finite phase spaces sit isometrically inside one metric direct limit.
The mesh is 1/2^n, so the union is dense in its metric completion. This
completion is the circle group R/Z ~= U(1).

Important remaining assumption
------------------------------
The normalization "one complete cycle = 1" and the coherent primitive adjacency
across scales are physical structure. R56 shows how topology can be generated
from an operational contact grammar; it does not derive why nature has that
grammar.

Status: known cycle-metric/completion mathematics / exact DER / DEM / OPEN.
"""

from fractions import Fraction as F
import json

MIN_N=2
MAX_N=10


def N(n:int)->int:
    return 1<<n


def d(n:int,k:int,l:int)->F:
    m=N(n)
    delta=abs(k-l)%m
    steps=min(delta,m-delta)
    return F(steps,m)


def embed(k:int)->int:
    return 2*k


def add(n:int,k:int,a:int)->int:
    return (k+a)%N(n)


def verify():
    isometry_checks=0
    translation_checks=0
    levels=[]

    for n in range(MIN_N,MAX_N):
        m=N(n)

        # Exact isometry under refinement for every pair of old phase states.
        for k in range(m):
            for l in range(m):
                assert d(n+1,embed(k),embed(l))==d(n,k,l)
                isometry_checks+=1

        # Group translations are exact isometries.
        for k in range(m):
            for l in range(m):
                # Enough to audit all unit translations; powers then follow.
                assert d(n,add(n,k,1),add(n,l,1))==d(n,k,l)
                translation_checks+=1

        # Every new fine point is at most half a coarse mesh from an embedded
        # old point. Odd points are exactly half-mesh away.
        fine_m=N(n+1)
        embedded={2*k for k in range(m)}
        errors=[]
        for x in range(fine_m):
            err=min(d(n+1,x,y) for y in embedded)
            errors.append(err)
        max_error=max(errors)
        expected=F(1,1<<(n+1))
        assert max_error==expected

        levels.append({
            "n":n,
            "states":m,
            "primitive_event_length":str(F(1,m)),
            "next_level_max_distance_to_old_embedded_set":str(max_error),
        })

    # Algebraic identity behind every refinement, independent of audit bound:
    # min(|2k-2l|,2N-|2k-2l|)/(2N)
    # = min(|k-l|,N-|k-l|)/N.
    algebraic_refinement_identity = True

    result={
        "status":"PASS",
        "levels_checked":[MIN_N,MAX_N],
        "refinement_isometry_checks":isometry_checks,
        "generator_translation_isometry_checks":translation_checks,
        "all_refinement_embeddings_isometric":True,
        "algebraic_refinement_identity":algebraic_refinement_identity,
        "all_primitive_phase_translations_isometric":True,
        "levels":levels,
        "metric_direct_limit":"dyadic phases with normalized event-depth/cycle metric",
        "completion":"circle R/Z, hence topological group U(1)",
        "claim":(
            "The missing topology in R55 can be supplied by an operational "
            "distance derived from primitive generator-event depth. Coherent "
            "dyadic refinement preserves this distance exactly, and the metric "
            "completion is the circle group."
        ),
        "gtrcm_consequence":(
            "A continuous phase space need not be ontologically primitive: it "
            "can arise as completion of increasingly fine operational contact "
            "structure. This is a real bridge from GTRCM-style reachability to "
            "U(1)-type topology, but only conditional on the cycle grammar and "
            "cross-scale normalization being generated physically."
        ),
        "not_claimed":[
            "electromagnetism is derived",
            "Born probabilities follow",
            "one full phase cycle must physically have unit length",
            "nature has dyadic refinement",
            "the cycle grammar follows from P0-P11",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
