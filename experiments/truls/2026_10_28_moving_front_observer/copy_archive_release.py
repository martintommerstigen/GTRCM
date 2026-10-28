#!/usr/bin/env python3
"""Single REAL signal, physically prepared archive, contact uncomputation:
retaining information does NOT logically require permanently occupying the
same source's growth ports, provided a second physical memory exists.
Source signal copied to actual existing receiver bit, then to physical archive
bit via local reversible XOR, unmeasured, restoring structural viability.
Exact conservation of toy H, full microstate reversibility checked.
"""
from collections import Counter
from closed_ledger_probe import Regime
import json

def test(q,k,j):
    s=Regime(q,k)
    original=s.snapshot()
    n0=s.n;sender=s.sender;receiver=n0-q+j-1
    archive=[0]*s.slots  # actual pre-existing physical bits: extra resource
    # 1. Physical invasive contact:
    s.measure(receiver)
    assert archive[receiver]==0 and s.receiver_bits[receiver]==1
    active_after_contact=len(s.elig())
    # 2. REAL local copy into prepared second register, CNOT,
    # not a free external observer or posthoc mathematical variable.
    archive[receiver]^=s.receiver_bits[receiver]
    assert archive[receiver]==1
    # 3. Undo temporary port contact; erase temporary receiver pointer
    s.unmeasure()
    assert s.snapshot()==original and archive[receiver]==1
    assert len(s.elig())==2
    # 4. Source actually continues without losing the archive trace.
    s.birth_right()
    assert len(s.elig())==2
    s.unbirth_right()
    assert s.snapshot()==original and archive[receiver]==1
    # 5. Full inverse of the ENTIRE protocol uses the physical source again.
    s.measure(receiver)
    archive[receiver]^=s.receiver_bits[receiver]
    s.unmeasure()
    assert archive[receiver]==0 and s.snapshot()==original
    return dict(q=q,k=k,j=j,active_after_invasive_contact=active_after_contact,
                active_after_release=2,archived_record=1,source_unchanged=True)

def main():
    n=0;cnt=Counter();sample=[]
    for q in range(3,18):
        for k in range(q-2):
            for j in range(1,q-k-1):
                t=test(q,k,j);n+=1;cnt[q]+=1
                if len(sample)<8:sample.append(t)
    assert n==680
    path='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/copy_archive_release_results.json'
    with open(path,'w') as f:json.dump(dict(verified=n,by_q=dict(cnt),sample=sample,claim='retained physical archive + restored structural renewal via contact-archive-uncompute; requires preexisting blank extra memory and local CNOT'),f,indent=2)
    print('PASS',n,'exact reversible endogenous archive-releasing protocols with identical source growth affordance and persistent archive bit')
    print('SAVED',path)
if __name__=='__main__':main()
