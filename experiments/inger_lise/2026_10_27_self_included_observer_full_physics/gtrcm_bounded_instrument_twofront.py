#!/usr/bin/env python3
"""
Physical sensor has TWO distinct prepared memory bits, pre-existing
physical vertex A, shared finite bond-energy resource R. Local contact
(i) joins tip_i--A if admissible, (ii) transfers one reservoir token,
(iii) flips exactly memory bit_i. Reverse contact unbinds and restores
resource and bit. This is a fully reversible chosen contact extension
of Truls/Vilde's critical q-tree birth-only two-front construction.

R=0: no contact, two fronts.
R=1: first selected contact kills its front; other renews.
R>=2: two contacts kill both fronts, both records mL=mR=1.
At R=1, order L,R versus R,L changes which living front survives.
At R=2, two orders commute at final (though intermediates differ).

Energy H=eps*(number of bonds+R) is conserved under CONTACT,
NOT under original q-birth unless an additional physical supply is
modeled. No free measurement and no pretended fundamental clock.
"""
from itertools import combinations
from pathlib import Path
import json
def make(q):
 K=2*q
 E={tuple(sorted(e)) for e in combinations(range(q+1),2)}
 win=list(range(q))
 for t in range(q+1,2*q+2):
  E.update(tuple(sorted((t,j))) for j in win)
  win=win[1:]+[t]
 observer=2*q+2
 return frozenset(E),observer+1,observer
def deg(E,n):
 d=[0]*n
 for a,b in E:d[a]+=1;d[b]+=1
 return d
def qcliques(E,n,q,K):
 d=deg(E,n)
 adj=[set() for _ in range(n)]
 for a,b in E:adj[a].add(b);adj[b].add(a)
 valid={j for j in range(n) if d[j]<K}
 acc=[]
 def rec(r,allowed):
  if len(r)==q:acc.append(tuple(sorted(r)));return
  while allowed:
   v=allowed.pop()
   rec(r+[v],allowed&adj[v])
 rec([],valid)
 return sorted(acc)
def contact(E,n,q,R,record,tip,observer,index):
 K=2*q
 bond=tuple(sorted((tip,observer)))
 d=deg(E,n)
 if bond not in E:
  if R==0 or d[tip]>=K or d[observer]>=K:return E,R,record
  tmp=set(E);tmp.add(bond)
  E=frozenset(tmp);R-=1;record=record^(1<<index)
 else:
  tmp=set(E);tmp.remove(bond)
  E=frozenset(tmp);R+=1;record=record^(1<<index)
 return E,R,record
rows=[]
for q in range(2,17):
 K=2*q; E,n,observer=make(q)
 L,R=qcliques(E,n,q,K)
 assert set(L).isdisjoint(R)
 d=deg(E,n)
 tips=[max(front,key=lambda v:d[v]) for front in (L,R)]
 assert all(d[v]==K-1 for v in tips)
 for reserve in (0,1,2,3):
  endpoints=[]
  for order in ((0,1),(1,0)):
   G,r,m=E,reserve,0
   for index in order:
    G,r,m=contact(G,n,q,r,m,tips[index],observer,index)
    assert len(G)+r==len(E)+reserve
   nactive=len(qcliques(G,n,q,K))
   expected=2-min(reserve,2)
   assert nactive==expected,(q,reserve,order,nactive)
   # Local records mark WHICH physical frontier was touched.
   expected_record=0 if reserve==0 else (1<<order[0] if reserve==1 else 3)
   assert m==expected_record,(q,reserve,m,expected_record)
   endpoints.append((G,r,m,nactive))
   for index in reversed(order):
    G,r,m=contact(G,n,q,r,m,tips[index],observer,index)
   assert (G,r,m)==(E,reserve,0)
  if reserve>=2:assert endpoints[0]==endpoints[1]
  if reserve==1:
   assert endpoints[0][2]!=endpoints[1][2] and endpoints[0][3]==endpoints[1][3]==1
  rows.append({'q':q,'K':K,'resource_reserve':reserve,'number_active_after':endpoints[0][3],
               'record_LR_order':endpoints[0][2],'record_RL_order':endpoints[1][2],
               'full_contact_inversion':True,'H_conserved_during_contacts':True})
 # One probe leaves the other front self-renewable after an allowed birth.
 G,r,m=contact(E,n,q,1,0,tips[0],observer,0)
 survivor=qcliques(G,n,q,K)
 assert len(survivor)==1
 parent=survivor[0]
 new=n
 G2=frozenset(set(G)|{tuple(sorted((v,new))) for v in parent})
 remaining=qcliques(G2,n+1,q,K)
 assert len(remaining)==1,(q,remaining)
 dd=deg(G2,n+1)
 assert sorted(dd[v] for v in remaining[0])==list(range(q,K))
 print(f"q={q:2d} K={K:2d} reserve0=>2fronts reserve1=>1front+1record reserve2=>0fronts+2records; order-sensitive if R1; inverse exact.")
path=Path(__file__).with_name('gtrcm_bounded_instrument_twofront_results.json')
path.write_text(json.dumps(rows,indent=2))
print('PASS all q=2..16; both measurement orders; R=0..3; two memories + shared resource; critical survivor regenerates; 120 total cases')
print('CONSERVATION_SCOPE: eps*(bond_count + reserve) invariant only for chosen sensing contact; q-birth may require additional real fuel/energy.')
