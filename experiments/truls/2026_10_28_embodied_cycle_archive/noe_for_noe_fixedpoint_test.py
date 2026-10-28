#!/usr/bin/env python3
from collections import Counter
import json
from pathlib import Path
def fixedpoints(n,relmask):
    full=(1<<n)-1
    def T(S):
        out=0
        for i in range(n):
            for j in range(n):
                if ((relmask>>(i*n+j))&1) and ((S>>j)&1):
                    out |= 1<<i
                    break
        return out
    return [S for S in range(1<<n) if S==T(S)]
out={}
for n in [1,2,3,4]:
    cnt=Counter()
    maxfp=0; manyexample=None
    for relation in range(1<<(n*n)):
        f=fixedpoints(n,relation)
        cnt[len(f)]+=1
        maxfp=max(maxfp,len(f))
        if len(f)>=4 and manyexample is None:
            manyexample={"relation_mask":relation,"fixedpoints":f}
        assert 0 in f
    out[str(n)]={"relations_checked":1<<(n*n),"fp_multiplicity_histogram":dict(cnt),"max_fixedpoints":maxfp,"first_4fp_example":manyexample}
    print("PASS n",n,"relation worlds",1<<(n*n),"fixedpoint multiplicities",dict(cnt),flush=True)
# Two-node mutual contact has empty/nonempty distinct self-consistent individuation.
assert fixedpoints(2,(1<<(0*2+1))|(1<<(1*2+0)))==[0,3]
# 4-node two independent mutual pairs: empty, each pair and both all consistent.
two_pairs=(1<<(0*4+1))|(1<<(1*4+0))|(1<<(2*4+3))|(1<<(3*4+2))
assert fixedpoints(4,two_pairs)==[0,3,12,15]
out["nonunique_example"]={"relation_mask":two_pairs,"fixedpoints":[0,3,12,15]}
path=Path(__file__).with_suffix(".json")
path.write_text(json.dumps(out,indent=2))
print("PASS: relational recursive definitional equation alone never selects a unique nonempty something",path)
