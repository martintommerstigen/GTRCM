#!/usr/bin/env python3
"""Selje: relational self-clock calibration graph and cycle-flatness theorem.

Assumes physically implementable cross-comparison rates rho_ij=c_i/c_j
between two calibrated local source+observer regimes i,j. No absolute
outside clock is needed: a connected physically accessed comparison graph
reconstructs all c_i up to a SINGLE global common scale. It is a known
graph-cohomology/gauge exactness condition, not a new fundamental theory.

An actual cross-reference must be physically transportable, energy-funded,
and stable; otherwise numerical edge ratios are mere analyst data. Nonflat
holonomy forbids a single globally stable scalar clock-family but can
indicate a physical non-integrable connection, not necessarily "false"
observations or Einstein curvature.

8 state model X=(x,m,w) and witness clock as in selfclock_statewise_gauge.py.
Physical permitted transitions source x flip, meter m flip, clock flip m and
w xor x. This gives an undirected, connected physical comparison graph.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import deque
import json
S=[(x,m,w) for x in range(2)for m in range(2)for w in range(2)]
IX={v:i for i,v in enumerate(S)}
E=set()
for i,(x,m,w) in enumerate(S):
  for to in [(1-x,m,w),(x,1-m,w),(x,1-m,w^x)]:
     j=IX[to]
     if i!=j:E.add(tuple(sorted((i,j))))
E=sorted(E)
N=len(S)
adj={i:[]for i in range(N)}
for u,v in E:adj[u].append(v);adj[v].append(u)
# Source local clock scaling family from previous exact model
c=[F(4+3*x+2*m+w,2) for x,m,w in S]
# Each realized *edge* calibration is ratio of state-specific clock scales.
edges={(u,v):c[u]/c[v] for u,v in E}
dist=lambda u,v:(edges[(u,v)] if u<v else 1/edges[(v,u)])
parent={0:None};stack=deque([0])
while stack:
    v=stack.popleft()
    for w in adj[v]:
        if w in parent:continue
        parent[w]=v;stack.append(w)
assert len(parent)==N
tree=set(tuple(sorted((u,v))) for v,u in parent.items() if u is not None)
assert len(tree)==N-1
# Solving only tree constraints, arbitrarily set c0=1 (UNIT CONVENTION).
rec={0:F(1)}
stack=deque([0])
while stack:
    v=stack.popleft()
    for w in adj[v]:
        if tuple(sorted((v,w))) not in tree or w in rec:continue
        rec[w]=rec[v]/dist(v,w)
        stack.append(w)
assert all(rec[i]==c[i]/c[0] for i in range(N))
# Every additional cycle closure is falsifiable, not fit:
holdout=[]
for a,b in E:
    if (a,b) not in tree:
       residual=(rec[a]/rec[b])/dist(a,b)
       assert residual==1
       holdout.append((a,b))
assert len(holdout)==len(E)-(N-1)
# A single extra physically miscalibrated edge changes measured holonomy.
if holdout:
    edge=holdout[0]
    changed=edges[edge]*F(7,5)
    loop_ratio=(rec[edge[0]]/rec[edge[1]])/changed
    assert loop_ratio==F(5,7) and loop_ratio!=1
# Check general exact cycle condition using fundamental chord loops:
# each oriented chord closes the tree path; nonflat if product !=1.
out={"status":["REP","DER","DEM","NEG","OPEN"],
 "theorem":"Positive directed edge-comparison ratios rho_ij on a connected graph equal c_i/c_j for positive local physical calibration factors c iff every closed oriented cycle has product rho=1. Reconstruct c from spanning tree; unique up to one common factor.",
 "proof":"Necessity telescopes products. Sufficiency: choose root c=1, integrate edge ratios along a spanning tree; any alternative path differs by a closed cycle, hence is path independent. Uniqueness via connectedness.",
 "source":"Selje's statewise clock-time-change gauge; Tuva's prior relational holonomy/cycles; Inger Lise's operational thermometric calibration. Standard graph-connection algebra, NOT novel pure-math theorem.",
 "physical_states":[list(s) for s in S],
 "physical_state_connections":[[u,v] for u,v in E],
 "rate_ratios":{"c":list(map(str,c)),"tree_reconstruction_relative":list(str(rec[i]) for i in range(N))},
 "falsifiable_cycle_checks":len(holdout),
 "nonflat_single_edge_perturbation":{"factor":"7/5","holonomy_residual":"5/7","meaning":"incompatible with single scalar local rate scale c_i, unless physical connection transport or calibration model enriched"},
 "n_states":N,"n_comparison_edges":len(E),"n_tree_edges":len(tree),
 "remaining_global_common_clock_scale":"unobservable by cross-ratios; fixing c_root=1 is conventional, not ontic time",
 "limits":["Physical cross-clock edge probes, rate comparators, memory registers and reference transfer are ASSUMED; they can fail or disrupt dynamics.",
 "Cycle holonomy !=1 refutes the assumed scalar-clock calibration, not necessarily nature or fundamental relativity.",
 "The positive clocks and an underlying finite state graph are model inputs, not P0-GEN or real gravity.",
 "This does not select why physical c_i or underlying Q take their values, only which comparison data can be coherently assembled."]
}
pth=Path(__file__).with_name("2026_10_28_clock_calibration_holonomy_results.json")
pth.write_text(json.dumps(out,indent=2,ensure_ascii=False))
print("PASS physical comparison states",N,"edges",len(E),"tree",len(tree),"independent cycle holdouts",len(holdout))
print("PASS unique relative clocks, 1 global free unit, nonflat actual holdout",edge,"5/7")
print("SAVED",pth)
