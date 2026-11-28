#!/usr/bin/env python3
"""Selje: hidden K4 cycle vs dynamically accessible root event (Truls cross-check).
All 6 archive bits are physical m_e, 1 token at root, internal clock bit c.
Given selected reversible Truls law w_e=[4/(5(1+2eta))]*(1+eta*A_e(m))
at c=0 with root-local clock flip rate 3, compute exactly physically possible
root-edge or clock first-event probabilities. The first-event type MUST
be transferred to an actual prepped local latch to be 'for the observer';
the analyst distribution is a prospective probe calculation.

The new assertion: root snapshot has exactly 2 hidden loop records per
signature, yet for every eta>0 each pair is distinguished by first
physical local-event distribution. eta=0 leaves them inaccessible through
this protocol no matter repetitions. Analyzes effects on access, NOT
selection of eta or generation of quantum/GR.
"""
from fractions import Fraction as F
import itertools,json,math
from pathlib import Path
E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
ROOT_EDGES=[i for i,(u,v) in enumerate(E) if u==0 or v==0]
assert ROOT_EDGES==[0,1,2]
HIDDEN_TRIANGLE=sum(1<<i for i,(u,v) in enumerate(E) if u!=0 and v!=0)
assert HIDDEN_TRIANGLE==0b111000
def cycles():
    ans=[]
    for mask in range(1<<6):
        degree=[0]*4
        for i,(u,v) in enumerate(E):
            if mask>>i&1:degree[u]^=1;degree[v]^=1
        if not any(degree):ans.append(mask)
    assert len(ans)==8
    return ans
def observed(mask):
    return tuple((mask>>i)&1 for i in ROOT_EDGES)
def event_rates(mask,eta,clockbit=0):
    scale=F(4,5)/(1+2*eta)
    moves=[]
    for i in ROOT_EDGES:
        u,v=E[i]
        # Physical record adjacent to bond (NOT own bond)
        adjacent=sum(bool(mask>>j & 1) and bool(set(E[j])&set((u,v)))
                     for j in range(6) if j!=i)
        rate=scale*(1+eta*adjacent)*(1+clockbit)
        assert rate>0
        moves.append(rate)
    return moves+[F(3)]
def law(mask,eta,c=0):
    rates=event_rates(mask,eta,c)
    return [r/sum(rates) for r in rates]
def total_var(p,q):
    return sum(abs(a-b) for a,b in zip(p,q))/2
def shannon(xs):
    return -sum(float(v)*math.log2(float(v)) for v in xs if v)
def mutual(p,q):
    avg=[(x+y)/2 for x,y in zip(p,q)]
    return shannon(avg)-(shannon(p)+shannon(q))/2
def BC(p,q):
    return math.fsum(math.sqrt(float(a*b)) for a,b in zip(p,q))
def min_reps(p,q,target=.05):
    coef=BC(p,q)
    if abs(coef-1)<1e-14:return None
    return max(1,math.ceil(math.log(2*target)/math.log(coef)))
def main():
    arr=cycles()
    groups={}
    for mask in arr:groups.setdefault(observed(mask),[]).append(mask)
    assert len(groups)==4 and all(len(v)==2 for v in groups.values())
    assert all(a^b==HIDDEN_TRIANGLE for a,b in groups.values())
    outcomes=[]
    for eta in (F(0),F(1,100),F(1,10),F(1,2),F(1),F(2),F(5)):
        pairs=[]
        for sig,(a,b) in sorted(groups.items()):
            pa,pb=law(a,eta),law(b,eta)
            tv=total_var(pa,pb)
            # Independent closed forms for the four physically hidden pairs.
            predicted=(F(40)*eta/(9*(9+10*eta)) if sig==(0,0,0)
                       else F(184)*eta/(27*(27+62*eta)))
            assert tv==predicted,(eta,sig,tv,predicted)
            if eta==0:assert tv==0
            else:assert tv>0
            pairs.append({"root_snapshot":list(sig),"physical_archive_masks":[a,b],
                "root_local_clock_and_3_port_probs_a":[str(x) for x in pa],
                "root_local_clock_and_3_port_probs_b":[str(x) for x in pb],
                "total_variation_exact":str(tv),
                "optimal_single_trial_success":float((1+tv)/2),
                "mutual_info_bits_if_uniform_hidden":mutual(pa,pb),
                "Bhattacharyya_overlap":BC(pa,pb),
                "sufficient_independent_reps_error_at_most_5pct":min_reps(pa,pb)})
        outcomes.append({"eta":str(eta),"pairs":pairs,
                 "minimum_tv":min(float(F(v["total_variation_exact"])) for v in pairs),
                 "maximum_tv":max(float(F(v["total_variation_exact"])) for v in pairs)})
        print("PASS eta",eta,"minTV",outcomes[-1]["minimum_tv"],
            "maxTV",outcomes[-1]["maximum_tv"],flush=True)
    blank,hidden=0,HIDDEN_TRIANGLE
    for eta in (F(0),F(1,100),F(1,2),F(1),F(2),F(5)):
        p=law(blank,eta);q=law(hidden,eta)
        assert sum(p[:3])==F(4)/(9+10*eta)
        assert sum(q[:3])==F(4,9)
        assert total_var(p,q)==F(40)*eta/(9*(9+10*eta))
    # Difference in root-ports could be inferred only through physically
    # available separate port-specific detector plus a clock and latch.
    out={"status":["SRC","REP","DER","DEM","NEG","OPEN"],
         "source":"Independent program based on Truls's 2026-10-28 K4 token+edge-bit+local-clock law",
         "physical_state_roles":"source token at root0, six physical archive bits at edges, physical clock bit0; readout by local root source-vs-clock and per-root-bond event port",
         "physical_access_direct":"four pairs of current loop records share the identical three root-incident archive bits",
         "physical_access_dynamic":"for every chosen eta>0, local source/clock first-event distribution distinguishes all four previously hidden pairs",
         "eta_zero":"all four hidden pairs indistinguishable to this physically specified first-event protocol",
         "closed_form_blank_source_move":"4/(9+10eta)",
         "closed_form_hidden_triangle_source_move":"4/9",
         "closed_form_TV_blank_vs_hidden":"40eta/(9*(9+10eta))",
         "small_eta_TV":"(40/81)eta+O(eta**2)",
         "outcome_basis":["source_exits_along_root_bond_01","source_exits_along_root_bond_02","source_exits_along_root_bond_03","physical_local_clock_flips"],
         "pairs_per_eta":4,"conditions":outcomes,
         "restrictions":["All finite graph/clock/eta/local-event probabilities are already represented; not nature's law.",
         "A physical event-type latch, resource prep and reset are assumed for a single trial, not derived.",
         "Bhattacharyya bound assumes iid physically reset preparations and correct source/latch access.",
         "An internal decoder, energy budget and lived phenomenology are not derived.",
         "No claim of uniquely selected eta, real Planck constant, Standard Model or gravity."]}
    target=Path(__file__).with_name("2026_10_28_hidden_cycle_active_probe_results.json")
    target.write_text(json.dumps(out,indent=2,ensure_ascii=False))
    print("PASS 8 reachable cycle masks, 4 physical local-signature doublets, 28 conditions")
    print("SAVED",target)
if __name__=="__main__":main()
