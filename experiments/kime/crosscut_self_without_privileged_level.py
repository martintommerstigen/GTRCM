#!/usr/bin/env python3
"""Kime R15: two genuine, overlapping individuation partitions need not nest.

GTRCM P1a: "for something" makes contact-context explicit.
No pre-identified global "self" is selected by mathematical structure here.
An experiment on known binary carriers, not a generative ontology.
"""
from itertools import combinations, product

STATES = tuple(product((0,1),repeat=2))  # not primitive ontology
PROBES = {
    "A": lambda state: state[0],
    "B": lambda state: state[1],
    "joint": lambda state: state[0]^state[1],
}
def equivalence(probes):
    eq=set()
    for i,j in combinations(STATES,2):
        if all(PROBES[k](i)==PROBES[k](j) for k in probes):
            eq.add((i,j))
    return frozenset(eq)

def classes(probes):
    readings={}
    for state in STATES:
        key=tuple(PROBES[k](state) for k in probes)
        readings.setdefault(key,[]).append(state)
    return tuple(readings.values())

def main():
    A=equivalence(("A",));B=equivalence(("B",));J=equivalence(("joint",))
    assert len(classes(("A",)))==2
    assert len(classes(("B",)))==2
    assert len(classes(("joint",)))==2
    assert len(classes(("A","B")))==4
    assert A != B and A != J and B != J
    # Neither A, B, nor joint constitutes a universal best hierarchy.
    for left,right in ((A,B),(B,J),(J,A)):
        assert not(left <= right) and not(right <= left)
    # All three are physically compatible simultaneous descriptions
    # of a given single preparation, even when their quotient classes
    # have different, crossing boundaries.
    for state in STATES:
        assert PROBES["joint"](state)==(
            PROBES["A"](state)^PROBES["B"](state))
    # Adding a physically accessible probe can only refine equivalence,
    # provided preparation, sensor meaning and dynamics stay held fixed.
    assert equivalence(("A","B"))==A & B == frozenset()
    print("A classes",classes(("A",)))
    print("B classes",classes(("B",)))
    print("joint classes",classes(("joint",)))
    print("A,B,joint partitions mutually crosscut: PASS")
    print("A+B common refinement has four distinguishable states: PASS")
    print("the same actual preparation realizes all three reports: PASS")
    print("NEG: no single tree of nested ontological identities follows")
    print("LIMIT: fixed prepared states and reliable probes freely presupposed")
if __name__ == "__main__":
    main()
