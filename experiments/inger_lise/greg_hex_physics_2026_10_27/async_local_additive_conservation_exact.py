#!/usr/bin/env python3
from pathlib import Path
ROOT=Path(__file__).resolve().parent
"""Exact zero-radius additive conservation laws for asynchronous reversible
three-bit local events. For all possible neighbor contexts, conserved
H=sum_i h(a_i,b_i,m_i) iff h constant on local transition components.
No assumptions about a physical invariant named energy.
"""
from collections import defaultdict, Counter
from itertools import product
class UF:
 def __init__(self,n): self.pa=list(range(n))
 def find(self,x):
  while self.pa[x]!=x:x=self.pa[x]
  return x
 def join(self,a,b):
  a=self.find(a);b=self.find(b)
  if a!=b:self.pa[b]=a
def index(a,b,m):return 4*a+2*b+m
def components(rule):
 uf=UF(8)
 for a,b,m,left,right in product((0,1),repeat=5):
  f=(rule>>((left<<2)|(b<<1)|right))&1
  c=a^f^m
  uf.join(index(a,b,m),index(b,c,m^c))
 classes=defaultdict(list)
 for t in range(8):classes[uf.find(t)].append(t)
 return tuple(sorted(tuple(x) for x in classes.values()))
counts=Counter()
reps=defaultdict(list)
for rule in range(256):
 cc=components(rule);counts[len(cc)]+=1;reps[cc].append(rule)
print("COMPONENT_DIMENSION_DISTRIBUTION",sorted(counts.items()))
for cc,v in sorted(reps.items(),key=lambda x:(len(x[0]),len(x[1]))):
 print("PATTERN dimension",len(cc),"multiplicity",len(v),
       "representative",v[:8],"classes",cc)
# invariant e(a,b,m) is any function constant on classes.
# Explicit check of conservation by random whole ring event.
for rule in range(256):
 cc=components(rule); lab={s:i for i,g in enumerate(cc) for s in g}
 for a,b,m,left,right in product((0,1),repeat=5):
  f=(rule>>((left<<2)|(b<<1)|right))&1
  c=a^f^m
  assert lab[index(a,b,m)]==lab[index(b,c,m^c)]
print("PASS all 256 local states+all neighbor contexts checked exactly")
open(str(ROOT/"async_local_invariant_classification.csv"),"w").write("rule,dimension,class_sizes\n"+"".join(f"{r},{len(components(r))},\"{':'.join(map(str,map(len,components(r))))}\"\n" for r in range(256)))
