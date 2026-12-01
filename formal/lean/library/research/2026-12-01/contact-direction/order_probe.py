import sys
sys.path.insert(0,'originals')
from ab6_endogenous_repertoire import *
import json
counts=Counter(); rules=Counter(); wit={}
for bits in product((0,1),repeat=8):
 rule=rule_from_bits(bits); local=set()
 for x in product((0,1),repeat=4):
  G=gamma(x,rule)
  for i in G:
   u=take_event(x,rule,i); U=gamma(u,rule)
   for j in G-{i}:
    v=take_event(x,rule,j);V=gamma(v,rule)
    a=j in U;b=i in V
    key='both' if a and b else 'neither' if not a and not b else 'only_ij' if a else 'only_ji'
    counts[key]+=1;local.add(key)
    if a and b:
     y=take_event(u,rule,j);z=take_event(v,rule,i)
     assert y==z and gamma(y,rule)==gamma(z,rule)
    if a!=b: wit.setdefault('order_asymmetry',(bits,x,i,j,sorted(G),sorted(U),sorted(V)))
   for j in U:
    y=take_event(u,rule,j)
    if sum(y)==sum(x):
     counts['count_return']+=1
     H=gamma(y,rule)
     if x!=y:counts['count_return_not_state_return']+=1
     if G!=H:counts['count_return_menu_change']+=1;wit.setdefault('coarse_loop',(bits,x,i,j,y,sorted(G),sorted(H)))
     assert sorted(x[i] for i in G)==sorted(y[i] for i in H)
  for perm in PERMS:
   y=permute_state(x,perm)
   assert gamma(y,rule)==frozenset(perm[i] for i in G)
   counts['permutation_controls']+=1
 for key in local:rules[key]+=1
print(dict(counts));print('rules',dict(rules));print('witnesses',wit)
json.dump(dict(counts=counts,rules=rules,witnesses=wit),open('results.json','w'),indent=2)
