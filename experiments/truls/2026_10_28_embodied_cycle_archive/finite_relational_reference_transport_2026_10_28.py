#!/usr/bin/env python3
"""Reversible source+physical meter contact, finite reference relay.
Conditional REP/DER, not GTRCM-GEN or a quantum discovery.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import log, ceil
from pathlib import Path
import json
def contact(r,b1,b2,w):
    nr=r^(b1&b2)
    return (nr,b1,b2,w^nr)
def inverse(nr,b1,b2,nw):
    return (nr^(b1&b2),b1,b2,nw^nr)
def route(r,tape):
    out=[]
    for a,b,w in tape:
        r,a,b,w=contact(r,a,b,w)
        out.append((a,b,w))
    return r,tuple(out)
def unroute(r,tape):
    out=[]
    for a,b,w in reversed(tape):
        r,a,b,w=inverse(r,a,b,w)
        out.append((a,b,w))
    return r,tuple(reversed(out))
for r,a,b,w in product((0,1),repeat=4):
    assert inverse(*contact(r,a,b,w))==(r,a,b,w)
print('PASS all 16 two-participant joint event inverses',flush=True)
for d in range(1,5):
    n=0
    for bits in product((0,1),repeat=1+3*d):
        r=bits[0]
        tape=tuple(tuple(bits[1+3*i:4+3*i]) for i in range(d))
        assert unroute(*route(r,tape))==(r,tape)
        n+=1
    print('PASS full reversible physical reference chain depth',d,'full states',n,flush=True)
def compare_distributions(q,d):
    z=(1-2*q)**d
    same=(1+z)/2
    a={};b={}
    for v,t in product((0,1),repeat=2):
        a[v,t]=(same if v==t else 1-same)/2
        b[v,t]=(1-same if v==t else same)/2
    total=sum(abs(a[k]-b[k]) for k in a)/2
    assert total==abs(z)
    assert sum(a.values())==sum(b.values())==1
    return total,a,b
results=[]
for d in range(1,21):
    tv,pa,pb=compare_distributions(F(1,4),d)
    assert tv==F(1,2**d)
    nmin=ceil(log(.19)/log(1-float(tv*tv))) if d<=12 else ceil(log(.19)/__import__('math').log1p(-float(tv*tv)))
    results.append({'contacts':d,'TV':str(tv),'optimal_single_trial_Bayes_error':str((1-tv)/2),'necessary_fresh_independent_trials_for_error_le_5percent':nmin})
    print('PASS depth',d,'TV',tv,'necessary independent preps',nmin,flush=True)
for k in range(1,21):
    q=F(k,40)
    for d in range(1,21):
        tv,a,b=compare_distributions(q,d)
        assert tv==abs(F(1)-2*q)**d
print('PASS 400 independent rational preparation and route-depth predictions',flush=True)
for d in range(1,9):
    totals={}
    for context in (0,1):
        hist=Counter()
        for controls in product(range(4),repeat=d):
            noise=0
            for v in controls:
                noise^=int(v==3)
            for r in (0,1):
                y=r^context
                rd=r^noise
                hist[y,rd]+=1
        den=2*4**d
        totals[context]={k:F(v,den) for k,v in hist.items()}
        assert all(v>=0 for v in hist.values())
    _,a,b=compare_distributions(F(1,4),d)
    assert totals[0]==a and totals[1]==b, (d,totals)
    print('PASS exhaustive prepared fine bath parity histories depth',d,'tapes',2*4**d,flush=True)
summary={
 'status':'REP/DER/DEM/NEG, not actual physics GEN',
 'physical_participants':'r carrier + meter bits b1,b2,w at each contact, and physically prepared outcome y',
 'prep':'r uniform; control bath b1,b2 uniform, w=0; q=1/4',
 'source_meter_full_bijection':'(r,b1,b2,w)->(r XOR (b1 AND b2),b1,b2,w XOR r_new)',
 'finite_transport':'already given physical d-contact chain; actual spatial and energy cost not derived',
 '20_contact_widths':results,
 'twenty_q_preparations':20,
 'rational_predictions':400,
 'full_world_inverses':sum(2**(1+3*d) for d in range(1,5)),
 'exhaustive_prepared_tapes':sum(2*4**d for d in range(1,9)),
 'new_necessary_holdout':'physical calibrated source-reference register retained and delivered with independently refreshed actual bath'
}
f=Path(__file__).with_suffix('.json')
f.write_text(json.dumps(summary,indent=2)+'\n')
print('PASS final result',f,flush=True)
