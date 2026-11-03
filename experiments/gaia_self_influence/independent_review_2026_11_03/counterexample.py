#!/usr/bin/env python3
"""Independent GTRCM PR #12 counterexample, 2026-11-03.
No dependency on original author code; finite exhaustive comparison.
"""
TRAIN=(0,1,2,4,8,15)
AUDIT=(3,5,6,7)
HOLDOUT=(9,10,11,12,13,14)
def truth(x): return x.bit_count()%2
def altered(x): return truth(x) ^ int(x in HOLDOUT)
def test():
    assert set(TRAIN).isdisjoint(AUDIT) and set(AUDIT).isdisjoint(HOLDOUT)
    assert set(TRAIN).isdisjoint(HOLDOUT)
    evidence=tuple((x,truth(x)) for x in TRAIN)
    local_check=all(altered(x)==y for x,y in evidence)
    oracle_check=all(altered(x)==truth(x) for x in AUDIT)
    accepted=local_check and oracle_check
    score=sum(altered(x)==truth(x) for x in HOLDOUT)
    assert local_check and oracle_check and accepted
    assert score==0
    print(f"PASS counterexample: train={len(TRAIN)}/{len(TRAIN)} audit={len(AUDIT)}/{len(AUDIT)} "
          f"accepted={accepted} holdout={score}/{len(HOLDOUT)}")
    print("FAIL stronger claim: finite audit + truthful training cannot certify out-of-sample rule.")
if __name__=="__main__": test()
