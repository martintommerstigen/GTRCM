#!/usr/bin/env python3
"""Egil R19: apparent statistics of phase records vanish with enough history."""
from collections import Counter
from math import log2
import json
def sample(k):
    return [((n*k)%120)//10 for n in range(120)]
def conditional_H(seq,depth):
    N=len(seq)
    joint=Counter((tuple(seq[(n-j)%N] for j in range(depth)),seq[(n+1)%N]) for n in range(N))
    totals=Counter()
    for (history,next_output),num in joint.items():totals[history]+=num
    return -sum(num/N*log2(num/totals[history]) for (history,next_output),num in joint.items())
result=[]
for k in (1,7,10,12):
    Y=sample(k)
    H=[round(conditional_H(Y,d),12) for d in range(11)]
    if k==1:
        assert H[0]==round(log2(12),12)
        assert H[1]==round(.468995593589,12)
        assert H[10]==0
    if k==7:
        assert H[1]==round(.881290899231,12) and H[10]==0
    assert all(H[d+1]<=H[d]+1e-10 for d in range(10))
    result.append({'relative_step':k,'history_depth_entropies':H})
print(json.dumps({'status':'PASS','data':result,'limits':'chosen finite deterministic phase cycle, no actual measurement or Born derivation'},indent=2))
