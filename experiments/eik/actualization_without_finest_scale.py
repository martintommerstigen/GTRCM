#!/usr/bin/env python3
"""Eik R104 — deterministic actualization can be coherent without a finest scale.

Purpose
-------
Combine two earlier GTRCM results:

R45:
  exact dynamics can be projectively consistent across arbitrarily many finite
  refinements without a selected finest finite level.

R94:
  if a next outcome is deterministic, the distinguishing information must be
  present in the current sufficient state; an external selector adds no
  explanation.

Question
--------
Does deterministic actualization therefore require a smallest hidden object?

No, mathematically.

Projective representation
-------------------------
For n>=1:
    X_n = Z / 2^n Z
    F_n(x) = x+1 mod 2^n
    p_n(x in X_(n+1)) = x mod 2^n.

Then:
    p_n F_(n+1) = F_n p_n.

A full compatible present can be represented by a coherent family
    (...,x_n,x_(n+1),...)
with p_n(x_(n+1))=x_n.

The componentwise next family
    (...,F_n(x_n),F_(n+1)(x_(n+1)),...)
is again compatible.

No terminal finite n is needed.

Finite-access fact
------------------
At a finite observed level k, a state x_k has 2^(M-k) distinct extensions to
any later finite level M>k.  Thus no finite scale fixes the whole finer present.

Yet every such extension projects to EXACTLY the same level-k trajectory
forever, because the dynamics commutes with projection.

Interpretation
--------------
A deterministic law can be scale-coherent without storing JA information in a
single "smallest thing."  The full determination may belong to a cross-scale
compatible present structure.  The inverse limit is only a mathematical REP of
that coherence, not a claim that nature is literally 2-adic or that a completed
global Omega is ontologically primitive.

Status: standard projective/inverse-limit mathematics / exact DER / DEM.
"""

import json

MIN_N=1
MAX_N=12


def size(n):
    return 1<<n


def F(n,x):
    return (x+1)%size(n)


def project(n,x):
    return x%size(n)


def iterate(n,x,t):
    return (x+t)%size(n)


def extensions(k,xk,M):
    return tuple(x for x in range(size(M)) if project(k,x)==xk)


def verify():
    commute=0
    for n in range(MIN_N,MAX_N):
        for x in range(size(n+1)):
            assert project(n,F(n+1,x))==F(n,project(n,x))
            commute+=1

    extension_cases=[]
    trajectory_checks=0

    for k in range(1,7):
        xk=(3*k+1)%size(k)
        for M in range(k+1,min(MAX_N,k+5)+1):
            ext=extensions(k,xk,M)
            assert len(ext)==1<<(M-k)

            # Distinct finer presents remain indistinguishable at level k for
            # the complete projected trajectory, audit a long common horizon.
            horizon=3*size(M)
            expected=[iterate(k,xk,t) for t in range(horizon)]
            for xM in ext:
                got=[project(k,iterate(M,xM,t)) for t in range(horizon)]
                assert got==expected
                trajectory_checks+=horizon

            extension_cases.append({
                "observed_level_k":k,
                "finer_level_M":M,
                "coarse_state":xk,
                "compatible_fine_states":len(ext),
                "audited_projected_horizon":horizon,
                "all_projected_trajectories_identical":True,
            })

    # Demonstrate that two compatible fine states can have different finer
    # trajectories while remaining identical at coarse level.
    k=4
    M=8
    xk=5
    ext=extensions(k,xk,M)
    a=ext[0]
    b=ext[-1]
    assert a!=b
    assert project(k,a)==project(k,b)==xk

    fine_difference_witness=None
    for t in range(size(M)):
        aa=iterate(M,a,t)
        bb=iterate(M,b,t)
        if aa!=bb:
            assert project(k,aa)==project(k,bb)
            fine_difference_witness={
                "t":t,
                "fine_a":aa,
                "fine_b":bb,
                "same_coarse":project(k,aa),
            }
            break
    assert fine_difference_witness is not None

    result={
        "status":"PASS",
        "levels_checked":[MIN_N,MAX_N],
        "projection_dynamics_commutation_checks":commute,
        "extension_cases":extension_cases,
        "projected_trajectory_state_checks":trajectory_checks,
        "fine_difference_same_coarse_witness":fine_difference_witness,
        "theorem_rep":(
            "A commuting family of deterministic dynamics on a projective "
            "system induces a deterministic componentwise dynamics on every "
            "compatible cross-scale present, without a terminal finite level."
        ),
        "claim":(
            "Deterministic actualization does not logically require a smallest "
            "hidden object or finest finite scale. Current determining structure "
            "can be distributed across a compatible hierarchy of scale-relative "
            "states while every finite closure has exact dynamics."
        ),
        "gtrcm_consequence":(
            "The alternative to fundamental stochastic JA need not be classical "
            "bottom-level particles. A GTRCM completion could instead be a "
            "scale-natural family of present relational closures. Finite-access "
            "observers would not thereby determine the complete finer present."
        ),
        "critical_warning":(
            "The inverse-limit object is a mathematical representation of "
            "cross-scale compatibility. Treating it as a pre-existing global "
            "Omega would violate the methodological point. GTRCM still must "
            "generate the physically realized scale maps and their dynamics."
        ),
        "not_claimed":[
            "nature is 2-adic",
            "actual quantum outcomes are deterministic",
            "there are infinitely many physical scales",
            "all physically useful scales are closed",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
