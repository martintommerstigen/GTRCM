#!/usr/bin/env python3
from itertools import permutations
from collections import Counter
from pathlib import Path
import json
X=range(4)
count=Counter();first_bad=None;first_good=None
for fmask in range(16):
 f=lambda x:(fmask>>x)&1
 for p in permutations(X):
  closure=all(f(i)!=f(j) or f(p[i])==f(p[j]) for i in X for j in X)
  count['closed' if closure else 'not_closed']+=1
  if 0<fmask<15 and closure and first_good is None:
   first_good=(fmask,p)
  if 0<fmask<15 and not closure and first_bad is None:
   first_bad=(fmask,p)
assert sum(count.values())==16*24
assert count['not_closed']>0 and count['closed']>0
# A universal totality that counts as an individual cannot itself have a strict super-part.
mereology=[]
for n in range(1,10):
 U=(1<<n)-1
 assert not any((U!=z and U&z==U) for z in range(1<<n))
 assert all((s&U)==s and s!=U for s in range(U))
 mereology.append({'n':n,'maximal_totality_has_proper_superpart':False,
  'proper_subsets_with_U_as_superpart':U})
print('PASS full 384 2bit reversible dynamics and observable cuts',dict(count),flush=True)
print('PASS 9 entire-totality proper-part boundary checks',flush=True)
d={'all_binary_reports_and_permutations':384,'lumpability':dict(count),
 'first_good':first_good,'first_bad':first_bad,'mereology':mereology,
 'proper_part_infinite_family':'For finite subsets S of N, S union {min(N minus S)} strictly contains S; all N is the union but NOT a finite indiv member',
 'status':'classical REP/DER/NEG; no global ontic state assumed'}
Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2))
