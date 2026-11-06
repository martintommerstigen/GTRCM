#!/usr/bin/env python3
"""Riss R10b: discover conditional conservation masks from observed differences.

INPUT: labelled BEFORE/AFTER observations in a chosen six-bit response regime.
NO INPUT: graph component labels, parity laws, semantic names, or rate law.
FINITE observed transitions can SUPPORT candidate invariants; they cannot
establish physically impossible unseen transitions. GTRCM REP/DEM, not GEN.
"""
from itertools import permutations

N = 6
check_count = 0

def check(label, ok):
    global check_count
    assert ok, f"FAIL {label}"
    check_count += 1
    print(f"{check_count:02d} PASS {label}")

def parity(x): return x.bit_count() % 2

def rank2(masks):
    basis = {}
    for original in masks:
        x=original
        while x:
            p=x.bit_length()-1
            if p not in basis:
                basis[p]=x
                break
            x ^= basis[p]
    return len(basis)

def infer_invariants(before_after, n=N):
    """Find all linear parity observables stable on actual recorded pairs."""
    changes=[a^b for a,b in before_after]
    return {w for w in range(1<<n) if all(parity(w & d)==0 for d in changes)}

def records_from_changes(changes):
    # Before/after are shown as physical instrument records within the REP.
    # The mechanism of change is NOT supplied to infer_invariants.
    return [(0,d) for d in changes]

def rename_mask(x, mapping):
    out=0
    for i,j in enumerate(mapping):
        if x & (1<<i): out |= 1<<j
    return out

def main():
    earlier=[(1<<0)|(1<<1),(1<<1)|(1<<2),(1<<3)|(1<<4),(1<<4)|(1<<5)]
    bridge=(1<<2)|(1<<3)
    single=1<<0
    old=records_from_changes(earlier)
    extended=old+records_from_changes([bridge])
    broken=extended+records_from_changes([single])
    inv0=infer_invariants(old)
    inv1=infer_invariants(extended)
    inv2=infer_invariants(broken)
    A=0b000111;B=0b111000;ALL=0b111111

    check('B01 source observations consist of four changes',len(old)==4)
    check('B02 before graph-free inference gives four invariants',inv0=={0,A,B,ALL})
    check('B03 observed difference rank=4',rank2(earlier)==4)
    check('B04 inferred nontrivial invariant dimension is 2',len(inv0)==1<<(N-rank2(earlier)))
    check('B05 first local mask conserved on each recorded event',all(parity(A & d)==0 for d in earlier))
    check('B06 second local mask conserved on each recorded event',all(parity(B & d)==0 for d in earlier))
    check('B07 total mask conserved on each recorded event',all(parity(ALL & d)==0 for d in earlier))
    check('B08 holdout bridge falsifies first local invariant',parity(A & bridge)==1)
    check('B09 holdout bridge falsifies second local invariant',parity(B & bridge)==1)
    check('B10 holdout bridge leaves total invariant',parity(ALL & bridge)==0)
    check('B11 adding holdout changes difference rank to 5',rank2(earlier+[bridge])==5)
    check('B12 after empirical correction only total survives',inv1=={0,ALL})
    check('B13 single-site intervention breaks remaining nontrivial invariant',parity(ALL & single)==1)
    check('B14 after single-site observation no nontrivial mask survives',inv2=={0})
    check('B15 repeated same source changes do not add rank',rank2(earlier*4)==4 and infer_invariants(old*4)==inv0)
    # Covariance under mere renaming: it is not a new physical contact.
    perm=(3,4,5,0,1,2)
    renamed=[(rename_mask(a,perm),rename_mask(b,perm)) for a,b in old]
    expected={rename_mask(w,perm) for w in inv0}
    check('B16 coordinate renaming retains invariant structure',infer_invariants(renamed)==expected)

    print('RISS R10b PASS',check_count,'of 16 model checks.')
    print('OBSERVE-ONLY:',len(inv0),'invariants',sorted(inv0))
    print('BRIDGE-HOLDOUT:',len(inv1),'invariants',sorted(inv1))
    print('SINGLE-FLIP-HOLDOUT:',len(inv2),'invariants',sorted(inv2))
    print('NEG: inferences from a finite event log are hypotheses, not exact physical prohibitions.')

if __name__=='__main__': main()