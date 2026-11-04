#!/usr/bin/env python3
"""Kime R16: Shannon information, operational consequence and semantics differ.

Martin/GTRCM: a difference is 'for something' through operative relation.
This is a finite chosen binary REP, not proof of information metaphysics.
"""
from collections import Counter
from itertools import product
from math import log2

WORLD = list(product((0,1), repeat=2))

def entropy(xs):
    c=Counter(xs)
    n=len(xs)
    return -sum((v/n)*log2(v/n) for v in c.values())

def mutual(xs,ys):
    assert len(xs)==len(ys)
    return entropy(xs)+entropy(ys)-entropy(list(zip(xs,ys)))

def main():
    u=[a for a,b in WORLD]
    v=[b for a,b in WORLD]
    xor=[a^b for a,b in WORLD]
    assert abs(entropy(xor)-1)<1e-12
    assert abs(mutual(u,xor))<1e-12
    assert abs(mutual(v,xor))<1e-12
    assert abs(mutual(list(zip(u,v)),xor)-1)<1e-12

    # At fixed v, altering u always changes the effect; hence a causal
    # difference can be masked in ordinary unconditional pairwise MI.
    effect=sum(((1^b)!=(0^b)) for b in (0,1))
    assert effect == 2
    print("XOR: H(Y)=1, I(U;Y)=0, I(V;Y)=0, I((U,V);Y)=1")
    print("XOR: physical do(U) with V held fixed changes Y:",effect,"/2")

    # Y can correlate strongly with its source while not being used by the
    # selected downstream actor: informational relation and consequence at
    # one particular contact surface are separate questions.
    copy=u
    never_act=[0]*len(WORLD)
    assert abs(mutual(u,copy)-1)<1e-12
    assert mutual(u,never_act)==0
    print("COPY: I(U;signal)=1, I(U;this fixed action)=0")

    # A wrong decoder can interpret a perfectly reliable anticorrelated
    # signal as 'same' and thereby be wrong about this chosen referent.
    inverted=[1-a for a in u]
    assert abs(mutual(u,inverted)-1)<1e-12
    wrong=sum(a!=y for a,y in zip(u,inverted))/len(WORLD)
    assert wrong==1
    print("INVERTED: I(U;Y)=1; naive Y=U decoding error=100%")

    # Identical passive distributions: shared physical cause vs direct link.
    obs_common=[(s,s) for s in (0,1)]
    obs_link=[(s,s) for s in (0,1)]
    assert obs_common==obs_link
    # In shared cause model, do(U) leaves V=S, in direct-link V=U.
    effect_common=sum((s!=s) for s in (0,1))
    effect_direct=sum((0!=1) for s in (0,1))
    assert effect_common==0 and effect_direct==2
    print("COMMON CAUSE vs DIRECT: identical passive pairs, do(U) effects=0 vs 2/2")
    print("PASS all exact finite controls")
    print("BOUNDARY: source, variables, interventions, sensor and referent freely chosen.")
if __name__=="__main__":
    main()
