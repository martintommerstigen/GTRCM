#!/usr/bin/env python3
"""Exact local reversibility and adjacent-event commutator audit.
The scheduler token is physical: (a,b,m,j,d) -> (G_j(a,b,m),j+d).
The microevent affects only (a_j,b_j,m_j), reading b_(j±1).
"""
from collections import Counter
import numpy as np

def step(a,b,m,j,rule,L):
    mask=(1<<j)
    left=(b>>((j-1)%L))&1; center=(b>>j)&1; right=(b>>((j+1)%L))&1
    f=(rule>>((left<<2)|(center<<1)|right))&1
    aa=(a>>j)&1;bb=center;mm=(m>>j)&1
    c=aa^f^mm
    a=(a&~mask)|(bb<<j)
    b=(b&~mask)|(c<<j)
    m=(m&~mask)|((mm^c)<<j)
    return a,b,m

def inverse(a,b,m,j,rule,L):
    mask=(1<<j)
    b_old=(a>>j)&1;c=(b>>j)&1
    m_old=((m>>j)&1)^c
    left=(b>>((j-1)%L))&1;right=(b>>((j+1)%L))&1
    f=(rule>>((left<<2)|(b_old<<1)|right))&1
    a_old=c^f^m_old
    a=(a&~mask)|(a_old<<j)
    b=(b&~mask)|(b_old<<j)
    m=(m&~mask)|(m_old<<j)
    return a,b,m

L=6
# 8 bits are sufficient for exact adjacent-event commutator:
# b0,b1,b2,b3,a1,a2,m1,m2.
hist=Counter(); all_commute=[]
commuteFractions=[]
for rule in range(256):
    failures=0
    for bits in range(256):
        b=0
        for shift,site in enumerate((0,1,2,3)):b|=((bits>>shift)&1)<<site
        a=((bits>>4)&1)<<1 | ((bits>>5)&1)<<2
        m=((bits>>6)&1)<<1 | ((bits>>7)&1)<<2
        s=(a,b,m)
        u=step(*step(*s,1,rule,L),2,rule,L)
        v=step(*step(*s,2,rule,L),1,rule,L)
        failures+=int(u!=v)
        assert inverse(*step(*s,1,rule,L),1,rule,L)==s
        assert inverse(*step(*s,2,rule,L),2,rule,L)==s
    hist[failures]+=1
    commuteFractions.append(failures/256)
    if failures==0:all_commute.append(rule)
assert all_commute==[0,51,204,255],all_commute
print('COMMUTING_RULES',all_commute)
print('NONCOMMUTING_RULES',256-len(all_commute))
print('COMMUTATOR_FAILURE_COUNTS',sorted(hist.items()))
print('MAX_NONCOMMUTATIVITY',max(commuteFractions),'MEAN',float(np.mean(commuteFractions)))
# An orientation token d moves one local edge after the center event.
# Its inverse uses j = j_after - d, then local inverse G_j^-1.
rng=np.random.default_rng(271026)
for rule in range(256):
    for _ in range(256):
        a,b,m=(int(x) for x in rng.integers(0,1<<6,size=3))
        j=int(rng.integers(0,6));direction=(-1,1)[int(rng.integers(0,2))]
        ap,bp,mp=step(a,b,m,j,rule,6)
        jafter=(j+direction)%6
        jrecover=(jafter-direction)%6
        assert inverse(ap,bp,mp,jrecover,rule,6)==(a,b,m)
print('PASS autonomous orientation-token reversible inverse for all rules')
# Every position outside the one-step spatial causal support remains identical.
for rule in range(256):
    a,b,m=(int(x) for x in rng.integers(0,1<<6,size=3))
    j=2
    aa,bb,mm=step(a,b,m,j,rule,6)
    change=(a^aa)|(b^bb)|(m^mm)
    assert change & ~(1<<j)==0
print('PASS exact local microevent write cone (one physical site)')
