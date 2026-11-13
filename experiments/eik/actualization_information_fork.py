#!/usr/bin/env python3
"""Eik R94 — actualization information fork.

General finite deterministic fact
---------------------------------
Let Z_x be the fine-state fiber compatible with one current coarse state x.
Let a deterministic full dynamics induce next coarse outcome

    y : Z_x -> Y.

If m distinct next coarse outcomes occur, then any present selector/summary s(z)
that deterministically predicts y must distinguish at least m classes.
Equivalently:
    |S| >= m
and a fixed-length label needs at least ceil(log2 m) bits in the worst case.

The coarsest sufficient present selector is simply the partition of Z_x by
equal next outcome.

Thus "physicalizing the selector" does not create actualization information.
It identifies present fine/provenance structure that already determines which
coarse outcome will occur.

Fork
----
A) Deterministic/reversible fine closure:
   branch information is already present in current fine/provenance structure;
   apparent stochasticity comes from coarse access.

B) No present physical distinction determines the outcome:
   then no deterministic state-completion can select among multiple outcomes;
   actualization must be genuinely stochastic/non-deterministic at that level
   (or the state description was not complete).

There is no third explanatory gain from an external selector: it only relocates
the same distinction and raises the same question about its actual value.

Status: elementary finite information/partition DER / exhaustive DEM / GTRCM.
"""

from __future__ import annotations

from itertools import product
from math import ceil, log2
from collections import Counter
import json


def partitions(seq):
    """Generate set partitions of a tuple, canonically."""
    if not seq:
        yield ()
        return
    first=seq[0]
    for rest in partitions(seq[1:]):
        # New block.
        yield ((first,),)+rest
        # Insert in each existing block.
        for i in range(len(rest)):
            new=list(rest)
            new[i]=tuple(sorted((first,)+new[i]))
            # canonical block order
            new=tuple(sorted(new,key=lambda b:(min(b),len(b),b)))
            yield new


def unique_partitions(n):
    seen=set()
    for p in partitions(tuple(range(n))):
        canon=tuple(sorted((tuple(sorted(b)) for b in p),key=lambda b:(min(b),len(b),b)))
        if canon not in seen:
            seen.add(canon)
            yield canon


def sufficient(partition,outcomes):
    for block in partition:
        vals={outcomes[i] for i in block}
        if len(vals)>1:
            return False
    return True


def entropy_uniform_outcomes(outcomes):
    n=len(outcomes)
    c=Counter(outcomes)
    H=0.0
    for count in c.values():
        p=count/n
        H-=p*log2(p)
    return H


def audit(outcomes):
    n=len(outcomes)
    distinct=len(set(outcomes))
    suff=[]
    checked=0
    for p in unique_partitions(n):
        checked+=1
        if sufficient(p,outcomes):
            suff.append(p)

    min_classes=min(len(p) for p in suff)
    coarsest=[p for p in suff if len(p)==min_classes]

    assert min_classes==distinct
    assert len(coarsest)==1

    # Unique coarsest sufficient partition = outcome fibers.
    fibers=tuple(sorted(
        (
            tuple(i for i,y in enumerate(outcomes) if y==value)
            for value in sorted(set(outcomes))
        ),
        key=lambda b:(min(b),len(b),b),
    ))
    assert coarsest[0]==fibers

    return {
        "fine_states_in_current_macro_fiber":n,
        "distinct_next_coarse_outcomes":distinct,
        "partitions_checked":checked,
        "minimum_sufficient_selector_values":min_classes,
        "fixed_length_bits_lower_bound":ceil(log2(distinct)) if distinct>1 else 0,
        "uniform_fine_state_outcome_entropy_bits":entropy_uniform_outcomes(outcomes),
        "unique_coarsest_sufficient_partition":[list(b) for b in fibers],
    }


def verify():
    cases={
        "two_outcomes_balanced":(0,0,1,1),
        "three_outcomes":(0,0,1,1,2,2),
        "four_outcomes":(0,0,1,1,2,2,3,3),
        "four_outcomes_unbalanced":(0,0,0,0,1,2,3,3),
    }

    results={name:audit(outcomes) for name,outcomes in cases.items()}

    assert results["two_outcomes_balanced"]["fixed_length_bits_lower_bound"]==1
    assert results["three_outcomes"]["fixed_length_bits_lower_bound"]==2
    assert results["four_outcomes"]["fixed_length_bits_lower_bound"]==2

    result={
        "status":"PASS",
        "cases":results,
        "theorem":(
            "For deterministic next-outcome map y on one coarse-state fiber, "
            "the unique coarsest present selector sufficient for deterministic "
            "prediction is the partition into equal-y fibers. Its number of "
            "values equals the number m of distinct next outcomes."
        ),
        "gtrcm_actualization_fork":[
            "If full dynamics is deterministic/reversible, JA-distinguishing information is present now in fine/provenance structure even when a coarser individuation cannot access it.",
            "If no present physical distinction determines which of multiple outcomes occurs, a deterministic completion has not been supplied; actualization is genuinely stochastic/non-deterministic or the state is incomplete.",
        ],
        "claim":(
            "Adding a selector variable cannot explain actualization for free. "
            "In deterministic closure it merely exposes branch information "
            "already carried by the present fine state. Otherwise the selector's "
            "own actual value reintroduces the same JA question."
        ),
        "not_claimed":[
            "quantum measurement outcomes are deterministic",
            "fundamental stochasticity is ruled out",
            "Shannon entropy is fundamental thermodynamic entropy",
            "the selector must be stored in binary hardware",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
