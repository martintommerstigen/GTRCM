#!/usr/bin/env python3
"""Selje GTRCM: minimum number of direct local detector sites to read every
physically present GF2 cycle archive on qth power of path P_n^q.

Starting theorem from Truls: for detector vertices W, direct incident
bond readout has ambiguity 2^beta(G[unobserved vertices]). So complete information
requires induced complement U=V\W to be acyclic.
q-power path is chordal, with triangles exactly triples within
q of their minimum, so forest iff for any 3 retained indices
u_i<u_{i+1}<u_{i+2}, we have u_{i+2}-u_i>q.
Greedy lex earliest packing 0,1,q+1,q+2,... maximizes U:
max_kept=2*floor(n/(q+1))+min(2,n%(q+1))
for q>=2. For q=1 graph already forest, formula also works.
Minimum W = n - max_kept. This is a fixed-representations
combinatorial result, not ontology or energy generation.

Exhaustive brute force all n<=13, q<=7 and exact large n=200 checks.
"""
from pathlib import Path
import itertools,json
def edges(n,q):
    return [(i,j) for i in range(n) for j in range(i+1,min(n,i+q+1))]
def beta(n,q,U):
    U=set(U);parent={v:v for v in U}
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    cycle=0
    for a,b in edges(n,q):
        if a not in U or b not in U:continue
        ra,rb=root(a),root(b)
        if ra==rb:cycle+=1
        else:parent[rb]=ra
    return cycle
def formula(n,q):
    v,r=divmod(n,q+1)
    return 2*v+min(2,r)
def greedy(n,q):
    return [i for i in range(n) if i%(q+1)<2]
def main():
    tests=0;subsets_checked=0;fails=[]
    for n in range(2,14):
      for q in range(1,min(n-1,7)+1):
        maxkept=-1
        for mask in range(1<<n):
          U=[i for i in range(n) if mask>>i&1]
          # fast triple criterion; prove by chordality of q power path
          trip=any(U[j+2]-U[j]<=q for j in range(len(U)-2))
          assert trip==(beta(n,q,U)>0),(n,q,U,trip)
          subsets_checked+=1
          if not trip:maxkept=max(maxkept,len(U))
        k=formula(n,q)
        g=greedy(n,q)
        assert maxkept==k and len(g)==k and beta(n,q,g)==0,(n,q,maxkept,k,g)
        tests+=1
    summary=[]
    for q in range(1,11):
      n=200
      u=greedy(n,q)
      minimum=n-len(u)
      assert minimum==n-formula(n,q)
      assert beta(n,q,u)==0
      all_beta=beta(n,q,range(n))
      front=set(range(q))|set(range(n-q,n))
      hidden=beta(n,q,set(range(n))-front)
      summary.append({"n":n,"q":q,"total_cycle_bits":all_beta,
          "simultaneous_minimum_local_sensor_sites":minimum,
          "minimum_sensor_fraction":minimum/n,
          "front_only_sensor_sites":len(front),
          "front_only_hidden_cycle_bits":hidden})
      print("PASS n200 q",q,"minimal detectors",minimum,"front-only hidden",hidden,flush=True)
    assert summary[1]["simultaneous_minimum_local_sensor_sites"]==66
    assert summary[1]["front_only_hidden_cycle_bits"]==194
    result={"status":["SRC","REP","DER","DEM","NEG","OPEN"],
       "source":"Truls 2026-10-28 physical GF2 cycle archive and h(W)=beta(G[V\\W])",
       "theorem":"For q-power path P_n^q and vertex-local incident-edge readout, all current cycle bits are distinguishable from simultaneous static detectors iff complement is forest; minimum number of detector sites is n-2*floor(n/(q+1))-min(2,n%(q+1)).",
       "proof":"P_n^q is chordal. A retained triplet forms a triangle iff its first and third original indices differ by <=q. Thus kept indices must satisfy u_(i+2)-u_i >=q+1. Earliest packing (0,1),(q+1,q+2),... is maximal; its complement W is a minimum feedback vertex set.",
       "exhaustive_n2_to13_q1_to7":tests,"all_vertex_subsets_checked":subsets_checked,
       "large_200_results":summary,
       "limits":["Physical q-power-path bonds and binary record construction assumed, not derived.",
        "Vertex instrument sets W are static, can read all incident current edge bits, and have perfect local outputs as an ideal REP; transmission and energy between many sensors not modeled.",
        "Active dynamical probes can expose hidden differences with fewer sites under extra feedback assumptions (see Selje active K4 probes).",
        "This is neither universal vision/consciousness bound nor unique physical law-selection."]}
    path=Path(__file__).with_name("2026_10_28_qpath_sensor_minimum_results.json")
    path.write_text(json.dumps(result,indent=2,ensure_ascii=False))
    print("PASS",tests,"parameter pairs and",subsets_checked,"all induced subgraph subsets; 10 n200 cases; SAVED",path)
if __name__=="__main__":main()
