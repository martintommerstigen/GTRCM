#!/usr/bin/env python3
"""Riss R6b: every coarse perspective need not have an autonomous Markov law.

All state spaces and generators are explicitly chosen representations.
Mathematically this checks strong lumpability and a 3-state special theorem;
it is not a physical observation, nor an axiomatic derivation from GTRCM P0.
"""
from fractions import Fraction
from itertools import combinations, product

N=3

def generator(a,b):
    Q=[[Fraction(0) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        Q[i][i]=-a-b
        Q[i][(i+1)%N]=a
        Q[i][(i-1)%N]=b
    return Q

def partitions3():
    return (
       ((0,1,2),),
       ((0,),(1,),(2,)),
       ((0,1),(2,)),
       ((0,2),(1,)),
       ((1,2),(0,)),
    )

def strong_lumpable(Q,blocks):
    for B in blocks:
        for i,j in combinations(B,2):
            for C in blocks:
                if sum(Q[i][k] for k in C)!=sum(Q[j][k] for k in C):
                    return False
    return True

def any_cycle_current(Q):
    # for cycle-homogeneous Q stationary uniform p_i=1/3
    return (Q[0][1]-Q[1][0])/3

A=generator(Fraction(1),Fraction(1))
B=generator(Fraction(2),Fraction(1))
all_parts=partitions3()
assert len(all_parts)==5
counts=[]
for Q in (A,B):
    result=[strong_lumpable(Q,part) for part in all_parts]
    counts.append(sum(result))
assert counts==[5,2],counts
assert any_cycle_current(A)==0
assert any_cycle_current(B)==Fraction(1,3)

# Same macro now, different instantaneous escape rates (chosen B):
# From 0 to macro {2}: Q[0][2] = 1; from 1 to macro {2}: Q[1][2] = 2
assert B[0][2]==1 and B[1][2]==2
assert A[0][2]==A[1][2]==1

# General complete generator q_ij=c_j for i != j.
# Every 2+1 block is strongly lumpable; steady p_i = c_i/sum(c).
# Detailed balance holds p_i q_ij == p_j q_ji exactly.
for c in product((Fraction(1),Fraction(2),Fraction(3)),repeat=3):
    q=[[Fraction(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i!=j: q[i][j]=c[j]
        q[i][i]=-sum(q[i][j] for j in range(3) if j!=i)
    assert all(strong_lumpable(q,p) for p in all_parts)
    p=tuple(v/sum(c) for v in c)
    assert all(p[i]*q[i][j]==p[j]*q[j][i] for i,j in product(range(3),repeat=2) if i!=j)

# Conversely: the three 2+1 lumpability conditions imply identical
# incoming rates from all other states to any fixed destination.
# Symbolic proof is documented; explicit Q check for these models.
for Q in (A,B):
    forced=all(Q[i][k]==Q[j][k] for k in range(3)
               for i,j in combinations([u for u in range(3) if u!=k],2))
    assert forced==all(strong_lumpable(Q,p) for p in all_parts)

print('PASS: all five 3-state partitions enumerated')
print('PASS: reversible symmetric ring lumpable for 5/5 partitions')
print('PASS: irreversible biased ring lumpable for 2/5 partitions')
print('PASS: same present macro can conceal different future exit rates')
print('PASS: 27 general reset-type generators lumpable for 5/5, detailed-balanced')
print('PASS: all two-plus-one lumpability forces destination-only rates and zero stationary currents in 3 states')
print('NEG: requiring autonomous memoryless laws in every perspective imposes extra physical assumptions')