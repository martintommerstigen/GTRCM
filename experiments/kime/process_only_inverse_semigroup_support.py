#!/usr/bin/env python3
"""Kime R68: 'antibygge' conditional algebra of partial reversible acts.

Mathematical inverse semigroup S: operations first; from a and
its unique inverse a^{-1}, derived idempotents d=a^{-1}a, r=aa^{-1}
represent source/target local supports. No primitive object symbol
is required in the ABSTRACT semigroup axioms, though the example
below uses an EXISTING 3-element set to represent the acts.
Symmetric inverse monoid I_3 has 34 partial bijections, 8 idempotents.
'Stable objects' modeled by idempotent consequences of composition,
not independent substance, within this chosen reversible process regime.

This is classical inverse-semigroup theory, NOT a GTRCM-generated
physical microevent law: composition, acts, local inverses,
and the carrier set must themselves be justified physically.
"""
from itertools import permutations,combinations,product
from collections import Counter
N=3
UNDEF=-1

def maps():
    all_maps=set()
    for k in range(N+1):
        for domain in combinations(range(N),k):
            for dest in permutations(range(N),k):
                f=[UNDEF]*N
                for x,y in zip(domain,dest):f[x]=y
                all_maps.add(tuple(f))
    return tuple(sorted(all_maps))

def compose(a,b):
    return tuple(a[b[x]] if b[x]!=UNDEF else UNDEF for x in range(N))

def inverse(a):
    f=[UNDEF]*N
    for x,y in enumerate(a):
        if y!=UNDEF:f[y]=x
    return tuple(f)

def is_idempotent(a):return compose(a,a)==a
def leq(e,f):return compose(e,f)==compose(f,e)==e

def main():
    S=maps()
    assert len(S)==34
    Z=(UNDEF,)*N
    ID=tuple(range(N))
    assert Z in S and ID in S
    rank=Counter(sum(x!=UNDEF for x in a) for a in S)
    assert dict(rank)=={0:1,1:9,2:18,3:6}
    E=tuple(e for e in S if is_idempotent(e))
    assert len(E)==8
    assert all(all(e[i] in (UNDEF,i) for i in range(N)) for e in E)
    for a in S:
        ai=inverse(a)
        assert ai in S
        assert compose(compose(a,ai),a)==a
        assert compose(compose(ai,a),ai)==ai
        d=compose(ai,a);r=compose(a,ai)
        assert d in E and r in E
        assert compose(a,d)==a and compose(r,a)==a
        for b in S:
            c=compose(a,b)
            assert c in S
            assert leq(compose(inverse(c),c),compose(inverse(b),b))
            assert leq(compose(c,inverse(c)),compose(a,inverse(a)))
    for e,f in product(E,repeat=2):
        assert compose(e,f)==compose(f,e)
    associativity_checks=0
    for a,b,c in product(S,repeat=3):
        assert compose(compose(a,b),c)==compose(a,compose(b,c))
        associativity_checks+=1

    # An operation a: 0→1 has DIFFERENT generated local supports.
    a=(1,UNDEF,UNDEF)
    d=compose(inverse(a),a)
    r=compose(a,inverse(a))
    assert d==(0,UNDEF,UNDEF) and r==(UNDEF,1,UNDEF)
    print('finite partial reversible acts',len(S),'rank histogram',dict(rank))
    print('derived idempotent support classes',len(E))
    print('A: 0->1, derived domain idempotent',d,
          'derived range idempotent',r)
    print('ASSOCIATIVITY exact triple checks',associativity_checks)
    print('PASS: local operational supports derived algebraically from reversible acts')
    print('LIMIT: finite carrier, partial inverse operations and composition are GIVEN;'
          ' dissipative/noisy natural processes require extension.')
if __name__=='__main__':main()
