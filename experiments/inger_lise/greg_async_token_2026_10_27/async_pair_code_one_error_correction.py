#!/usr/bin/env python3
"""Code distance and all single-bit correction for two physically local
four-tour preparations. Exhaustive 256 laws *64 single flips *256 decoding.
"""
import numpy as np
from pathlib import Path
from itertools import combinations
p=Path(__file__).parent
raw=np.memmap(p/'async_raw_tour_4_signatures.u32',dtype=np.uint32,mode='r',shape=(65536,256))
one=[int(v) for v in raw[53*256+143]]
two=[int(v) for v in raw[86*256+147]]
words=[a|(b<<32) for a,b in zip(one,two)]
assert len(set(words))==256
dd=[]
for i,j in combinations(range(256),2):
    dd.append((words[i]^words[j]).bit_count())
assert min(dd)==4
correct=0
for r,w in enumerate(words):
 for bit in range(64):
    received=w^(1<<bit)
    dist=[(received^u).bit_count() for u in words]
    mind=min(dist)
    candidates=[i for i,x in enumerate(dist) if x==mind]
    assert mind==1 and candidates==[r]
    correct+=1
print('PASS full single-bit correction:',correct,'of',256*64)
print('minimum Hamming distance',min(dd),'pairs distance4',dd.count(4))
# Prepared state errors are not register noise: single-bit flip removes
# perfect identifiability in every one of 32 adjacent preparations.
import csv
count=[int(row['unique_4']) for row in csv.DictReader((p/'async_authoritative_unique_counts.csv').open())]
for a,b in ((53,143),(86,147)):
    idx=a*256+b
    vals=[count[idx^(1<<j)] for j in range(16)]
    assert all(v<256 for v in vals)
print('PASS 32/32 single preparation flips destroy perfect injectivity')
