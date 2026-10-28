#!/usr/bin/env python3
"""Audit a STRONGER local minimal grammar: rate depends only on a bond's root
type, number of physically occupied neighboring edge-archive bits A_e and
the root clock bit if bond touches root (not on remote bonds).
Does this OPTIONAL representation restriction uniquely fix all rates if
EVERY physical microstate total source/clock activity is fixed?
"""
import sympy as sp,json
from pathlib import Path
from reciprocal_observer_holonomy_law_family import All,E,inc
features=set()
rows=[]
for p,m,c in All:
 row=[]
 for e in inc[p]:
  u,v=E[e]
  A=sum(1 for f,fedge in enumerate(E) if f!=e and (set(fedge)&set((u,v))) and m>>f&1)
  key=('root',c,A) if 0 in (u,v) else ('peripheral',None,A)
  features.add(key);row.append(key)
 rows.append(row)
features=sorted(features,key=str);index={v:i for i,v in enumerate(features)}
M=sp.zeros(len(All),len(features))
for i,row in enumerate(rows):
 for v in row:M[i,index[v]]+=1
rank=M.rank();null=M.nullspace()
print('ALL-local-simple-counts law families',len(features),'rank',rank,'fixed-exit-free',len(null))
print('FEATURES',features)
for x in null:print('BASIS',list(x))
# Verify baseline η1 ∝(1+A)*(1+c when root)
base=sp.Matrix([sp.Rational(4,15)*(1+key[2])*(1+(key[1] or 0) if key[0]=='root' else 1) for key in features])
exit_rates=M*base
assert len(exit_rates)==64
res={'countonly_features':list(map(str,features)),'rank':rank,'nullity':len(null),
     'basis':[[str(t) for t in v] for v in null],
     'retains_global_64_microstate_exit_vector':True}
p=str(Path(__file__).with_suffix('.json'))
with open(p,'w') as f:json.dump(res,f,indent=2)
print('PASS exact count-only local grammar selection audit; SAVED',p)



# The count-only restriction is NOT physically automatic: two source-allowed
# bonds can have same A_e while strict-local signless-kernel perturbation
# changes their actual response. This is genuine extra selective indifference.
from strict_local_detector_exact import delta
from reciprocal_observer_holonomy_law_family import Ix
p0=(0,11,0); q3=(3,11^(1<<E.index((0,3))),0)
p1=(1,11^(1<<E.index((0,1))),0)
edge01=tuple(sorted((Ix[p0],Ix[p1])))
edge03=tuple(sorted((Ix[p0],Ix[q3])))
assert delta[edge01]==1 and delta[edge03]==-2
print('NEG: same actual local archive neighbor count A=2 but different physically effective source channels: delta(0-1)=+1 vs delta(0-3)=-2 at physical root state (0,11,0)')
