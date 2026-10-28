#!/usr/bin/env python3
"""Selje, after Truls q=2..6: endogen one-shot meter event switches physical rule.

Start with exactly Truls' chosen q-clique grammar, K=2q; distinguish U
(uniform hazard per eligible q-clique) from P (free-port multiplicity).
Additional physically registered meter event, hazard mu, one time, changes
all later selection rates from U to P. Meter M:0->1 is a real transition
in the *chosen* model. The external simulator evaluates the coupling,
but M is an actual bit in the modeled dynamics. Its local preparation,
readout, energy and physical reason for equal Poisson hazards are OPEN.

For each active state S with U total rate r and outgoing children:
    H_P(S) = sum r_P(S->S') H_P(S') / sum r_P
    H_M(S) = [sum r_U(S->S') H_M(S') + mu H_P(S)] / [r + mu].
This is an exact absorbing probability result, conditional on chosen model.
"""
import sys,importlib.util,json,time
from pathlib import Path
from collections import Counter,deque
from functools import lru_cache
from fractions import Fraction as F
q=int(sys.argv[1]) if len(sys.argv)>1 else 2
HERE=Path(__file__).resolve().parent
modpath=HERE/"truls_q_hypergraph_independent_check.py"
spec=importlib.util.spec_from_file_location("truls_q_original",modpath)
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert mod.q==q and mod.K==2*q
MU_VALUES=(F(0),F(1),F(5),F(20))
def graph():
    start=mod.canon([q]*(q+1),__import__("itertools").combinations(range(q+1),q))
    states={start};todo=deque([start]);U={};P={}
    while todo:
        S=todo.popleft();us=Counter();ps=Counter()
        for e in S[1]:
            child=mod.child(S,e)
            us[child]+=1
            mul=1
            for i in e: mul*=mod.K-S[0][i]
            ps[child]+=mul
            if child not in states:states.add(child);todo.append(child)
        U[S]=us;P[S]=ps
    return start,U,P
def main():
    start,U,P=graph()
    @lru_cache(None)
    def hp(S):
        if mod.twin(S):return F(1)
        if not S[1]:return F(0)
        out=P[S];z=sum(out.values())
        return sum((F(w,z)*hp(ch) for ch,w in out.items()),F(0))
    @lru_cache(None)
    def hu(S):
        if mod.twin(S):return F(1)
        if not S[1]:return F(0)
        out=U[S];z=sum(out.values())
        return sum((F(w,z)*hu(ch) for ch,w in out.items()),F(0))
    @lru_cache(None)
    def hm(S,mu):
        if mod.twin(S):return F(1)
        if not S[1]:return F(0)
        out=U[S];z=sum(out.values())
        return (sum((F(w)*hm(ch,mu) for ch,w in out.items()),F(0))+mu*hp(S))/(z+mu)
    base=hu(start);ports=hp(start)
    rows=[]
    for mu in MU_VALUES:
        v=hm(start,mu)
        assert mu or v==base
        assert min(base,ports)<=v<=max(base,ports), (q,mu,v,base,ports)
        rows.append({"mu":str(mu),"exact_fraction":str(v),"decimal":float(v)})
    assert rows[0]["decimal"]==float(base)
    print("PASS",q,"states",len(U),"U",str(base),"P",str(ports),
          "switch",[round(r["decimal"],9) for r in rows],flush=True)
    out={"experiment":"physical one-shot meter modifies local kinetic law q-clique",
      "q":q,"K":2*q,"states":len(U),
      "Truls_original_uniform":str(base),"Truls_original_ports":str(ports),
      "chosen_meter_rate":rows,
      "equation":"H_M(S)=[sum_e U_e H_M(S_e)+mu H_P(S)]/[sum_e U_e + mu]",
      "status":["REP","DER","DEM","NEG","OPEN"],
      "caveat":"The meter's one-shot law-switch and Poisson rate mu are extra physical assumptions; not ontic GTRCM law selection.",
      "source":"Truls q_hypergraph_exact_uniform_and_port.py, q-grammatical priority Vilde"}
    target=HERE/("truls_meter_switch_general_q"+str(q)+".json")
    target.write_text(json.dumps(out,indent=2,ensure_ascii=False))
    print("SAVED",target)
if __name__=="__main__":main()
