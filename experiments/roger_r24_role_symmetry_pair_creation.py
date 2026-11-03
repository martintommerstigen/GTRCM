#!/usr/bin/env python3
"""Roger R24 — local Z2 parity is forced by only bijectivity and participant swap symmetry.
Exact enumeration of all 8! reversible three-bit maps; C1/C2 preserve local
XOR a^b but permit 00<->11 pair creation/annihilation. Under full Eik C1-C6,
six of eight maps violate integer occupancy conservation, while C7 leaves two.
New project-specific separation of symmetry-protected parity from C7's
stronger conservation. Known finite group algebra, NOT empirical charge.
"""
from itertools import permutations,product
from collections import Counter
import json

X=tuple(product((0,1),repeat=3))
IX={x:i for i,x in enumerate(X)}
def S(x):
    a,b,m=x
    return (b,a,m)
def C(x):
    a,b,m=x
    return (1-a,1-b,m)
def R(x):
    a,b,m=x
    return (a,b,1-m)
def equiv(f,act):
    return all(f[IX[act(x)]]==act(f[IX[x]]) for x in X)
def inv(f):
    out=[None]*len(X)
    for x,y in zip(X,f):out[IX[y]]=x
    return tuple(out)
def full_dep(f):
    for output in range(3):
        for bit in range(3):
            if not any(f[IX[x]][output]!=f[IX[tuple((v^(int(i==bit))) for i,v in enumerate(x))]][output]
                       for x in X):return False
    return True
def anti_m(f):
    g=inv(f)
    return all(R(f[IX[R(x)]])==g[IX[x]] for x in X)
def c7(f):
    return all(f[IX[x]]==x for x in X if x[0]==x[1])
def N(x):
    return x[0]+x[1]
def parity(x):
    return x[0]^x[1]

def main():
    counts=Counter();examples={}
    c1_c2=[];c1_c6=[];c1_c7=[]
    for f in permutations(X):
        counts["total"]+=1
        if not equiv(f,S):continue
        counts["c1_c2"]+=1
        assert all(parity(x)==parity(y) for x,y in zip(X,f))
        c1_c2.append(f)
        if all(N(x)==N(y) for x,y in zip(X,f)):
            counts["c1_c2_N_integer_conserved"]+=1
        else:
            counts["c1_c2_N_pair_creation_possible"]+=1
            examples.setdefault("C1_C2_birth",
                [(x,y) for x,y in zip(X,f) if N(x)!=N(y)])
        if not equiv(f,C):continue
        counts["c1_c3"]+=1
        if not full_dep(f):continue
        counts["c1_c4"]+=1
        if f==inv(f):continue
        counts["c1_c5"]+=1
        if not anti_m(f):continue
        counts["c1_c6"]+=1
        c1_c6.append(f)
        if c7(f):
            counts["c1_c7"]+=1
            c1_c7.append(f)
        if all(N(x)==N(y) for x,y in zip(X,f)):
            counts["c1_c6_N_conserved"]+=1
        else:
            counts["c1_c6_N_changes"]+=1
            examples.setdefault("C1_C6_birth",
                [(x,y) for x,y in zip(X,f) if N(x)!=N(y)])
    assert counts["total"]==40320
    assert counts["c1_c2"]==192
    assert counts["c1_c2_N_integer_conserved"]==32
    assert counts["c1_c2_N_pair_creation_possible"]==160
    assert [counts[k] for k in ("c1_c3","c1_c4","c1_c5","c1_c6","c1_c7")]==[64,16,8,8,2]
    assert counts["c1_c6_N_conserved"]==2
    assert counts["c1_c6_N_changes"]==6
    assert all(parity(x)==parity(y) for f in c1_c6 for x,y in zip(X,f))
    # Stronger than original Eik statement: parity survives ALL 192
    # C1+C2 maps, not just final 2 C1-C7 maps.
    # A concrete C1-C6 admissible operator changes source bit count by 2.
    witness=next(f for f in c1_c6 if not c7(f))
    assert any(abs(N(x)-N(y))==2 for x,y in zip(X,witness))
    assert all(parity(x)==parity(y) for x,y in zip(X,witness))
    # The global parity on arbitrary graph is conserved by each local
    # gate because a^b never changes. This is graph independent.
    result={
      "status":"REP/conditional DER/DEM/NEG, no physical charge GEN",
      "count_by_conditions":dict(counts),
      "all_C1_C2_maps_conserve_binary_pair_XOR":True,
      "C1_C2_maps_with_exact_integer_N":32,
      "C1_C2_maps_that_change_N_by_two":160,
      "C1_C6_maps_with_integer_N":2,
      "C1_C6_maps_allow_pair_birth_death":6,
      "C1_C7_equal_sector_only_no_change":True,
      "example_C1_C6_pair_creation_or_annihilation":[
         {"before":list(x),"after":list(y),"change_N":N(y)-N(x)}
         for x,y in zip(X,witness) if N(x)!=N(y)],
      "group_theory_reason":"A reversible F commuting with participant SWAP must map its fixed-point set a=b onto itself; its complement a!=b is also invariant, so a XOR b is conserved.",
      "research_consequence":"Z2 parity follows from C1+C2; C7 upgrades that protection to exact integer N conservation and no equal-sector response. A physically possible pair-changing law remains under C1-C6.",
      "not_generated":"why global reversible role-equivariance, physical node bits, or one of the eight operators is realized"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R24 PARITY-VS-N CONSERVATION ALL EXACT CHECKS PASS")
if __name__=="__main__":main()
