#!/usr/bin/env python3
"""Kaja, 18.10.2026. Chosen abstract HMM, NOT a model fitted to humans.
Python standard library; run to reproduce exact model-selection numbers.
"""
from fractions import Fraction as F
from itertools import product

NOISE=F(1,5)
SW={'stable':F(1,20),'volatile':F(2,5),'out_of_family':F(1)}

def forward(history, regime):
    f=SW[regime]
    state=[F(1,2),F(1,2)]
    for i,y in enumerate(history):
        if i:
            state=[state[s]*(1-f)+state[1-s]*f for s in (0,1)]
        state=[state[s]*(1-NOISE if y==s else NOISE) for s in (0,1)]
    return state

def evidence(h,r):
    return sum(forward(h,r))

def predict(h,r):
    if not h:return F(1,2)
    state=forward(h,r)
    f=SW[r]
    hidden_one=(state[1]*(1-f)+state[0]*f)/sum(state)
    return hidden_one*(1-NOISE)+(1-hidden_one)*NOISE

def mix(h):
    a=evidence(h,'stable'); b=evidence(h,'volatile')
    return (a*predict(h,'stable')+b*predict(h,'volatile'))/(a+b)

def risk(predictor,regime):
    total=F(0)
    for h in product((0,1),repeat=8):
        p=predictor(h); actual=predict(h,regime)
        total+=evidence(h,regime)*(actual*(1-p)**2+(1-actual)*p**2)
    return total

def main():
    for r in ('stable','volatile'):
        for n in range(6):
            for h in product((0,1),repeat=n):
                exact=F(0)
                for latent in product((0,1),repeat=n):
                    chance=F(1,2) if n else F(1)
                    for t,z in enumerate(latent):
                        if t: chance*=1-SW[r] if z==latent[t-1] else SW[r]
                        chance*=1-NOISE if h[t]==z else NOISE
                    exact+=chance
                assert exact==evidence(h,r)
    for h in product((0,1),repeat=7):
        a=evidence(h,'stable'); b=evidence(h,'volatile')
        assert mix(h)==(a*predict(h,'stable')+b*predict(h,'volatile'))/(a+b)
    predictors={'stable':lambda h:predict(h,'stable'),
                'volatile':lambda h:predict(h,'volatile'),
                'mixture':mix, 'uninformed':lambda h:F(1,2)}
    table={r:{k:risk(p,r) for k,p in predictors.items()}
           for r in ('stable','volatile','out_of_family')}
    assert sum(table[r]['mixture'] for r in ('stable','volatile')) < min(
        sum(table[r]['stable'] for r in ('stable','volatile')),
        sum(table[r]['volatile'] for r in ('stable','volatile')))
    assert table['out_of_family']['mixture']>table['out_of_family']['uninformed']
    for h in ((0,)*8,(0,1)*4):
        v=evidence(h,'volatile'); s=evidence(h,'stable')
        print('History',''.join(map(str,h)),'P(volatile)',round(float(v/(v+s)),8))
    for r,values in table.items():
        print(r, {k:round(float(v),8) for k,v in values.items()})
    print('All exact tests PASS')
if __name__=='__main__':main()
