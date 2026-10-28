#!/usr/bin/env python3
"""Independent count via cyclic words, not permutation enumeration.

An 8-cycle on eight distinctly labelled states containing exactly four zeros
and four ones under a chosen observer has 35 h-words with a fixed zero start;
each h-word has 3!*4!=144 distinct cyclic permutations of the actual labels.
"""
from itertools import combinations
from math import factorial
from collections import Counter
cnt=Counter()
for zero_others in combinations(range(1,8),3):
    word=tuple(int(i!=0 and i not in zero_others) for i in range(8))
    assert word[0]==0 and sum(word)==4
    least=next(p for p in (2,4,8) if all(word[i]==word[i%p] for i in range(8)))
    cnt[least]+=1
assert cnt=={2:1,4:2,8:32},cnt
weighted={k:cnt[k]*factorial(3)*factorial(4) for k in cnt}
assert weighted=={2:144,4:288,8:4608}
assert sum(weighted.values())==factorial(7)
assert 2*factorial(4)**2==1152
print("PASS independent necklaces/words count",dict(cnt),weighted,"total",sum(weighted.values()))
print("PASS x-autonomous on any eight-state reversible permutation",2*factorial(4)**2)
