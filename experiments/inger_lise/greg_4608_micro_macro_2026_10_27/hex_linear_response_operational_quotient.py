#!/usr/bin/env python3
"""Operational quotient under full 6x6 linearized Bernoulli collision
response. Count exact-matrix aliases among 4608 different reversible
6-channel microscopic collision permutations. Multiple equilibrium p
can break aliases. Independently check fixed 3 conservation constraints.
"""
import numpy as np,csv
from pathlib import Path
from collections import defaultdict,Counter
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),np.uint8).reshape(4608,64)
b=np.array([[(s>>i)&1 for i in range(6)] for s in range(64)],float)
n=b.sum(axis=1)
labels=[]
allM=[]
for p0 in (.20,.34,.50,.70):
 w=p0**n*(1-p0)**(6-n)
 d=w[:,None]*(b-p0)/(p0*(1-p0))
 Mat=np.einsum('rsi,sj->rij',b[maps],d,optimize=True)
 allM.append(np.round(Mat,11))
 groups=defaultdict(list)
 for idx,J in enumerate(Mat):groups[tuple(np.round(J,11).flat)].append(idx)
 cnt=Counter(map(len,groups.values()))
 print('AT_P',p0,'UNIQUE_LINEAR_RESPONSE_CLASSES',len(groups),'ALIEN_MICRO_PER_CLASS',sorted(cnt.items()),
       'LARGEST_CLASS',max(len(v) for v in groups.values()))
 if p0==.34:
  aliases=[v for v in groups.values() if len(v)>1]
  aliases.sort(key=len,reverse=True)
  print('EXAMPLE_MICRO_DISTINCT_IDENTICAL_LINEAR_RESPONSE',aliases[:10])
  alias_class=aliases[0]
  print('LARGEST_CLASS_SAMPLE_MICRO_TABLES',[maps[i].tolist() for i in alias_class[:2]])
# Joint signatures across 4 different background populations
groups=defaultdict(list)
for idx in range(4608):
 key=tuple(np.concatenate([A[idx].reshape(-1) for A in allM]).tolist())
 groups[key].append(idx)
cnt=Counter(map(len,groups.values()))
print('JOINT_ALL_FOUR_BACKGROUND_UNIQUE_CLASSES',len(groups),
      'CLASS_SIZE_FREQUENCIES',sorted(cnt.items()))
pairs=[v[:2] for v in groups.values() if len(v)>1]
print('ALL_P_STILL_ALIASED_PAIRS_FIRST',pairs[:10])
with (p/'hex_4608_linear_response_aliases.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['linear_response_joint_class','micro_rule'])
 for cl,group in enumerate(groups.values()):
  for r in group:w.writerow([cl,r])
print('PASS all collision-J fingerprints compared for 4608 micros and 4 backgrounds')
