#!/usr/bin/env python3
"""Exact 6-variable multilinear Fourier/Walsh operational hierarchy for
ALL 4608 distinct reversible number+momentum-conserving local collision
permutations. All calculations integer; higher degree corresponds to
heterogeneous multi-channel active preparation response at p_i=.5.
"""
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np,csv
from itertools import combinations
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),np.uint8).reshape(4608,64)
b=np.array([[(s>>j)&1 for j in range(6)] for s in range(64)],dtype=np.int32)
characters=np.array([np.prod(2*b[:,[j for j in range(6) if (subset>>j)&1]]-1,axis=1,dtype=np.int32)
                     if subset else np.ones(64,dtype=np.int32) for subset in range(64)],dtype=np.int32)
order=np.array([s.bit_count() for s in range(64)])
coeff=np.zeros((4608,64,6),dtype=np.int16)
for idx,mp in enumerate(maps):
 coeff[idx]=(characters@b[mp]).astype(np.int16)
assert np.all(coeff[:,0,:]==32)
classes={}
for maxorder in range(7):
 indices=np.flatnonzero(order<=maxorder)
 groups=defaultdict(list)
 for idx in range(4608):
  groups[coeff[idx,indices,:].tobytes()].append(idx)
 sizes=Counter(map(len,groups.values()))
 print('MAX_NONLINEAR_PROBE_ORDER',maxorder,'DISTINGUISHABLE_MICRO_RULE_CLASSES',len(groups),
       'size_histogram',sorted(sizes.items()),'largest_alias_class',max(sizes))
 classes[maxorder]=list(groups.values())
assert len(classes[0])==1 and len(classes[1])==506 and len(classes[6])==4608
# minimal nonlinear order per aliased pair at uniform p0 arbitrary; with
# uniform p varied first-order lifts many more than p=.5.
orig_classes=list(csv.DictReader((p/'hex_4608_linear_response_aliases.csv').open()))
joint=defaultdict(list)
for row in orig_classes:
 joint[int(row['linear_response_joint_class'])].append(int(row['micro_rule']))
hist=Counter()
witness={}
for cl in joint.values():
 if len(cl)<2:continue
 for i,j in combinations(cl,2):
  diff=np.any(coeff[i]!=coeff[j],axis=1)
  order_min=int(np.min(order[diff]))
  hist[order_min]+=1
  if order_min not in witness:
   subset=int(np.flatnonzero(diff & (order==order_min))[0])
   out=int(np.flatnonzero(coeff[i,subset]!=coeff[j,subset])[0])
   witness[order_min]=(i,j,subset,out,int(coeff[i,subset,out]),int(coeff[j,subset,out]))
print('ALL_DENSITY_LINEAR_ALIASED_PAIRS_MIN_NONLINEAR_DEGREE',dict(sorted(hist.items())))
print('WITNESSES(rule_a,rule_b,Walsh_subset,output_bit,coeff_a_numerator_over64,coeff_b)',
      dict(sorted(witness.items())))
# exact finite-preparation stimulus witness for one pair p_i unequal
for degree,example in sorted(witness.items()):
 i,j,subset,out,ca,cb=example
 probabilities=np.array([.15,.26,.37,.48,.59,.70])
 w=np.prod(np.where(b==1,probabilities,1-probabilities),axis=1)
 E1=w@b[maps[i]]
 E2=w@b[maps[j]]
 assert np.max(abs(E1-E2))>1e-5
 print('PHYSICAL_PREPARATION_SEPARATES',i,j,'degree',degree,
       'P_input',probabilities,'out_response_diff',np.round(E1-E2,8))
with (p/'hex_all_4608_walsh_operational_hierarchy.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['probe_max_order','number_distinct_collision_response_classes','largest_alias_class'])
 for degree in range(7):w.writerow([degree,len(classes[degree]),max(len(group) for group in classes[degree])])
print('PASS exact Walsh transform and conditional higher-order law discriminability')
