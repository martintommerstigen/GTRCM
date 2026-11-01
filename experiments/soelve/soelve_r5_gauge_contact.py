#!/usr/bin/env python3
"""R5: local phase comparison and closed-loop gauge-invariant consequence.
A compact SO(2) transport representation is CHOSEN; local re-description
forces link covariance. Gauge curvature is inferred from loop response,
not generated as a Maxwell/Yang-Mills field or a real electromagnetic charge.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import json

Z,O=F(0),F(1)
I=((O,Z),(Z,O))
MINK=(O,O,F(-1),F(-1),F(-1),F(-1),F(-1),F(-1))
def mul(a,b):
 n=len(a)
 return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(n)),Z)
                    for j in range(len(b[0]))) for i in range(n))
def transpose(a):
 return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))
def rot(q):
 q=F(q)
 den=O+q*q/4
 c=(O-q*q/4)/den
 s=q/den
 u=((c,-s),(s,c))
 assert mul(transpose(u),u)==I
 return u
def tr(a):
 return sum((a[i][i] for i in range(len(a))),Z)
def linked_path(links):
 # links e_i maps site i -> i+1, last maps 3->0
 # later transport multiplies on LEFT: 0->1->2->3->0
 ans=I
 for a in links:ans=mul(a,ans)
 return ans
def gauge_links(links,g):
 return tuple(mul(mul(g[(i+1)%4],links[i]),transpose(g[i]))
             for i in range(4))
def lift(U):
 return tuple(tuple(U[i%2][j%2] if i//2==j//2 else Z
                    for j in range(8)) for i in range(8))
def metric():
 return tuple(tuple(MINK[i] if i==j else Z for j in range(8))
              for i in range(8))
def boost():
 # Real 4-complex-vector boost mixing two timelike and two x components.
 c,s=F(17,15),F(8,15)
 r=[[F(i==j) for j in range(8)] for i in range(8)]
 for u,v in ((0,2),(1,3)):
  r[u][u]=r[v][v]=c
  r[u][v]=r[v][u]=s
 return tuple(tuple(row) for row in r)
def run(out="r5_gauge_contact_results.json"):
 links=(rot(F(1,3)),rot(F(1,2)),rot(F(0)),rot(F(-1,3)))
 g=(rot(F(-1,2)),rot(F(2,3)),rot(F(1)),rot(F(-1,4)))
 W=linked_path(links)
 g_links=gauge_links(links,g)
 W_new=linked_path(g_links)
 assert W!=I
 assert W_new==mul(mul(g[0],W),transpose(g[0]))
 assert tr(W_new)==tr(W)
 # Individual link response is not invariant under independently changed
 # local phase frames; only the physically closed comparison is.
 assert any(links[i]!=g_links[i] for i in range(4))
 open_orig=mul(mul(links[2],links[1]),links[0])
 open_new=mul(mul(g_links[2],g_links[1]),g_links[0])
 assert open_new==mul(mul(g[3],open_orig),transpose(g[0]))
 assert tr(open_new)!=tr(open_orig)

 # With no independent, physically acting link degree of freedom, local
 # frame changes can make all connection phases PURE GAUGE (flat).
 pure=tuple(mul(g[(i+1)%4],transpose(g[i])) for i in range(4))
 assert linked_path(pure)==I

 B=metric();bt=boost()
 assert mul(mul(transpose(bt),B),bt)==B
 for u in (*links,*g):
  Q=lift(u)
  assert mul(mul(transpose(Q),B),Q)==B
  assert mul(Q,bt)==mul(bt,Q)
 summary={"status":"REP / DER / DEM, NOT Maxwell or full GTRCM GEN",
          "closed_loop_trace":str(tr(W)),
          "after_independent_local_rephasing":str(tr(W_new)),
          "nonflat_loop":W!=I,
          "all_flat_pure_gauge_transport_has_identity_loop":True,
          "individual_link_responses_are_local_frame_dependent":True,
          "open_chain_trace_not_locally_gauge_invariant":True,
          "phase_link_preserves_r4_metric":True,
          "phase_link_commutes_with_chosen_boost":True,
          "physical_limits":["SO(2) phases, link transport and graph were chosen",
             "Local-gauge covariance constrains comparisons, not actual gauge dynamics",
             "A nontrivial Wilson loop needs physically available closed-path response",
             "No empirical electromagnetic charge, Maxwell equation, spontaneous particle, Einstein equation or measurement probabilities derived"]}
 Path(out).write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n")
 print("PASS: independent local phase changes leave closed-loop trace invariant.")
 print("PASS: open-path trace changes; pure-gauge loop has identity response.")
 print("PASS: link transport and boosts preserve the same R4 quadratic form.")
 return summary
if __name__=="__main__":run()
