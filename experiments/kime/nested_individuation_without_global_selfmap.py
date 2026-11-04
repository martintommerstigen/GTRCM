#!/usr/bin/env python3
"""Kime R13: a local participation can be individuated at several scales.

Martin/GTRCM: nonexclusive individuation; Egil's 2026-11-04 Gaia dialogue.
REP only: discrete bits and XOR are assumed. No Gaia consciousness claim.
A's accessible joint response requires a physically accessible and revocable
comparison with B, not an imaginary omniscient point of view.
"""
from itertools import product

WORLDS = tuple(product((0,1),repeat=2))

def a_only(world):
    a,b=world
    return a

def joint(world):
    a,b=world
    return a^b

def dialogue(world, b_contact):
    a,b=world
    if not b_contact:
        return (a, None)  # refusal is NOT a false zero
    return (a, a^b)

def classes(measure):
    obs={}
    for world in WORLDS:
        obs.setdefault(measure(world),[]).append(world)
    return obs

def main():
    assert len(classes(a_only))==2
    assert len(classes(joint))==2
    assert len(classes(lambda w: dialogue(w, False)))==2
    assert len(classes(lambda w: dialogue(w, True)))==4

    # Joint comparison is not computed by either local register alone:
    for a in (0,1):
        assert joint((a,0))!=joint((a,1))
    for b in (0,1):
        assert joint((0,b))!=joint((1,b))

    # Same event (a changes) is consequential at both selected scales.
    start=(0,0); changed_a=(1,0)
    assert a_only(start)!=a_only(changed_a)
    assert joint(start)!=joint(changed_a)

    # A change of BOTH local parts can be invisible through one global
    # projection. That does not erase the concrete change in the whole history.
    changed_both=(1,1)
    assert a_only(start)!=a_only(changed_both)
    assert joint(start)==joint(changed_both)
    assert dialogue(start,True)!=dialogue(changed_both,True)

    # Changing only B can be invisible to A while relevant to the joint
    # comparison. 'For A' and 'for the joint contact' are different questions.
    changed_b=(0,1)
    assert a_only(start)==a_only(changed_b)
    assert joint(start)!=joint(changed_b)

    # All possible local A histories are compatible with two different Bs:
    # A has no global overview, yet physical comparison makes the relation
    # operative if B participates in that particular event.
    for a in (0,1):
        assert dialogue((a,0),False)==dialogue((a,1),False)
        assert dialogue((a,0),True)!=dialogue((a,1),True)

    print("local A distinctions:",len(classes(a_only)))
    print("joint-only response distinctions:",len(classes(joint)))
    print("A without shared comparison:",len(classes(lambda w:dialogue(w,False))))
    print("A with B accepted contact:",len(classes(lambda w:dialogue(w,True))))
    print("same event distinguishes local and joint: PASS")
    print("different joint histories can share a coarse projection: PASS")
    print("absence of global overview does not prevent joint distinction: PASS")
    print("contact refusal encoded as None, never as zero: PASS")
    print("LIMIT: parts, input, phase, permissions and XOR comparator are given REP.")
if __name__=="__main__":main()
