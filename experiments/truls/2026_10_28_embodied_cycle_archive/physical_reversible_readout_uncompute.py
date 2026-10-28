#!/usr/bin/env python3
"""Actual physical source+observer+clock+finite-bath reversible readout protocol:
Prepare physical tape and blank two-bit winner register (w=0).
Fully reversible microdynamics writes current event registers on tape.
Finite LOCAL gate series over co-located tape reversibly XORs first nonzero
record into the actual existing winner register w.
Uncompute ALL source+clock+actual bath+intermediate event registers by
physically reversing the entire history; w stays changed.
The whole protocol is BIJECTIVE; inverse repeats it and undoes w.
No external first-passage oracle, no residual ontic history needed.
Local gate preparation, tape co-location, fresh entropy and cost are REP.
"""
from pathlib import Path
from collections import Counter
from fractions import Fraction
import json,random,math
import sympy as sp
from deterministic_reversible_bath_lift import construct,microstep,reverse_microstep
from reciprocal_observer_holonomy_law_family import All,Ix,E

def physical_readout(log,w):
    # Finite set of reversible control-XOR gates. No in-model oracle:
    # each gate touches physical prepared tape and w, leaves tape unchanged.
    for t in range(len(log)):
        if log[t] and all(r==0 for r in log[:t]):
            w^=log[t]
    assert 0<=w<=3
    return w

def protocol(init,tape,F,w=0):
    L=len(tape)
    state=(init,0,tape.copy(),[0]*L)
    start=(init,0,tape.copy(),[0]*L)
    for j in range(L):state=microstep(state,F)
    # Write a physical, current register, NOT a mathematical flag.
    w=physical_readout(state[3],w)
    for j in range(L):state=reverse_microstep(state,F)
    assert state==start,('physical uncomputation failed',init,tape)
    return w

def main():
    data=json.loads(Path(__file__).with_name('deterministic_reversible_bath_lift_results.json').read_text())
    rng=random.Random(281026)
    root=Ix[(0,0,0)]
    tri=sum(1<<j for j,(u,v) in enumerate(E) if u!=0 and v!=0)
    initials=[('blank',root),('triangle',Ix[(0,tri,0)])]
    out=[]
    for eps in [-sp.Rational(1,10),sp.Rational(0),sp.Rational(1,10)]:
        Q,F,degree=construct(eps)
        for name,init in initials:
            L=8;N=30000;cnt=Counter()
            for _ in range(N):
                tape=[rng.randrange(300) for k in range(L)]
                observed=protocol(init,tape,F,0)
                # After the physically possible protocol the actual source,
                # memory and bath all are restored; ONLY w has changed.
                assert protocol(init,tape,F,observed)==0
                cnt[observed]+=1
            pred=next(z for z in data[str(eps)]['internal_tape_tests'] if
                z['initial']==('hidden_triangle' if name=='triangle' else 'blank')
                and z['length']==L)
            pm=[float(Fraction(pred[k])) for k in ('exact_not_recorded','exact_target_first','exact_clock_first')]
            for k in range(3):
                sd=math.sqrt(pm[k]*(1-pm[k])/N)
                assert abs(cnt[k]/N-pm[k])<6*sd+1/N,(eps,name,k,cnt[k]/N,pm[k])
            row={'eps':str(eps),'initial':name,'N_physical_prepared_tapes':N,
                 'exact_physically_archived_winner_probs':pm,
                 'actual_archived_winner_counts':{str(k):cnt[k] for k in range(3)},
                 'whole_process_bijective_and_invertible':True,
                 'post_readout_source_bath_clock_all_restored':True,
                 'physical_two_bit_witness_register_retains_result':True}
            out.append(row);print('PASS reversible physical witness',row,flush=True)
    path=Path(__file__).with_name('physical_reversible_readout_uncompute_results.json')
    path.write_text(json.dumps(out,indent=2))
    print('PASS',sum(r['N_physical_prepared_tapes'] for r in out),
          'internal witness AND source+microscopic-bath exact round-trip tests; SAVED',path)
if __name__=='__main__':main()
