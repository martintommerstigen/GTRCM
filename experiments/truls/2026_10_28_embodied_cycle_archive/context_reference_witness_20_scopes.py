#!/usr/bin/env python3
from fractions import Fraction as Q
from pathlib import Path
import json
def probe(n,i,r):
    # all apparatus registers are physically prepared zero before one contact
    m=[0]*n
    j=(i+1)%n
    m[i]=r
    m[j]=1^r
    return tuple(m)
out=[]
for n in range(3,23):
    for i in range(n):
        a={}
        b={}
        for r in (0,1):
            mA=probe(n,i,r)[i]
            mB=probe(n,(i-1)%n,r)[i]
            a[(r,mA)]=Q(1,2)
            b[(r,mB)]=Q(1,2)
        tvJoint=sum(abs(a.get(z,0)-b.get(z,0)) for z in set(a)|set(b))/2
        margA={v:sum(p for (r,m),p in a.items() if m==v) for v in (0,1)}
        margB={v:sum(p for (r,m),p in b.items() if m==v) for v in (0,1)}
        tvLocal=sum(abs(margA[v]-margB[v]) for v in (0,1))/2
        assert tvLocal==0 and tvJoint==1
    out.append({'n':n,'tested_context_pairs':n,'marginal_TV':'0','prepared_reference_joint_TV':'1'})
    print('PASS n',n,'physical-reference reveal across',n,'meter context comparisons',flush=True)
assert len(out)==20
res={'models':out,'pairs_checked':sum(x['tested_context_pairs'] for x in out),
     'physical_reference':'meter-preparation record of source r, requiring a real preparation/gate',
     'conclusion':'equal coarse local marginals do not imply equality after a physically realizable additional reference probe',
     'warning':'not a proof of quantum contextuality or Born; tests assume actual accessible calibration reference'}
Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2)+'\n')
print('PASS',res['pairs_checked'],'new calibrated contexts; report outputs are not operationally identical',flush=True)
