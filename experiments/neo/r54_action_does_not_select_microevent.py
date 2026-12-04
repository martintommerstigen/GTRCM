#!/usr/bin/env python3
"""Neo R54: action + equilibrium + reversible contacts do NOT choose micro-law.

Uses Sølve R50's restricted action values as three chosen regime labels.
The action-to-weight function and Markov dynamics are introduced REP,
not generated from GTRCM, CFS, or an observed physics experiment.
All exact Fraction; no absolute clock required for the event-order test.
Provenance: Martin Tømmerstigen GTRCM; Neo after Sølve R50--R52.
Run: python3 r54_action_does_not_select_microevent.py
"""
from fractions import Fraction as F
import json

def action(t):
    t=F(t)
    return (79*t*t-88*t+48)/F(1152)

def setup():
    s=[action(t) for t in (F(0),F(44,79),F(1))]
    assert s==[F(1,24),F(29,1422),F(13,384)]
    raw=[1/(1+x) for x in s] # CHOSEN map; not a thermodynamic fact!
    pi=[x/sum(raw) for x in raw]
    assert pi==[F(2304188,6978013),F(2352225,6978013),F(2321600,6978013)]
    return s,pi

def rates(pi,a,b):
    a,b=F(a),F(b)
    assert a>0 and b>0
    q=[[F(0)]*3 for _ in range(3)]
    q[0][1]=a*pi[1]
    q[1][0]=a*pi[0]
    q[1][2]=b*pi[2]
    q[2][1]=b*pi[1]
    for i in range(3):
        q[i][i]=-sum(q[i][j] for j in range(3) if j!=i)
    assert all(sum(row)==0 for row in q)
    assert all(sum(pi[i]*q[i][j] for i in range(3))==0 for j in range(3))
    assert pi[0]*q[0][1]==pi[1]*q[1][0]
    assert pi[1]*q[1][2]==pi[2]*q[2][1]
    return q

def main():
    values,pi=setup()
    A=rates(pi,1,1)
    B=rates(pi,4,1)
    pa=A[1][0]/(A[1][0]+A[1][2])
    pb=B[1][0]/(B[1][0]+B[1][2])
    assert pa==F(397,797) and pb==F(397,497)
    assert A[1][2]==B[1][2] # not merely an absolute clock rescaling
    print(json.dumps({
      "status":"PASS","claim":"NEG against law-selection by action and equilibrium alone",
      "CFS_chosen_regime_actions":[str(v) for v in values],
      "common_selected_stationary_distribution":[str(v) for v in pi],
      "first_event_probabilities_from_middle":[str(pa),str(pb)],
      "shared_local_graph":True,"shared_detailed_balance":True,
      "changes_relative_event_order_without_an_external_clock":True,
      "limitations":"CHOSEN classical Markov rates and mapping S->pi; not actual CFS dynamics or fundamental physics"
    },indent=2,ensure_ascii=False))
if __name__=="__main__":
    main()
