#!/usr/bin/env python3
"""Semigroup-only object roles from composed processes (REP, not GTRCM GEN).
Known Karoubi/Cauchy completion; finite exhaustive independent test.
Effective substrate of three states is ASSUMED, not derived from P0.
"""
from itertools import product
from collections import Counter
from pathlib import Path
import json
ALL=list(product(range(3),repeat=3))
def compose(f,g):
 # apply g then f
 return tuple(f[g[x]] for x in range(3))
def rank(f):return len(set(f))
def close(generators):
 s=set(generators)
 while True:
  new=s|{compose(x,y) for x in s for y in s}
  if new==s:break
  s=new
 return s
def idem(a):return compose(a,a)==a
def hom(e,f,S):return {a for a in S if compose(f,compose(a,e))==a}
def check_category(S,objects):
 for e in objects:
  for f in objects:
   homset=hom(e,f,S)
   assert len(homset)==rank(f)**rank(e)
   for a in homset:
    assert compose(a,e)==a and compose(f,a)==a
  assert e in hom(e,e,S)
 for e in objects:
  for f in objects:
   for g in objects:
    A=hom(e,f,S);B=hom(f,g,S);C=hom(e,g,S)
    for a in A:
     for b in B:
      assert compose(b,a) in C
      assert compose(a,e)==a and compose(f,a)==a
      assert compose(g,b)==b and compose(b,f)==b
 return True
def reversible_completion(q):
 universe=list(product(range(3),repeat=2))
 # prepared ancilla initially 0; output stores x in another physical degree.
 initial=[(x,0) for x in range(3)]
 images=[(q[x],x) for x in range(3)]
 assert len(set(images))==3
 remaining=[v for v in universe if v not in initial]
 available=[v for v in universe if v not in images]
 perm=dict(zip(initial,images))
 perm.update(zip(remaining,available))
 assert len(perm)==9 and len(set(perm.values()))==9
 assert all(perm[(x,0)]==(q[x],x) for x in range(3))
 return perm
def main():
 g=((1,2,0),(1,0,2),(0,1,1))
 S=close(g)
 assert len(S)==27 and S==set(ALL)
 I=[a for a in S if idem(a)]
 count=Counter(rank(x) for x in I)
 assert count==Counter({1:3,2:6,3:1}),count
 assert check_category(S,I)
 # No identity assumed in generator list; it emerges through compositions.
 assert (0,1,2) not in g and (0,1,2) in S
 Q=(0,1,1)
 assert Q in I
 physical=reversible_completion(Q)
 stats={"model":"T3 transformation semigroup, effective states and composition imported",
 "source_generators":[list(x) for x in g],
 "number_composed_processes":len(S),
 "number_idempotent_local_identity_roles":len(I),
 "idempotents_by_image_size":dict(count),
 "all_100_homsets_formula":"card Hom(e,f)=rank(f)**rank(e)",
 "category_associative_and_all_1000_compositions_checked":True,
 "full_9_state_reversible_completion_of_rank2_projection":True,
 "prepared_reversible_lift":"(x,0) -> (q(x),x); lost source distinction moves to physical reservoir",
 "status":["REP","DER","DEM","NEG","OPEN"],
 "limits":["Original 3-state set is an imported representation, NOT ontically generated relata.",
 "Mathematical idempotents are not human subjects nor phenomenality.",
 "Karoubi envelope is established mathematics, not new category-theory priority.",
 "Physical ancilla needs preparation; arbitrary permutation completion not actual nature." ]}
 path=Path(__file__).with_name("process_idempotent_roles_results.json")
 path.write_text(json.dumps(stats,indent=2))
 print("PASS process closure",len(S),"idempotents",len(I),"rank",dict(count))
 print("PASS 100 hom sets and 1000 morphism-composition triples")
 print("PASS reversible 9-state completion with physical residue")
 print("SAVED",path)
if __name__=="__main__":main()
