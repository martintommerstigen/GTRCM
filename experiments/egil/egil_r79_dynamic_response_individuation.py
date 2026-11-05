#!/usr/bin/env python3
"""Egil R79: 'noe blir noe når det er noe for noe' as dynamic response
equivalence, NOT a claim that four represented histories are primordial.

Sources: Martin GTRCM P1a/P5/P6/P10 -> Eik context-gluing ->
Kime same-effect different-future -> Egil R71 loss of reflexive access
and R76 physical contact chains -> R77 infinity -> R79.

Given a finite REP of response histories H and actually AVAILABLE
physical comparison contacts C, define h ~_C k iff every allowed
contact has identical physically reported responses for h/k.
This is a conditional operational *identity*, not primordial equality.

If available contacts grow and the response law for old contacts is
held fixed, ~ can only refine (separate more differences).
If contacts are LOST, ~ may coarsen. If a physical contact changes
existing response operators too, neither inclusion is guaranteed.
Unbounded coinductive models can attach such local operational
repertoires at infinitely many levels; no single absolute partition
must govern all contexts.

No awareness, physical spontaneous probe birth, Born or gravity derived.
"""
from itertools import combinations,chain
from collections import defaultdict

HISTORY=("a","b","c","d")
RESPONSES={
  "p": dict(zip(HISTORY,(0,0,1,1))),
  "q": dict(zip(HISTORY,(0,1,0,1))),
  "r": dict(zip(HISTORY,(0,1,1,0))),
}
PROBES=tuple(RESPONSES)

def partition(available, response=RESPONSES):
    rows=defaultdict(set)
    for h in HISTORY:
        signature=tuple(response[c][h] for c in sorted(available))
        rows[signature].add(h)
    return frozenset(frozenset(v) for v in rows.values())

def refines(fine,coarse):
    return all(any(a<=b for b in coarse) for a in fine)

def subsets(items):
    return tuple(frozenset(combo)
                 for k in range(len(items)+1)
                 for combo in combinations(items,k))

def main():
    csets=subsets(PROBES)
    assert len(csets)==8
    for smaller in csets:
        for bigger in csets:
            if smaller<=bigger:
                assert refines(partition(bigger),partition(smaller))
    # Different prior potential histories are ONE individuation under
    # p, but they become DIFFERENT for q; a concrete comparison matters.
    p_only=partition({"p"})
    pq=partition({"p","q"})
    assert p_only==frozenset((frozenset({"a","b"}),frozenset({"c","d"})))
    assert len(pq)==4
    assert refines(pq,p_only)
    # A contact capacity can be destroyed and operational difference
    # can STOP being physically identifiable; history need not vanish.
    after_loss=partition({"p"})
    assert len(after_loss)==2
    assert not refines(after_loss,pq)
    # A physical contact can also change what a previous probe does.
    # Keeping the old probe name p does NOT make old response function
    # physically invariant. Check nonmonotone identity after change.
    changed={
        "p":dict(zip(HISTORY,(0,1,0,1))),
        "q":dict(zip(HISTORY,(0,0,1,1))),
        "r":dict(zip(HISTORY,(0,1,1,0)))
    }
    old=partition({"p"},RESPONSES)
    new=partition({"p"},changed)
    assert not refines(new,old) and not refines(old,new)
    # This is logical counterexample to fixed objects independent of
    # context, not evidence of global relativism. If probes can compare
    # the contexts physically, that new comparator is new physics.
    print("R79 eight physically modeled contact repertoires PASS")
    print("R79 all 27 subset-inclusion checks PASS")
    print("R79 p-only partition:",sorted(map(sorted,p_only)))
    print("R79 p+q partition:",sorted(map(sorted,pq)))
    print("R79 losing q merges previously individuated distinctions PASS")
    print("R79 same p-label, changed physical response breaks even "
          "monotone inclusion of operational identifications PASS")
    print("R79 limitation: fixed four H and three probe names are "
          "analyst representations, not elementary things.")
    print("R79 NO-GEN: no physical origin of comparisons or actual "
          "response law and no universal physical identity proved.")
    print("ALL R79 CHECKS PASS")

if __name__=="__main__":
    main()
