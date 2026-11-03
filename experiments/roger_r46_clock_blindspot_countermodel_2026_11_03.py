#!/usr/bin/env python3
"""Roger R46 — actual backreaction can remain invisible to internal clocks.

Compare TWO fully reversible, explicitly different physical laws over exactly
the same 49,152 full states from R45:
  U0 = source updates R42; local Z3 witness B reads source but DOES NOT affect it;
  U1 = same updates with B's physical register controlling local H3 backreaction.

Both laws include the same actually dynamic source, an embedded 1-bit
observer and two internal registers. Their current states are identical.
Investigate whether the chosen physical instruments can detect which law
is operative during the next four events; distinguish:
  source state changed (actual physical counterfactual influence),
  local clock and observer histories changed (operative individuation),
  same response traces despite distinct hidden source (blind spot).

The four-event horizons are selected REP. Physical probes and scheduling
were chosen by us; no claim of deriving actual nature or consciousness.
"""
from collections import Counter,defaultdict
import json
import roger_r39_observer_as_physical_actor_2026_11_03 as r39
import roger_r42_endogenous_phase_clock_2026_11_03 as r42
import roger_r45_two_way_counter_backreaction_2026_11_03 as r45

TOTAL=r45.TOTAL
HORIZON=4
FUTURE=16

def read(u,kind):
    a,b=r45.split(u)
    s,r,c=r42.unpack(a)
    if kind=="two_clocks_and_observer":
        return c,b,r
    if kind=="plus_local_node0":
        return c,b,r,s&1
    if kind=="plus_local_relational_edge03":
        return c,b,r,r39.local_shared_edge(s)
    if kind=="plus_one_local_mediator":
        return c,b,r,(s>>(r39.V+3))&1
    if kind=="plus_source_topology":
        return c,b,r,r39.topology(s)
    if kind=="full_source":
        return s,c,b,r
    raise ValueError(kind)

KINDS=("two_clocks_and_observer","plus_local_node0",
       "plus_local_relational_edge03","plus_one_local_mediator",
       "plus_source_topology","full_source")
def phys_source(u):
    return r42.unpack(r45.split(u)[0])[0]

def main():
    stats={name:Counter() for name in KINDS}
    witnesses={}
    earliest_divergence_by_sensor={name:Counter() for name in KINDS}
    for seed in range(TOTAL):
        baseline=seed;feedback=seed
        same={kind:True for kind in KINDS}
        possible=[]
        first_different={name:None for name in KINDS}
        # Both laws begin with exactly the same physical world.
        assert all(read(baseline,name)==read(feedback,name) for name in KINDS)
        for t in range(1,FUTURE+1):
            baseline=r45.step(baseline,False)
            feedback=r45.step(feedback,True)
            different_source=phys_source(baseline)!=phys_source(feedback)
            for name in KINDS:
                same_now=read(baseline,name)==read(feedback,name)
                if not same_now and first_different[name] is None:
                    first_different[name]=t
                same[name]&=same_now
            if t==HORIZON:
                for name in KINDS:
                    if different_source:stats[name]["different_source_at_4"]+=1
                    if same[name]:stats[name]["same_full_response_trace_0_through_4"]+=1
                    if different_source and same[name]:
                        stats[name]["invisible_actual_backreaction_through_4"]+=1
                        if name not in witnesses:
                            witnesses[name]={
                              "initial_full_state":seed,
                              "world0_readonly_source_at_4":phys_source(baseline),
                              "world1_feedback_source_at_4":phys_source(feedback),
                              "world0_observed_at_4":read(baseline,name),
                              "world1_observed_at_4":read(feedback,name),
                            }
                invisible_at4={
                    name:different_source and same[name]
                    for name in KINDS
                }
        for name in KINDS:
            t=first_different[name]
            earliest_divergence_by_sensor[name][
               "never_by_16" if t is None else str(t)] +=1
            if invisible_at4[name] and t is not None and t>HORIZON:
                stats[name]["first_detected_after_4_through_16"]+=1
                if "first_delayed_detection" not in witnesses.get(name,{}):
                    witnesses[name]["first_delayed_detection"]=t
            if invisible_at4[name] and t is None:
                stats[name]["still_invisible_after_16"]+=1

    assert stats["full_source"]["invisible_actual_backreaction_through_4"]==0
    assert stats["two_clocks_and_observer"]["invisible_actual_backreaction_through_4"]>0
    assert stats["plus_local_node0"]["invisible_actual_backreaction_through_4"]>0
    # A richer physical probe can identify extra consequences that a
    # restricted clock+observer did not represent.
    assert (stats["plus_one_local_mediator"]["invisible_actual_backreaction_through_4"]
            <= stats["two_clocks_and_observer"]["invisible_actual_backreaction_through_4"])
    assert stats["two_clocks_and_observer"]["different_source_at_4"]>0

    result={
      "status":"REP/DER/DEM/NEG; bounded access no-go, NOT natural law selection",
      "two_selected_reversible_laws":"source-only responsive B (R44) versus B-backreacting live H3 (R45)",
      "whole_physical_world_states_tested":TOTAL,
      "events_per_world_compared":FUTURE,
      "total_matched_counterfactual_step_pairs":TOTAL*FUTURE,
      "all_observer_inputs_physically_inside_world":True,
      "sensor_audits":{k:dict(v) for k,v in stats.items()},
      "first_distinguishing_contact_histograms":{k:dict(sorted(v.items())) for k,v in earliest_divergence_by_sensor.items()},
      "concrete_hidden_physical_effect_witnesses":witnesses,
      "conclusion":"A physically different causal law can change the source yet leave a selected internal pair of clock and observer histories identical for several contacts. Calling a larger organization a 'detector' requires a real relevant receptive coupling, not merely size or physical inclusion.",
      "limits":[
         "Both counterfactual laws and their common source state space are analyst-selected toy physics",
         "Physical clock registers are not time standards and require concrete couplings",
         "No unmeasured human or galactic observer is inferred; no quantum/GR generated",
         "This repeats the known general observability principle but provides an exact R42/R45 countermodel with physically embedded clocks"
      ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R46 PHYSICAL INFLUENCE WITHOUT RECORDED CLOCK RESPONSE PASS")

if __name__=="__main__":main()
