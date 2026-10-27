#!/usr/bin/env python3
"""
Exact generalized q-path structure of Truls/Vilde critical two-front
q-clique birth graph, a sharp local-instrument access threshold.

For q>=2, after constructing both fronts by q+1 rolling births, the
entire current graph is EXACTLY the qth power P_N^q of a finite path:
original path order [q,0,1,...,q-1,q+1,...,2q+1].
One more birth at the left q-clique prepends one new vertex to this
path order. Induction proves graph remains P_N^q.

On the path, unsaturated left and right q-fronts are positions 0..q-1
and N-q..N-1. Their maximum-degree tips are at position q-1 and N-q.
After k left births, N=2q+2+k, tip rank separation=N-2q+1=k+3.
An edge jumps at most q ranks and every step of length <=q is an edge.
Hence graph distance:
  d_q(k)=ceil((k+3)/q)=1+floor((k+2)/q).
A PHYSICALLY LOCAL 2-edge-mediating instrument can compare these tips
iff d<=2, i.e. k <= 2q-3. After k=2q-2 births it cannot, while the
birth-only active q-hypergraph quotient remains exactly unchanged.
This is conditional on a selected physical radius-2 instrument and
Truls/Vilde's birth grammar, not generated physical spacetime.
"""
from pathlib import Path
from itertools import combinations
from collections import deque
import json
def power(order,q):
 e=set()
 for i in range(len(order)):
  for j in range(i+1,min(len(order),i+q+1)):
   e.add(tuple(sorted((order[i],order[j]))))
 return frozenset(e)
def make(q):
 e=set(tuple(sorted(v)) for v in combinations(range(q+1),2))
 w=list(range(q))
 for new in range(q+1,2*q+2):
  e.update(tuple(sorted((new,u))) for u in w)
  w=w[1:]+[new]
 return frozenset(e)
def shortest(e,n,a,b):
 adj=[set() for _ in range(n)]
 for u,v in e:adj[u].add(v);adj[v].add(u)
 queue=deque([(a,0)]);seen={a}
 while queue:
  z,dist=queue.popleft()
  if z==b:return dist
  for x in adj[z]:
   if x not in seen:seen.add(x);queue.append((x,dist+1))
 return None
def degree(e,n):
 d=[0]*n
 for u,v in e:d[u]+=1;d[v]+=1
 return d
results=[]
count=0
for q in range(2,17):
 K=2*q
 E=make(q)
 order=[q]+list(range(q))+list(range(q+1,2*q+2))
 assert E==power(order,q),(q,'seed not path-power')
 for k in range(0,4*q+5):
  assert len(order)==2*q+2+k
  assert E==power(order,q),(q,k,'wrong adjacency')
  d=degree(E,len(order))
  left=order[:q];right=order[-q:]
  assert set(left).isdisjoint(right)
  assert sorted(d[i] for i in left)==list(range(q,2*q))
  assert sorted(d[i] for i in right)==list(range(q,2*q))
  tipL,tipR=order[q-1],order[-q]
  assert d[tipL]==K-1 and d[tipR]==K-1
  predicted=(k+3+q-1)//q
  observed=shortest(E,len(order),tipL,tipR)
  assert predicted==observed,(q,k,predicted,observed)
  assert (observed<=2)==(k<=2*q-3)
  count+=1
  new=2*q+2+k
  E=frozenset(set(E)|{tuple(sorted((new,u))) for u in left})
  order=[new]+order
 threshold=2*q-2
 results.append({'q':q,'critical_capacity_K':K,'last_accessible_k':threshold-1,
                 'first_inaccessible_k':threshold,
                 'distance_at_k0':(3+q-1)//q,
                 'distance_at_first_inaccessible':(threshold+3+q-1)//q,
                 'max_k_verified':4*q+4})
 print('q',q,'k_first_no_mediator',threshold,'formula_d=ceil((k+3)/q)',
       'exact_q_path_graph_and_tip_degrees_PASS')
Path(__file__).with_name('gtrcm_qpath_twofront_access_threshold_results.json').write_text(
 json.dumps({'status':'DER/DEM/NEG conditional graph repertoire','cases_checked':count,
             'inductive_path_power_theorem':True,'rows':results},indent=2))
print('PASS',count,'graphs validated independently against explicit P_N^q adjacency, shortest paths, active front capacities and local physical access')
