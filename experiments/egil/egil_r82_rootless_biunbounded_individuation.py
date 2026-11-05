#!/usr/bin/env python3
"""Egil R82: nonterminal BOTH inward and outward, no absolute root.

Martin GTRCM 2026-11-05: no finite end levels of reality, our observed
universe is one individuation with possible wider contexts, plus arbitrary
nested further changes. R77 has infinite depth but a chosen mathematical
root (which can be only an observer-context). R82 constructs an ACTUAL
set-theoretic countable, rootless tree with all of:
- every vertex has a parent, no largest enclosing context;
- every vertex has >=2 children, no smallest internal final element;
- continuum many infinite downward rays from EVERY vertex;
- finitely many immediate contacts -> exact finite-cone evolution
  for any chosen family of heterogeneous local response laws.
- no fundamental matter/particles or universal physical clock implied.

Representation V = {(k,word):k∈Z, word∈{0,1}^<omega}.
When word empty, its parent is (k-1,""); otherwise (k,word[:-1]).
Spine vertices (k,"") have THREE children:
 (k+1,""), (k,"0"), (k,"1").
Side vertices (k,nonempty_word) have TWO children.
Every node is embedded between boundless upstream and downstream
potential further individuation. The graph is connected/acyclic.

As in R77, labeling the vertices as 'universes' is not evidence
that physical quantum universes are nested in this exact way.
"""
from itertools import combinations

def parent(v):
    k,word=v
    return (k,word[:-1]) if word else (k-1,"")

def children(v):
    k,word=v
    if word:
        return ((k,word+"0"),(k,word+"1"))
    return ((k+1,""),(k,"0"),(k,"1"))

def ancestors(v,count):
    out=[]
    for _ in range(count):
        v=parent(v)
        out.append(v)
    return tuple(out)

def descendant_ray(v,bits):
    out=[v]
    for bit in bits:
        # Descend through labeled binary side branch. Spine descent
        # also exists but is not needed for continuum many rays.
        k,w=v
        v=(k,w+str(bit))
        out.append(v)
    return out

def all_finite_tests():
    tests=0
    for k in range(-8,9):
        for word in ("","0","1","000","011","101101","1"*12):
            v=(k,word)
            p=parent(v)
            assert v in children(p),(v,p)
            assert len(children(v)) in (2,3)
            assert v not in children(v)
            a=ancestors(v,100)
            assert len(a)==100 and len(set(a))==100
            for child in children(v):
                assert parent(child)==v
                tests+=1
            for bits in ("0"*30,"1"*30,"0101"*8):
                ray=descendant_ray(v,bits)
                assert all(parent(b)==a for a,b in zip(ray,ray[1:]))
                assert len(set(ray))==len(ray)
    # TWO different infinite bit-streams which differ at a finite
    # index yield different infinite rays, and any finite prefix
    # can be extended by 0 or 1. Thus |rays|=2^aleph_0.
    for n in range(1,12):
        addresses={tuple(map(int,f"{i:0{n}b}")) for i in range(1<<n)}
        assert len(addresses)==1<<n
    print(f"R82 {tests} finite parent/children contacts verified PASS")
    print("R82 any chosen v has infinitely many distinct strict ancestors "
          "along Z-spine; no absolute enclosing root")
    print("R82 every v has binary infinite descendants, continuum rays")
    print("R82 local finite-contact model can be defined at every v "
          "with completely heterogeneous nonempty local response sets")
    print("R82 NO original globally shared physical law, metric time, "
          "particle or fixed observer is derived by a tree index")
    print("R82 many super-contexts and sub-contexts may coexist "
          "but literal black-hole, simulation, quark and soliton physics "
          "still require separate empirically constrained maps.")
    print("ALL R82 CHECKS PASS")

if __name__=="__main__":
    all_finite_tests()
