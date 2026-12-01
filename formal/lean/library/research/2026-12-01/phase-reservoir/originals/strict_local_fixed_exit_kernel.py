#!/usr/bin/env python3
from pathlib import Path
"""Find strictly LOCAL (clock cannot be read at remote edge) S3-equivariant
conductance perturbations that preserve every exact full microstate exit rate,
fixed root clock rate, full uniform pi and energy.
"""
from fixed_local_escape_kinetic_kernel import orbits,edges,edge_list,All,Ix,E,S,move_orbits
import sympy as sp,json
move_mat=S[:,move_orbits]
edge_to_orb={e:i for i,orb in enumerate(orbits) for e in orb}
relations=[]
nonlocal_checked=0
for p,m,c in All:
 if c!=0:continue
 for (u,v) in E:
  if p not in (u,v) or 0 in (u,v):continue
  dest=(v if p==u else u,m^(1<<E.index((u,v))),c)
  dest1=(v if p==u else u,m^(1<<E.index((u,v))),1)
  s0=(min(Ix[(p,m,0)],Ix[dest]),max(Ix[(p,m,0)],Ix[dest]))
  s1=(min(Ix[(p,m,1)],Ix[dest1]),max(Ix[(p,m,1)],Ix[dest1]))
  a=edge_to_orb[s0];b=edge_to_orb[s1]
  assert a in move_orbits and b in move_orbits
  row=[sp.Integer(0)]*len(move_orbits)
  row[move_orbits.index(a)]+=1
  row[move_orbits.index(b)]-=1
  if any(row):relations.append(row)
  nonlocal_checked+=1
A=move_mat.col_join(sp.Matrix(relations))
N=A.nullspace()
print('CLOCK-INVISIBLE-SOURCE CHECK',nonlocal_checked,'restrictions',len(relations),
 'rooted_local_symmetric_kinetic_freedom',len(N))
for j,x in enumerate(N):
 full={i:x[k] for k,i in enumerate(move_orbits)}
 print('LOCAL_KERNEL',j,{o:str(v) for o,v in full.items() if v},flush=True)
assert len(N)>=1
# Check generated rate coefficient is determined entirely by physical edge-local
# data: source endpoint, clock bit only at root, all edge-memory incident to e.
def local_key(edge,st):
 p,m,c=st
 u,v=edge
 near=tuple((j,(m>>j)&1) for j,e in enumerate(E) if u in e or v in e)
 return edge,p,near,(c if 0 in edge else None)
for v in N:
 by={}
 for state in All:
  p,m,c=state
  for e in E:
   if p not in e:continue
   dst=(e[1] if p==e[0] else e[0],m^(1<<E.index(e)),c)
   a=tuple(sorted((Ix[state],Ix[dst])))
   coef=v[move_orbits.index(edge_to_orb[a])]
   key=local_key(e,state)
   if key in by:assert by[key]==coef,('nonlocal',key,by[key],coef)
   by[key]=coef
 print('PASS local coefficient is one function of real adjacent registers, current local source occupancy and local clock where incident; patterns',len(by))
res={'restrictions_checked':nonlocal_checked,'local_permutation_invariant_kernel_dim':len(N),
     'basis':[[str(t) for t in vec] for vec in N],
     'move_orbit_ids':move_orbits}
path=str(Path(__file__).parent/'strict_local_fixed_exit_kernel.json')
with open(path,'w') as f:json.dump(res,f,indent=2)
print('PASS strict locality + full exact microstate exit rates + stationary pi + physical clock rate; SAVED',path)
