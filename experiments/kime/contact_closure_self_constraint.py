#!/usr/bin/env python3
"""Kime R104 — constraint self-generation by closing a LOCAL relational
comparison loop in a finite *instrument context*; not fundamental
nodes, matter, whole universe, or a global law selector.

Chosen physical-math REP: no absolute position needed, only relative
responses d_i in Z_m on a chain of n already-represented contacts.
When a physically new contact joins last to first with claimed
single-valued FLAT comparison, its relative response is NOT a new
free physical value; it is forced to be minus the composed path:
 d_closed = -sum_i d_i mod m.

This relation is an elementary exactness/coboundary compatibility
constraint. It requires chosen group, composition, flatness, global
single-valued comparison and a real loop contact. If a *curved*
connection/holonomy is allowed, nonzero total loop is not physically
impossible; it becomes the observable loop effect. Thus no arbitrary
NEI for curved physics.

The loop closes because the contact changes which comparisons are
simultaneously meaningful, not because a cosmic optimizer chooses a
best configuration. For each m, all gauge choices of absolute potentials
are equivalent; no preferred origin.

No actual quantum/U(1)/gravity law has been derived from P0.
"""
from itertools import product
from math import prod

def partial_potentials(d,m):
    p=[0]
    for r in d:p.append((p[-1]+r)%m)
    return tuple(p)

def compatible_closed(d,last,m):
    return (sum(d)+last)%m==0

def main():
    count=0
    for m,n in product((2,3,5,7),range(2,10)):
        # Exhaust only bounded contexts, sampled deterministic full Cartesian
        choices=list(product(range(m),repeat=min(n-1,3)))
        for seed in choices:
            d=tuple(seed[k % len(seed)] for k in range(n-1))
            forced=(-sum(d))%m
            valid=[candidate for candidate in range(m)
                   if compatible_closed(d,candidate,m)]
            assert valid==[forced]
            p=partial_potentials(d,m)
            assert len(p)==n
            assert (p[0]-p[-1])%m==forced
            # No absolute potential fixed by differences: every global
            # offset gives the same operational comparison data.
            for shift in range(m):
                rotated=[(x+shift)%m for x in p]
                assert all((rotated[j+1]-rotated[j])%m==d[j]
                           for j in range(n-1))
                assert (rotated[0]-rotated[-1])%m==forced
            # Changing ONE actual comparison consequence forces a change
            # of the new closing contact, if flatness retained.
            for k in range(len(d)):
                newer=list(d);newer[k]=(newer[k]+1)%m
                assert (-sum(newer))%m==(forced-1)%m
            # Nonzero holonomy is ALLOWED if flatness is not required.
            for candidate in range(m):
                holonomy=(sum(d)+candidate)%m
                assert holonomy==0 if candidate==forced else holonomy!=0
            count+=1
    print('PASS',count,'exact finite context group-composition checks')
    print('Derived FLAT closing-contact value from prior relative changes,'
          ' no absolute substrate location and no objective maximization.')
    print('Nonzero holonomy is NOT logically forbidden, only incompatible'
          ' with the stated flat/single-valued interface assumption.')
    print('LIMIT: Z_m, loop, composition, flatness and physical contact are'
          ' selected REP; no natural K or experienced subject derived.')
if __name__=='__main__':main()
