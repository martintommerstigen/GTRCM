import sys
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
sys.path.insert(0,str(Path('../reciprocal-translation/originals').resolve()))
from hex_embodied_instrument_chain_10bit_exact import forward,inverse,conserved
states=list(product(range(64),(0,1),(0,1),(0,1),(0,1)))
rows=[]
for s0 in states:
    s=s0;b=0
    # environment reference t is created by XOR on a blank bit from s0
    t=s[0]&1
    for k in range(1,13):
        s=forward(*s)
        if k in (1,3,7,9):b^=s[4]
    assert conserved(s0[0])==conserved(s[0])
    rows.append((t,b))
    for k in reversed(range(1,13)):
        if k in (1,3,7,9):b^=s[4]
        s=inverse(*s)
    assert s==s0 and b==0
N=len(rows)
bad=[i for i,(t,b) in enumerate(rows) if t!=b]
good=[i for i,(t,b) in enumerate(rows) if t==b]
assert len(bad)==32 and len(good)==992
sets={'matched':set(),'corrupt_error_cases':set(bad),'corrupt_correct_cases':set(good[:len(bad)])}
def kernel(r,m,mode):
    outcomes=Counter()
    for i,(t,b) in enumerate(rows):
        a=b^m
        failure=a^t^r
        if mode=='frozen': new=m
        elif mode=='random':
            outcomes[(m,1-failure)]+=1
            outcomes[(m^1,1-failure)]+=1
            continue
        else: new=m^failure^(i in sets[mode])
        outcomes[(new,1-failure)]+=1
    denom=N*(2 if mode=='random' else 1)
    return {k:F(v,denom) for k,v in outcomes.items()}
for r,m in product(range(2),repeat=2):
    for mode in sets:
        k=kernel(r,m,mode)
        assert sum(k.values())==1
        hit=sum(v for (mp,s),v in k.items() if mp==r)
        expect={'matched':F(31,32),'corrupt_error_cases':F(1),'corrupt_correct_cases':F(15,16)}[mode]
        assert hit==expect,(r,m,mode,hit)
        print('r',r,'m',m,mode,'P learned orientation correct',hit)
def run(mode,regimes,initial=0):
    p=[F(1-initial),F(initial)];out=[]
    for r in regimes:
        q=[F(0),F(0)];reward=F(0)
        for m in range(2):
            for (mp,s),pr in kernel(r,m,mode).items():
                q[mp]+=p[m]*pr
                reward+=p[m]*pr*s
        out.append({'task':r,'p_correct_orientation_before':str(p[r]),'expected_success':str(reward),'p_correct_orientation_after':str(q[r])})
        p=q
    return out
res={mode:run(mode,[0]*6+[1]*6) for mode in ['matched','frozen','random','corrupt_error_cases','corrupt_correct_cases']}
assert res['matched'][1]['expected_success']=='481/512'
assert res['matched'][6]['expected_success']=='31/512'
assert res['matched'][7]['expected_success']=='481/512'
assert res['frozen'][6]['expected_success']=='1/32'
for m,v in res.items():
    print(m,'expected success per trial:',[x['expected_success'] for x in v])
    print('mean pre/post',*[str(sum(F(x['expected_success']) for x in seg)/6) for seg in [v[:6],v[6:]]])
json.dump(res,open('adapt-results.json','w'),indent=2)
print('PASS exact adaptation and causal feedback controls')
