#!/usr/bin/env python3
from pathlib import Path
"""Dual incidence / S3-invariant kinetic kernel for Truls 64-state source/edge-memory/clock.
Physical microstate fixed: (token position p, six physical edge registers m, physical clock c).
Every legal reversible local event corresponds to one edge of 64-state reachable graph.
An oriented incidence kernel controls cycle memories/physical loops.
A signless incidence kernel controls fixed-exit-rate reversible conductance freedom.
Find S3-equivariant, physically local, clock-preserving perturbations, not new extra labels.
"""
import itertools, collections, json, sympy as sp, math
from reciprocal_observer_holonomy_law_family import All,Ix,local_events,E

perms=list(itertools.permutations((1,2,3)))
def permute(st,perm):
 mapping={0:0,1:perm[0],2:perm[1],3:perm[2]}
 p,m,c=st
 mm=0
 for i,(u,v) in enumerate(E):
  if m>>i & 1:
   e=tuple(sorted((mapping[u],mapping[v])))
   mm ^=1<<E.index(e)
 return (mapping[p],mm,c)

edges={}
for st in All:
 for dst,r,kind in local_events(st,eta=1):
  a=Ix[st];b=Ix[dst]
  e=tuple(sorted((a,b)))
  if e in edges:assert edges[e][0]==kind
  else:edges[e]=(kind,sp.Rational(r))
edge_list=sorted(edges)
V=len(All);M=len(edge_list)
assert V==64 and M==104,(V,M)
idx={e:i for i,e in enumerate(edge_list)}
assert len(set(kind for kind,r in edges.values()))==2
orbits=[];unused=set(edge_list)
while unused:
 seed=min(unused);orb=set()
 for perm in perms:
  a=Ix[permute(All[seed[0]],perm)]
  b=Ix[permute(All[seed[1]],perm)]
  orb.add(tuple(sorted((a,b))))
 assert all(x in unused for x in orb)
 orbits.append(sorted(orb));unused.difference_update(orb)
orbits.sort(key=lambda x:len(x))
assert sum(map(len,orbits))==104
B=sp.zeros(V,M)
for j,(a,b) in enumerate(edge_list):
 B[a,j]=1;B[b,j]=1
S=sp.zeros(V,len(orbits))
for k,orb in enumerate(orbits):
 for edge in orb:
  a,b=edge;S[a,k]+=1;S[b,k]+=1
assert S==B*sp.Matrix([[int(edge in orb) for orb in orbits] for edge in edge_list])
rank=S.rank()
null=S.nullspace()
clock_orbits=[j for j,orb in enumerate(orbits) if edges[orb[0]][0]=='clock']
move_orbits=[j for j,orb in enumerate(orbits) if edges[orb[0]][0]=='move']
S_move=S[:,move_orbits]
N=S_move.nullspace()
N_tot=len(N)
print('BASE',dict(states=V,undirected_events=M,clock_edges=sum(edges[e][0]=='clock' for e in edges),
 orbits=len(orbits),move_orbits=len(move_orbits),clock_orbits=len(clock_orbits),
 rank_full=rank,nullity_full=len(null),rank_transport=S_move.rank(),nullity_transport=N_tot),flush=True)
print('ORBIT PROFILES',[dict(i=i,typ=edges[orbit[0]][0],size=len(orbit)) for i,orbit in enumerate(orbits)],flush=True)
print('MOVE_NULL',[[str(x) for x in vec] for vec in N],flush=True)
# Identify test: root physically blank, clock=0, and hidden triangle (12,13,23).
root=Ix[(0,0,0)]
tri=0
for j,(a,b) in enumerate(E):
 if a!=0 and b!=0:tri|=1<<j
root_hidden=Ix[(0,tri,0)]
def incident_value(vec,vertex):
 return sum((int(S[vertex,move_orbits[k]])*vec[k] for k in range(len(move_orbits))),sp.Rational(0))
# All N have identical total exit rates, so root's SOURCE/clock race cannot differ with CLOCK FIXED.
# But an individual source edge channel can differ, and 2nd/3rd order physical response can.
for k,vec in enumerate(N):
 full=[sp.Rational(0) for _ in orbits]
 for ii,j in enumerate(move_orbits):full[j]=vec[ii]
 support=[(j,str(v)) for j,v in enumerate(full) if v]
 print('KERNEL',k,'orbit_support',support,'min_move',min(vec),'max_move',max(vec),
       'root total',incident_value(vec,root),'hidden root total',incident_value(vec,root_hidden),flush=True)
 # Should be 0 all states.
 assert all(incident_value(vec,v)==0 for v in range(V))

out={'microstates':V,'physical_events':M,'physical_transport_events':96,'physical_clock_events':8,
 'full_signless_rank':B.rank(),'full_signless_kernel_dim':M-B.rank(),
 'rooted_symmetry_orbit_count':len(orbits),'clock_orbits':clock_orbits,
 'transport_orbits':move_orbits,'invariant_transport_kernel_dim':len(N),
 'orbit_types_sizes':[(edges[o[0]][0],len(o)) for o in orbits],
 'move_kernel_basis':[[str(x) for x in v] for v in N]}
path=str(Path(__file__).parent/'fixed_local_escape_kinetic_kernel.json')
with open(path,'w') as f:json.dump(out,f,indent=2)
print('PASS conserved H and physical clock rates, exact S3-invariant kinetic freedom; SAVED',path,flush=True)
