#!/usr/bin/env python3
"""
New operational quotient falsification, Truls/Vilde q-clique critical class.
Within BIRTH-ONLY grammar the active q-clique quotient H(G) remains
exactly TWO disjoint fronts with degree multiset q,...,2q-1, regardless
of the number of births already taken on the left front.

BUT an additional local instrument which can compare current FRONT TIPS
through a physical path of <=2 existing bonds has different ACCESS:
the distance between current tips grows as one front renews, while H(G)
is unchanged. For q2, it changes from 2 to 3 after two local births.
No external full-graph reader is attributed to internal probe: a
distance<=2 probe requires an existing common-neighbor mediator.
The program audits GLOBAL paths only as the mathematical verifier.

The proof is about selected graph/local-contact REPRESENTATION, not
spatial light cones nor phenomenology.
"""
from pathlib import Path
from itertools import combinations
from collections import deque
import json
def make(q):
 E=set(tuple(sorted(pair)) for pair in combinations(range(q+1),2))
 active=list(range(q))
 for u in range(q+1,2*q+2):
  E.update(tuple(sorted((u,z))) for z in active)
  active=active[1:]+[u]
 return frozenset(E),2*q+2
def degrees(G,n):
 d=[0]*n
 for x,y in G:d[x]+=1;d[y]+=1
 return d
def cliques(G,n,q,K):
 D=degrees(G,n)
 adj=[set() for _ in range(n)]
 for x,y in G:adj[x].add(y);adj[y].add(x)
 alive={z for z in range(n) if D[z]<K}
 arr=[]
 def walk(b,opts):
  if len(b)==q:arr.append(tuple(sorted(b)));return
  while opts:
   v=opts.pop()
   walk(b+[v],opts&adj[v])
 walk([],alive)
 return sorted(arr)
def dist(G,n,a,b):
 adj=[[] for _ in range(n)]
 for x,y in G:adj[x].append(y);adj[y].append(x)
 seen={a};Q=deque([(a,0)])
 while Q:
  v,d=Q.popleft()
  if v==b:return d
  for z in adj[v]:
   if z not in seen:seen.add(z);Q.append((z,d+1))
 return None
def common_neighbors(G,n,a,b):
 adj=[set() for _ in range(n)]
 for x,y in G:adj[x].add(y);adj[y].add(x)
 return sorted(adj[a]&adj[b])
data=[]
for q in range(2,13):
 K=2*q;G,n=make(q)
 fronts=cliques(G,n,q,K)
 assert len(fronts)==2 and not set(fronts[0])&set(fronts[1])
 left=set(fronts[0]);right=set(fronts[1])
 ref_signature=sorted(sorted(degrees(G,n)[i] for i in f) for f in fronts)
 steps=[]
 first_unavailable=None
 for k in range(0,3*q+7):
  d=degrees(G,n)
  tops=[next(x for x in f if d[x]==K-1) for f in (left,right)]
  dL,dR=tops
  dc=dist(G,n,dL,dR)
  mediators=common_neighbors(G,n,dL,dR)
  A=cliques(G,n,q,K)
  assert len(A)==2 and sorted(sorted(d[x] for x in f) for f in A)==ref_signature
  assert any(set(f)==left for f in A) and any(set(f)==right for f in A)
  # Is there at least one possible local mediator for the current tips?
  available=dc<=2
  if first_unavailable is None and not available:first_unavailable=k
  steps.append({'number_of_left_front_births':k,
                'current_tip_left':dL,'current_tip_right':dR,
                'distance':dc,'common_mediator_vertices':mediators,
                'is_local_path_at_most_2':available,
                'active_quotient_signature':ref_signature})
  new=n
  # Replace the locally MOST SATURATED participant; new local q-clique.
  G=frozenset(set(G)|{tuple(sorted((new,v))) for v in left})
  n+=1
  dnew=degrees(G,n)
  left=(left-{dL})|{new}
  assert sorted(dnew[v] for v in left)==list(range(q,K)),(q,k,left)
 assert first_unavailable is not None,(q,steps[-1])
 data.append({'q':q,'K':K,'first_birth_count_when_tips_no_longer_within_two_edges':first_unavailable,
              'steps':steps})
 print('q',q,'initial_dist',steps[0]['distance'],'first_distance_gt2_after_local_births',first_unavailable,
       'dist_sequence',[s['distance'] for s in steps[:min(14,len(steps))]],
       'ACTIVE_H_ALWAYS_SAME=True')
assert data[0]['steps'][0]['distance']==2
assert data[0]['steps'][1]['distance']==2
assert data[0]['steps'][2]['distance']==3
print('PASS exact same birth-only active Markov quotient versus different LOCAL MEDIATOR instrument availability')
out=Path(__file__).with_name('gtrcm_hidden_topology_meter_access_results.json')
out.write_text(json.dumps(data,ensure_ascii=False,indent=2))
