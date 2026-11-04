#!/usr/bin/env python3
r"""Eik R55 — dyadic phase refinement: C4 can become dense, but U(1) needs topology.

Starting point
--------------
Earlier Eik work obtained, under explicit assumptions, a discrete quarter-turn
complex structure:
    J^2 = -I
which generates only
    {I,J,-I,-J} ~= C4.

Question
--------
Can scale refinement turn this finite phase grammar into continuous U(1)
without simply inserting U(1) at the start?

Nested phase groups
-------------------
Represent phase by x in R/Z. At level n:
    G_n = { k / 2^n mod 1 : k=0,...,2^n-1 } ~= C_{2^n}.

The old phase is preserved exactly under refinement:
    k/2^n = (2k)/2^(n+1).

Hence
    C4 = G_2 subset G_3 subset G_4 subset ...

The union is the dyadic rational subgroup of R/Z. It is countable and is NOT
itself U(1). With the standard circle metric, however, its mesh goes to zero
and its metric completion is R/Z ~= U(1).

This experiment checks the exact nested group structure and approximation
bounds. It also records the crucial NEG:
    algebraic refinement alone gives the Prüfer 2-group / dyadic torsion group,
    not continuous U(1).
A topology/metric/continuity principle is additional physical structure.

Status: known group/topological mathematics / exact DER / DEM / NEG / OPEN.
"""

from __future__ import annotations
from fractions import Fraction as F
import json

MIN_N = 2
MAX_N = 12


def norm_phase(x:F)->F:
    # Fraction mod 1 in [0,1)
    return x - (x.numerator // x.denominator)


def add_phase(x:F,y:F)->F:
    return norm_phase(x+y)


def group(n:int):
    den=1<<n
    return tuple(F(k,den) for k in range(den))


def circle_distance(x:F,y:F)->F:
    d=abs(x-y)
    return min(d,F(1)-d)


def nearest_grid_error(x:F,n:int)->F:
    """Exact distance to nearest level-n dyadic phase, no grid scan."""
    den=1<<n
    scaled=x*den
    floor=scaled.numerator//scaled.denominator
    frac=scaled-F(floor)
    return min(frac,F(1)-frac)/den


def verify():
    levels=[]
    previous=None

    for n in range(MIN_N,MAX_N+1):
        G=group(n)
        S=set(G)
        assert len(G)==1<<n

        # Finite cyclic group closure and generator order.
        step=F(1,1<<n)
        x=F(0)
        seen=[]
        for _ in range(1<<n):
            seen.append(x)
            x=add_phase(x,step)
        assert x==0
        assert len(set(seen))==1<<n
        assert set(seen)==S

        if previous is not None:
            # Exact embedding of every old phase into the finer level.
            assert set(previous).issubset(S)
            # Old generator becomes two steps of the new generator.
            old_step=F(1,1<<(n-1))
            new_step=F(1,1<<n)
            assert old_step==add_phase(new_step,new_step)

        mesh=F(1,1<<n)
        worst_nearest_bound=mesh/2

        # Exact local-cell audit. Translation invariance means it is enough to
        # test the 16 substeps inside one level-n mesh interval.
        audit_den=16*(1<<n)
        audit_points=[F(k,audit_den) for k in range(17)]
        errors=[nearest_grid_error(x,n) for x in audit_points]
        max_error=max(errors)
        assert max_error==worst_nearest_bound

        levels.append({
            "n":n,
            "group_order":len(G),
            "generator":str(step),
            "mesh":str(mesh),
            "max_nearest_error_on_finer_audit_grid":str(max_error),
            "theoretical_half_mesh_bound":str(worst_nearest_bound),
        })
        previous=G

    # The finite union through MAX_N is still finite/countable structure,
    # illustrating that no finite stage is U(1).
    finite_union=set()
    for n in range(MIN_N,MAX_N+1):
        finite_union.update(group(n))
    assert len(finite_union)==1<<MAX_N

    # Quarter-turn C4 is exactly level n=2.
    assert set(group(2))=={F(0),F(1,4),F(1,2),F(3,4)}

    result={
        "status":"PASS",
        "levels_checked":[MIN_N,MAX_N],
        "C4_is_level_2":True,
        "nested_exact_inclusions":True,
        "old_generator_equals_two_finer_steps":True,
        "levels":levels,
        "finite_union_through_max_level":len(finite_union),
        "algebraic_direct_limit":(
            "dyadic rational phases mod 1 / Prüfer-2-type torsion structure; "
            "countable, not U(1)"
        ),
        "metric_completion_with_standard_circle_metric":"R/Z ~= U(1)",
        "claim":(
            "A nested hierarchy of discrete 2^n phase groups can refine the C4 "
            "quarter-turn structure to a dense subgroup of the circle. Continuous "
            "U(1) appears only after adding/computing a suitable topological "
            "completion; it is not produced by finite algebraic refinement alone."
        ),
        "gtrcm_consequence":(
            "The earlier C4 result is not a dead end, but scale refinement alone "
            "does not derive electromagnetic U(1). GTRCM would still need to "
            "generate why phase resolution refines coherently AND why a physical "
            "continuity/metric structure makes the completion operationally real."
        ),
        "not_claimed":[
            "nature has dyadic phase levels",
            "the standard circle metric is derived from P0-P11",
            "U(1) gauge theory follows from phase-group completion",
            "Born rule follows from dense phase refinement",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
