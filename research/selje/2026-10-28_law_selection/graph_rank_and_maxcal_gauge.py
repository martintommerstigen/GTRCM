#!/usr/bin/env python3
"""Selje: cross-branch exact kinetic-law rank and gauge test.
Original synthesis of Truls connected-clock conservation, Vilde capacity,
Inger Lise physical access, Iben lumpability, and Selje internal rate example.
All graph/CTMC structures assumed REP. Classical linear algebra, NOT new GEN.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
def rank_rows(mat):
 a=[[Q(x) for x in row] for row in mat]
 if not a:return 0
 n=len(a);m=len(a[0]);r=0
 for j in range(m):
  pivot=next((i for i in range(r,n) if a[i][j]),None)
  if pivot is None:continue
  a[r],a[pivot]=a[pivot],a[r]
  v=a[r][j]
  a[r]=[q/v for q in a[r]]
  for i in range(n):
   if i!=r and a[i][j]:
    v=a[i][j]
    a[i]=[x-v*y for x,y in zip(a[i],a[r])]
  r+=1
  if r==n:break
 return r
def unsigned_incidence(n,edges):
 out=[[0]*len(edges) for i in range(n)]
 for j,(u,v) in enumerate(edges):
  assert u!=v
  out[u][j]+=1;out[v][j]+=1
 return out
def cycle(n):
 return [(i,(i+1)%n) for i in range(n)]
def graph_rank(label,n,edges):
 r=rank_rows(unsigned_incidence(n,edges))
 return dict(name=label,vertices=n,edges=len(edges),rank=r,
             kinetic_nullity=len(edges)-r)
def main():
 records=[]
 for n in range(3,13):
  r=graph_rank("C"+str(n),n,cycle(n))
  # Connected bipartite iff n even; rank n-1 then 1 free conductance.
  assert r["kinetic_nullity"]==(1 if n%2==0 else 0),r
  records.append(r)
 for n in range(2,12):
  edges=[(i,i+1) for i in range(n-1)]
  r=graph_rank("path"+str(n),n,edges)
  assert r["kinetic_nullity"]==0
  records.append(r)
 # Two source layers C4, and physical x-sensitive meter flips (vertical).
 edges0=cycle(4)
 edges=[(i+4*m,j+4*m) for m in (0,1) for i,j in edges0]
 vertical=[(i,i+4) for i in range(4)]
 full=graph_rank("C4 x K2 full",8,edges+vertical)
 assert (full["edges"],full["rank"],full["kinetic_nullity"])==(12,7,5)
 records.append(full)
 # Vertical sensor conductances fixed, leaving two independent horizontal
 # C4 layers: 2 one-parameter kinetic families. Selecting layer m1 leaves one.
 layer=graph_rank("m0 C4",4,edges0)
 assert layer["kinetic_nullity"]==1
 # 2 alternate conductance arrays; each physical site has 4 total exit
 xA=[Q(1),Q(3),Q(1),Q(3)]
 xB=[Q(3),Q(1),Q(3),Q(1)]
 B=unsigned_incidence(4,edges0)
 for row in B:
  assert sum(a*b for a,b in zip(row,xA))==4
  assert sum(a*b for a,b in zip(row,xB))==4
 # Every rate convex combination of these remains same local activity:
 for t in (Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)):
  xr=[t*a+(1-t)*b for a,b in zip(xA,xB)]
  assert all(sum(a*b for a,b in zip(row,xr))==4 for row in B)
 # Maximum entropy without physical measure changes on label splitting
 import math
 def H(v):
  return -sum(float(p)*math.log2(float(p)) for p in v if p)
 two=[Q(1,2),Q(1,2)]
 naive_three=[Q(1,3)]*3
 physical_three=[Q(1,4),Q(1,4),Q(1,2)]
 assert sum(naive_three[:2])==Q(2,3)
 assert sum(physical_three[:2])==Q(1,2)
 assert H(naive_three)>H(physical_three)
 # For Truls 5-sector stoichiometric changes, two independent constants
 # until actual exchange source->clock mixes physical reservoirs.
 q=3
 old=[[q,0,0,-q,0],[0,1,0,-1,0],[0,0,1,0,-1]]
 new=old+[[0,0,0,-1,1]]
 assert rank_rows(old)==3 and rank_rows(new)==4
 # A changed actual exchange column raises rank, but adding its kinetic
 # rate alpha does not affect left nullspace for any alpha>0.
 for alpha in (Q(1,8),Q(1),Q(9)):
  scaled=old+[[v*alpha for v in new[-1]]]
  assert rank_rows(scaled)==4
 out={"status":["REP","DER","DEM","NEG","OPEN"],
 "theorem":"For finite connected undirected physical event graph with symmetric edge-conductances c_e>0 and specified vertex escape fluxes s=B_unsigned*c, solution interior is affine dimension |E|-rank(B). Rank B is |V|-1 for bipartite connected graphs; |V| otherwise. In particular even cycles have one free alternating-conductance parameter.",
 "physical_meter_graph":{"full":full,"horizontal_rings":2,
       "free_horizontal_with_vertical_rates_fixed":2,
       "free_horiz_after_m1_layer_fixed":1,
       "all_8_full_states_and_static_escape_can_be_same":True},
 "graphs":records,
 "representation_prior":{"two_physical_channels":[str(v) for v in two],
   "naive_unphysical_three_labels":[str(v) for v in naive_three],
   "correct_pushforward_three_labels":[str(v) for v in physical_three],
   "entropy_two_bits":H(two),"entropy_naive_three_bits":H(naive_three),
   "entropy_correct_refinement_bits":H(physical_three),
   "naive_probability_A_after_spurious_double_label":"2/3",
   "gauge_consistent_probability_A":"1/2"},
 "Truls_stoichiometry":{"without_physical_clock_source_exchange_rank":3,
   "with_physical_clock_source_exchange_rank":4,
   "number_of_independent_additive_invariants_before":2,
   "number_of_independent_additive_invariants_after":1,
   "free_positive_exchange_rate_alphas":["1/8","1","9"]},
 "limits":["These are existing graph incidence/rank and Shannon identities, not newly proven GTRCM principles.",
          "Local physical event graph and escape rates are imported; positivity must be checked when perturbing kernel directions.",
          "Connected graph with edges positive assumed; fixed exit-flux constraints may be infeasible for some graphs.",
          "Maximum entropy is representation-dependent until physical reference measure is specified; even a reference measure does not explain why nature has it.",
          "More empirical protocols can identify a parameter without generating it from P0-P11.",
          "No derivation of universe constants, Lorentz, Born, standard model, or actual subjects." ]}
 target=Path(__file__).with_name("2026_10_28_cross_branch_kinetic_rank_results.json")
 target.write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print("PASS",len(records),"graph-rank cases; connected 8-state observant system |E|=12 rank7 nullity5")
 print("PASS C4 alternating conductance freedom, unchanged exit4 at each site")
 print("PASS Truls stoichiometry rank3 to rank4; kinetic alpha free")
 print("PASS naive max entropy label duplication changes P(A) 1/2 to 2/3; correct physical pushforward unchanged")
 print("SAVED",target)
if __name__=="__main__":main()
