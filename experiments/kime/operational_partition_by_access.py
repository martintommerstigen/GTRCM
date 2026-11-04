#!/usr/bin/env python3
"""Kime R28: intervention-conditioned response equivalence is not a fixed
ontic hierarchy. Coarsest stable partitions by exact CTMC bisimulation.

Same six represented configurations and a selected initial sensor 'macro'.
Changing which physical probes can be applied refines individuation WITHOUT
necessitating newly created underlying states.
ALL discrete states, clocks, interfaces, rates are representation choices.
"""
from fractions import Fraction as F
from itertools import product

def idx(m,p):return 3*m+p

def generator(a,b,e,phase_gate=None):
    Q=[[F(0) for _ in range(6)] for _ in range(6)]
    for m,p in product(range(2),range(3)):
        i=idx(m,p)
        opts=((idx(m,(p+1)%3),a),
              (idx(m,(p-1)%3),b),
              (idx(1-m,p),e+(F(1) if p==phase_gate else F(0))))
        for j,r in opts:Q[i][j]+=r
        Q[i][i]=-sum(r for _,r in opts)
    return Q

def canonical(blocks):
    return tuple(sorted(tuple(sorted(block)) for block in blocks))

def refine(initial,generators):
    blocks=canonical(initial)
    rounds=0
    while True:
        new=[]
        for block in blocks:
            signatures={}
            for i in block:
                signature=tuple(
                    tuple(sum(Q[i][j] for j in other) for other in blocks)
                    for Q in generators)
                signatures.setdefault(signature,[]).append(i)
            new.extend(signatures.values())
        nxt=canonical(new)
        if nxt==blocks: return blocks,rounds
        assert len(nxt)>len(blocks)
        blocks=nxt
        rounds+=1

def main():
    initial=(tuple(range(0,3)),tuple(range(3,6)))
    for a,b,expected_one in ((F(4),F(1),6),(F(5,2),F(5,2),4)):
        base=generator(a,b,F(1,2),None)
        gate0=generator(a,b,F(1,2),0)
        gates=[generator(a,b,F(1,2),p) for p in range(3)]
        blind,_=refine(initial,[base])
        one,rounds=refine(initial,[base,gate0])
        all_gates,_=refine(initial,[base,*gates])
        assert len(blind)==2
        assert len(one)==expected_one,(a,b,one)
        assert len(all_gates)==6
        print('rates',str(a),str(b),'blind=',len(blind),
              'gate0=',len(one),'3 gates=',len(all_gates),'refinement_rounds=',rounds)
        print('one-gate final partition=',one)

    # Static labels are insufficient: equivalent only under tested access.
    # The partition is a consequence of both the candidate dynamics and Q,
    # NOT a declaration that observer-created distinctions generate matter.
    print('PASS exact stable partition refinement, across biased and unbiased phase currents.')
    print('NEG: two-state macro remains a physically valid exact law only in its tested probe regime.')
    print('NEI: instrument cannot be called accessible from a symbol; requires actual physical coupling.')
if __name__=='__main__':main()
