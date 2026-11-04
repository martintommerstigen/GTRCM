#!/usr/bin/env python3
"""Egil R11: coarse entropy arrow with a fully reversible finite reservoir.

Chosen binary Markov laws and uniformly prepared independent seeds are
premises. This is not a derivation of physical thermodynamics from GTRCM.
"""
from fractions import Fraction as F
from itertools import product
from math import log2
import json

def formula(p,n):
    return (1-(1-2*p)**n)/2

def audit():
    m,k,N=4,1,4
    histories=[[0] for _ in range(m**N)]
    seen_full=[]
    for index,seeds in enumerate(product(range(m),repeat=N)):
        state=0
        for j in range(N):
            state ^= int(seeds[j]<k)
            histories[index].append(state)
    fractions=[]
    for step in range(N+1):
        ones=sum(h[step] for h in histories)
        q=F(ones,m**N)
        assert q==formula(F(k,m),step)
        h=0 if q in (0,1) else -float(q)*log2(float(q))-(1-float(q))*log2(1-float(q))
        fractions.append((str(q),round(h,12)))
    assert [q for q,_ in fractions]==['0','1/4','3/8','7/16','15/32']
    assert all(fractions[i][1]<fractions[i+1][1] for i in range(N))
    # Each full state contains original seeds. The map from initial seeds
    # to final (x,seeds,j) is injective: there remain 4^4 equally weighted
    # distinct full states at every step; full Shannon H remains 8 bits.
    for t in range(N+1):
        seeds_plus_state=set()
        for seeds in product(range(m),repeat=N):
            x=0
            for j in range(t):
                x^=int(seeds[j]<k)
            seeds_plus_state.add((x,seeds,t%N))
        assert len(seeds_plus_state)==m**N
    for p in (F(1,8),F(1,4),F(1,2),F(3,4),F(7,8)):
        d=[abs(formula(p,t)-F(1,2)) for t in range(1,8)]
        assert all(d[i+1]<=d[i] for i in range(len(d)-1))
    return {'status':'PASS','coarse_P1_and_entropy':fractions,
            'full_support_size_each_step':256,'full_Shannon_bits_each_step':8,
            'limits':'No objective thermodynamic time arrow, entropy production of real universe, or heat/energy identified'}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2))
