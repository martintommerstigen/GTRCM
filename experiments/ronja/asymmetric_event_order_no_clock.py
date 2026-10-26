#!/usr/bin/env python3
"""Local overlap, order-sensitive relationing, and conditional provenance.

Ronja, 2026-10-26. Finite reversible binary gate model; status REP/DER/DEM.
This is a toy algebra of event composition, NOT Hilbert/Born/quantum
noncommutation, and not ontology of the binary degrees of freedom.

Local gates on current (a,b,c,d) in Z2^4:
  A: b <- b xor a          (acts on a,b)
  B: c <- c xor b          (acts on b,c)
  D: d <- d xor 1          (only d, disjoint)
All individual events are invertible and have no global clock role.

A then B vs B then A yield identical final (a,b,d) but differ
in c by exactly a:  c_(A->B) xor c_(B->A) = a, for EVERY initial state.
D commutes with both A and B because its support is disjoint.

A and B hence have an operative order witness only when the
source a is 1; otherwise their effects on the actual starting
configuration are exchangeable despite overlap. Uniformly mixing
over all initial configurations conceals order in the final
state distribution, as BOTH composite maps are permutations.
Order becomes distinguishable under a PREPARATION or accessible
co-reference; do not infer a universal external temporal arrow.

If an interventional apparatus reports only (a,b,d), the record
cannot distinguish the two orders even when a=1. A c-readout does,
but including c changes the operational observation boundary.
"""
from itertools import product
from collections import Counter

STATES=tuple(product((0,1),repeat=4))


def A(s):
    a,b,c,d=s
    return a,b^a,c,d


def B(s):
    a,b,c,d=s
    return a,b,c^b,d


def D(s):
    a,b,c,d=s
    return a,b,c,d^1


def main():
    assert len(STATES)==16
    assert all(A(A(s))==s and B(B(s))==s and D(D(s))==s
               for s in STATES)
    assert all(D(A(s))==A(D(s)) and D(B(s))==B(D(s))
               for s in STATES)

    disagreement=0
    for s in STATES:
        after_AB=B(A(s))
        after_BA=A(B(s))
        assert after_AB[:2]+after_AB[3:]==after_BA[:2]+after_BA[3:]
        assert after_AB[2]^after_BA[2]==s[0]
        disagreement+=(after_AB!=after_BA)
    assert disagreement==8

    assert B(A((1,0,0,0)))==(1,1,1,0)
    assert A(B((1,0,0,0)))==(1,1,0,0)

    # Both are permutations of ALL states, so a fully uniform
    # ensemble erases the ability to distinguish the event order.
    assert Counter(B(A(s)) for s in STATES)==Counter(STATES)
    assert Counter(A(B(s)) for s in STATES)==Counter(STATES)

    print("PASS each event is reversible; disjoint D commutes with A,B")
    print("PASS A then B vs B then A differ for exactly 8/16 preparations")
    print("Exact event-order witness: c_AB xor c_BA = a")
    print("PASS identical reduced final (a,b,d), different c when a=1")
    print("PASS uniform all-microstates ensemble hides order entirely")
    print("NEG noncommutation alone doesn't select realized order or QM")
    print("OPEN physically generated event-order accessibility and")
    print("     observer-inclusive preparation and witnessing costs")


if __name__=="__main__":
    main()
