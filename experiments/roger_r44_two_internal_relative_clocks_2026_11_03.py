#!/usr/bin/env python3
"""Roger R44 — clocks are physical observers, not a universal time axis.

Take SAME autonomous R42 world W=(source 2048, observer bit 2,
phase clock A mod4), add a second internal reference register B mod3.
Its reversible update depends only on physical events:
 - free B: B'=(B+1) mod3;
 - responsive B: B'=(B+q(source_after)) mod3, where
   q is an already LIVE physically locally readable relation (0,3).
Both versions are bijections on ALL 49,152 full states, because the
source+observer+phase R42 update is itself invertible and B can be
recovered knowing the new source.

The two clocks can correlate differently with the SAME underlying four
R42 transitions. With responsive B, B's accumulated phase after four
A contacts depends on the actual physical evolution and need not be
the same for all possible source histories; even if A registers the
same phase return. That is physical relational timing, not a universal
galactic 'year' or a proof of GR proper time.

NEG: a physical B clock with NO coupling provides no source state
information when given just B; simply adding another counter creates
no physically meaningful new observation. A reactive B sensor can
extract an event-dependent trace but requires an actual causal channel.
"""
from collections import Counter,defaultdict
import json
import roger_r42_endogenous_phase_clock_2026_11_03 as r42
import roger_r39_observer_as_physical_actor_2026_11_03 as r39

A_COUNT=r42.N
B_COUNT=3
N=A_COUNT*B_COUNT
def pack(a,b):assert 0<=a<A_COUNT and 0<=b<B_COUNT;return a+A_COUNT*b
def unpack(u):assert 0<=u<N;return u%A_COUNT,u//A_COUNT
def physical_q_after(a):
    s,r,phase=r42.unpack(a)
    return r39.local_shared_edge(s)
def step(u,mode):
    a,b=unpack(u)
    na=r42.step(a)
    increment=1 if mode=="free_clock" else physical_q_after(na)
    return pack(na,(b+increment)%B_COUNT)
def inverse(u,mode):
    a,b=unpack(u)
    increment=1 if mode=="free_clock" else physical_q_after(a)
    pa=r42.inverse(a)
    return pack(pa,(b-increment)%B_COUNT)
def run(u,mode,n=4):
    for _ in range(n):u=step(u,mode)
    return u

def main():
    checked=0
    for mode in ("free_clock","responsive_clock"):
        image=bytearray(N)
        for u in range(N):
            out=step(u,mode)
            assert inverse(out,mode)==u
            assert step(inverse(u,mode),mode)==u
            assert not image[out]
            image[out]=1
            checked+=2
        assert all(image)

    # Compare same source-observer worlds and initial phase0, B0.
    freehist=Counter();responsivehist=Counter()
    correlate=defaultdict(Counter)
    for s in range(r39.WORLD):
        a=r42.pack(s,0,0)
        x=run(pack(a,0),"free_clock",4)
        y=run(pack(a,0),"responsive_clock",4)
        a1,b_free=unpack(x);a2,b_resp=unpack(y)
        assert a1==a2
        source_after,observer,phase=r42.unpack(a1)
        assert phase==0
        freehist[b_free]+=1
        responsivehist[b_resp]+=1
        correlate[observer][b_resp]+=1
    assert freehist=={1:r39.WORLD}
    assert sum(responsivehist.values())==r39.WORLD
    assert len(responsivehist)>1

    # In an uncoupled clock there is no correlation with any source
    # hidden mediator at fixed initial phase and B=0.
    # A responsive clock may carry trace of histories.
    states_by_a_outcome=defaultdict(set)
    for s in range(r39.WORLD):
        a=r42.pack(s,0,0)
        out=run(pack(a,0),"responsive_clock",4)
        (_,bit)=unpack(out)
        states_by_a_outcome[r39.local_shared_edge(s)].add(bit)
    assert len({x for xs in states_by_a_outcome.values() for x in xs})>1

    # Hidden mediator pair R39:
    original_A=r42.pack(0,0,0)
    original_B=r42.pack(1<<r39.V,0,0)
    # Reconstruct both source/observer/clock pairs explicitly, with no
    # ambiguous unpacking or unverified intermediate register claims.
    pairs={}
    for kind in ("free_clock","responsive_clock"):
        entry=[]
        for s in (0,1<<r39.V):
            state=pack(r42.pack(s,0,0),0)
            end=run(state,kind,4)
            a,b=unpack(end)
            ss,rr,cc=r42.unpack(a)
            entry.append({"source":ss,"observer":rr,"phase_A":cc,"phase_B":b})
        pairs[kind]=entry

    result={
       "status":"REP/DER/DEM/NEG: internal reference clocks with physical coupling",
       "full_physical_world_states":N,
       "full_world_inverse_and_surjectivity_checks":checked,
       "clock_A_states":4,"clock_B_states":3,
       "after_four_reference_A_events_clock_B_uncoupled":dict(freehist),
       "after_four_reference_A_events_clock_B_physically_responsive":dict(sorted(responsivehist.items())),
       "responsive_B_conditioned_on_embedded_observer_register":{
           str(k):dict(sorted(v.items())) for k,v in correlate.items()
       },
       "R39_hidden_mediator_pair":pairs,
       "full_source_same_in_both_clock_variants":True,
       "derived_statement":"For responsive B, phase_B(4) = sum_{j=1}^4 q(source_j) (mod3), while phase_A(4)=phase_A(0). It is a physically accessible relative-event trace within an ASSUMED contact law.",
       "negative_boundaries":[
          "The combined R42 step remains an investigator-chosen GLOBAL operator",
          "The responsive B clock is a selected local sensor; no physical power cost, no independent galactic clock or GR redshift derived",
          "The uncoupled three-phase counter is not causal evidence about the source",
          "True relativity theory requires a much stronger dynamical metric/covariance structure"
       ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R44 TWO PHYSICAL CLOCKS AND RELATIVE EVENT PHASE PASS")

if __name__=="__main__":main()
