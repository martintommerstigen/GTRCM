#!/usr/bin/env python3
"""Kime R106 — pairwise coherent local perspectives need not compose
into ONE global classical assignment: odd cycle contextual obstruction.

Chosen symbolic representation, NOT a model of phenomenal experience:
every local pair-edge says its two outcomes are opposite, with uniform
P(0,1)=P(1,0)=1/2. At every single-site overlap the local perspective
has the SAME fair marginal P(0)=P(1)=1/2.

For an N-cycle: constraints x_i XOR x_(i+1)=1 for all i mod N.
Sum all equations mod2: 0=N mod2. So for odd N there is NO single
global assignment obeying all locally admissible constraints.
For even N there are EXACTLY 2 (alternating patterns).
Every proper edge context is consistent; local compatibility
across intersections DOES NOT FORCE a global noncontextual section.

This is standard graph frustration/sheaf contextuality, not a new
mathematical theorem or an empirical demonstration of quantum effects.
A contextual empirical theory can be REAL without having classical
global hidden assignments; 'no global section' NEVER implies
physical reality does not exist.

Relevance: even if every operative individuation has a relational
perspective, a single encompassing subject / phenomenal first person
does not follow merely from compatible local interfaces. Standard
panpsychist COMBINATION PROBLEM remains, and empirical consciousness
cannot be inferred from XOR constraints.

No one has derived inner experience or a universal actualization K.
"""
from itertools import product
from fractions import Fraction as F

def good(v):
    return all((v[i]^v[(i+1)%len(v)])==1 for i in range(len(v)))

def local_pair_dist(i,j):
    return {(0,1):F(1,2),(1,0):F(1,2)}

def main():
    checks=0
    for n in range(3,15):
        valid=[v for v in product((0,1),repeat=n) if good(v)]
        assert len(valid)==(2 if n%2==0 else 0)
        for i in range(n):
            joint=local_pair_dist(i,(i+1)%n)
            marginal_i={x:sum(p for (a,b),p in joint.items() if a==x)
                        for x in (0,1)}
            marginal_j={x:sum(p for (a,b),p in joint.items() if b==x)
                        for x in (0,1)}
            assert marginal_i==marginal_j=={0:F(1,2),1:F(1,2)}
            assert sum(joint.values(),F(0))==1
            checks+=1
        if n%2:
            # odd XOR parity of all local constraints:
            assert (n%2)==1
            assert not valid
        else:
            assert all(v[i] != v[(i+1)%n]
                       for v in valid for i in range(n))
        if n in (3,4,5,6,7,8,9,10,11,12,13,14):
            print('cycle size',n,'local contexts',n,
                  'all overlap fair marginals, global assignment count',len(valid))
    print('PASS',checks,'local probability/marginal checks and'
          ' 12 exact global-assignment exhaustions')
    print('Mathematical obstruction is contextuality / failure of a'
          ' NONCONTEXTUAL CLASSICAL GLOBAL SECTION, not an ontological void.')
    print('PANPSYCHISM OPEN: local operative perspectivity does not by itself'
          ' decide subjective phenomenology, or sum many subjects into one.')
    print('LIMIT: contexts, edges, binary outcomes and perfect anticorrelation'
          ' are selected math representations.')
if __name__=='__main__':main()
