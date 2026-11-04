#!/usr/bin/env python3
"""Kime R34: contextwise consistency != one global scalar potential.

Four oriented changes around a closed ring are +1 in Z_m. Every proper
three-edge context has m valid assignments; all four have gcd/phase-based
obstruction unless 4=0 mod m. This is a finite gauge/cochain witness,
related to Eik R67, R81, Roger R54 and classical sheaf/contextuality.

No physical world is inconsistent: a connection with nonzero loop flux
is a perfectly globally defined edge assignment. What fails is one
single-valued scalar potential that would generate ALL edge data.
"""
from itertools import product,combinations

EDGES=((0,1),(1,2),(2,3),(3,0))

def satisfy(v,edge,m):
    i,j=EDGES[edge]
    return (v[j]-v[i])%m==1

def count_assignments(m,edges):
    return sum(all(satisfy(v,e,m) for e in edges)
               for v in product(range(m),repeat=4))

def main():
    for m in (2,3,4,5,6):
        triple=[count_assignments(m,es) for es in combinations(range(4),3)]
        assert triple==[m]*4,(m,triple)
        global_count=count_assignments(m,range(4))
        expected=m if 4%m==0 else 0
        assert global_count==expected,(m,global_count)
        print('comparison group Z_%d: each 3-edge patch %d global 4-edge %d, holonomy %d'%(
              m,m,global_count,4%m))
    # No loss of a physical edge-level representation with nonzero flux.
    # The whole edge assignment (1,1,1,1) exists in every Z_m.
    # Failure concerns its exact 0-cochain derivative representation.
    print('PASS all finite 2..6 group exact enumeration')
    print('NEG: local potentials cannot always be glued to a single scalar potential')
    print('POS: globally defined non-exact connection can still exist without scalar potential')
    print('LIMIT: graph, orientation, local comparison group, simultaneous constraints REP')
if __name__=='__main__':main()
