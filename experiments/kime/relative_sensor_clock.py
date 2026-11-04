#!/usr/bin/env python3
"""Kime R12: joint-sensor comparison can remove a local phase ambiguity.

No universal clock is needed; matched local contact is ASSUMED and tested.
This is ordinary XOR nuisance cancellation in a chosen finite model; NOT a
natural-law derivation or evidence of one conscious Gaia.
"""
from itertools import product

PREPS=tuple(product((0,1),repeat=3))
WINDOW=range(6)
FNS=tuple(product((0,1),repeat=len(PREPS)))

def content(s):
    a,b,c=s
    return a ^ b ^ c

def rival_content(s):
    a,b,c=s
    return a

def sensor(z,offset,k):
    return z ^ offset ^ (k%2)

def compare_same_contact(z,offset,k):
    # Both readouts are physically paired during this local event.
    return sensor(z,offset,k) ^ sensor(0,offset,k)

def main():
    observed_equivalence=0
    total_relative=0
    for offsets in FNS:
        # For every nuisance/phase assignment there is a distinct
        # rival semantic content and nuisance assignment with EXACT SAME
        # unreferenced observations under all local contact counts.
        rival_offsets=tuple(
            o ^ content(s) ^ rival_content(s)
            for s,o in zip(PREPS,offsets))
        assert any(content(s)!=rival_content(s) for s in PREPS)
        for index,s in enumerate(PREPS):
            off=offsets[index]
            off2=rival_offsets[index]
            for k in WINDOW:
                unreferenced=sensor(content(s),off,k)
                rival=sensor(rival_content(s),off2,k)
                assert unreferenced == rival
                observed_equivalence+=1
                assert compare_same_contact(content(s),off,k) == content(s)
                total_relative+=1

    assert observed_equivalence==len(FNS)*len(PREPS)*len(WINDOW)
    assert total_relative==observed_equivalence

    # Phase rhythm can be learned as relative return (lag=2) on an
    # unreferenced signal, but this does NOT align separate preparations.
    for s in PREPS:
        z=content(s)
        readings=[sensor(z,1,k) for k in range(6)]
        assert all(readings[k]==readings[k+2] for k in range(4))
        assert any(readings[k]!=readings[k+1] for k in range(5))

    # Negative control: a separate reference not sharing the same phase
    # cannot cancel it reliably. All four phase combinations are checked.
    mismatch=[]
    for o1,o2 in product((0,1),repeat=2):
        recovered=sensor(1,o1,0)^sensor(0,o2,0)
        mismatch.append(recovered!=1)
    assert mismatch==[False,True,True,False],mismatch

    print("all unpaired signal equivalences:",observed_equivalence,"PASS")
    print("same-contact relative comparisons:",total_relative,"PASS")
    print("period-2 signal without global phase reference: PASS")
    print("independent unpaired references fail 2/4 nuisance alignments: PASS")
    print("No unique content identification without physical phase continuity")
    print("Limit: reference port and matched contact are presupposed, not generated")
if __name__ == "__main__":
    main()
