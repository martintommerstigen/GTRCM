#!/usr/bin/env python3
"""Egil R8 (2026-11-04): finite reversible dilations reproduce stochastic
Markov paths over any preselected finite horizon N.

A rational p=k/m and an independent uniformly distributed reservoir of N
m-valued seeds are ASSUMED. No quantum collapse / fundamental randomness
or origin of a physical probability measure has been derived.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

def step(x,seeds,j,k):
    mN=len(seeds)
    flip=int(seeds[j]<k)
    return (x^flip, seeds, (j+1)%mN)

def unstep(x,seeds,j,k):
    old_j=(j-1)%len(seeds)
    flip=int(seeds[old_j]<k)
    return (x^flip,seeds,old_j)

def trace(x,seeds,k):
    path=[x]
    j=0
    for _ in range(len(seeds)):
        x,seeds,j=step(x,seeds,j,k)
        path.append(x)
    return tuple(path)

def audit_one(m,k,N):
    assert 0<k<m
    counts=Counter()
    reversibility=0
    for seeds in product(range(m),repeat=N):
        for initial in (0,1):
            counts[trace(initial,seeds,k)]+=1
            for x in (0,1):
                for j in range(N):
                    old=(x,seeds,j)
                    assert unstep(*step(x,seeds,j,k),k)==old
                    assert step(*unstep(x,seeds,j,k),k)==old
                    reversibility+=2
    assert len(counts)==2**(N+1)
    for path, observed in counts.items():
        flips=sum(path[i]!=path[i+1] for i in range(N))
        expected=(k**flips)*((m-k)**(N-flips))
        assert observed==expected,(m,k,N,path,observed,expected)
        conditional=F(observed,m**N)
        markov=(F(k,m)**flips)*(F(m-k,m)**(N-flips))
        assert conditional==markov
    return {"p":f"{k}/{m}","N":N,"independent_initial_seed_assignments":m**N,
            "path_histories":len(counts),"reversibility_assertions":reversibility,
            "exact_path_agreement":True}

def audit():
    rows=[audit_one(4,1,4),audit_one(8,1,4),audit_one(3,1,5)]
    return {"status":"PASS","models":rows,
            "theorem":"for every rational 0<k/m<1 and finite N, a reversible deterministic system with N latent seeds reproduces all length-N paths of K_p",
            "qualification":"the latent seeds are randomly prepared and inaccessible; models diverge after seed reuse; tested finite N only",
            "not_derived":"why that seed distribution, why a specific p, why nature actualizes one observed branch"}

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
