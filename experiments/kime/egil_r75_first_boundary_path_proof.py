#!/usr/bin/env python3
"""Kime R103: INDEPENDENT all-B shortest-boundary-path proof of Egil R75.

Preserves priority: EGIL R75 (2026-11-05) discovered/tested
finite-vs-infinite ternary-XOR local record contrast.
Kime adds elementary path-counting proof for EVERY B>=1,
not merely Egil's tested B=1..25.

Rule150 on Z over GF(2), A=I+shift_left+shift_right, initial x_1=1.
Bounded A_B=P_B A P_B restricts to [-B,B]. Central probe x_0(t).

The coefficient at x0 from initial x1 is the PARITY of length-t
walks from site1 to site0 with steps in {-1,0,+1}.
The bounded model counts only walks staying in [-B,B].
Thus the difference is parity of walks that exit that interval.

Any walk starting at 1, visiting right forbidden site B+1 and then
ending at 0 has length >=(B+1-1)+(B+1-0)=2B+1.
Any walk visiting left forbidden site -B-1 needs at least
(1-(-B-1))+(0-(-B-1))=2B+3.
So no outside-excursion walk for t<=2B.
At t=2B+1 there is exactly ONE shortest forbidden path: take
B right-steps 1->B+1 and then B+1 left-steps B+1->0.
No stay steps or deviations are possible at minimal length; parity1.
Therefore center records differ at t=2B+1 for ALL B>=1.

Corollary: for every finite central observation horizon T,
choose a B with 2B>=T and the finite vs unbounded hypotheses
have identical observed local histories through T. DOES NOT mean
the same single finite hypothesis is indistinguishable forever.
This is a known finite-propagation/path-count lemma, NOT a proof
of actual nested universes or ontological infinite reality.
"""
from collections import defaultdict

def one_step(state,B=None):
    nxt=defaultdict(int)
    for j,p in state.items():
        if not p:continue
        for target in (j-1,j,j+1):
            if B is None or -B<=target<=B:
                nxt[target]^=p
    return {j:p for j,p in nxt.items() if p}

def first_central_difference(B):
    full={1:1}
    finite={1:1}
    for t in range(2*B+2):
        if full.get(0,0)!=finite.get(0,0):
            return t
        full=one_step(full)
        finite=one_step(finite,B)
    return None

def main():
    checked=0
    for B in range(1,121):
        right=(B+1-1)+(B+1-0)
        left=(1-(-B-1))+(0-(-B-1))
        assert right==2*B+1
        assert left==2*B+3
        assert right<left
        first=first_central_difference(B)
        assert first==right,(B,first,right)
        checked+=1
        if B in (1,2,3,5,10,20,25,40,80,120):
            print('terminal B=',B,
                  'first distinguishable central t=',first,
                  'shortest right excursion length=',right,
                  'shortest left excursion=',left)
    for T in range(0,500):
        B=max(1,(T+1)//2)
        assert 2*B>=T
        assert 2*B+1>T
    print('PASS',checked,'independently checked boundary path-parity models')
    print('PROOF for ALL B>=1: unique shortest forbidden right excursion'
          ' at 2B+1 steps, and none earlier.')
    print('QUANTIFIERS: forall finite T exists B(T) same so far;'
          ' NOT exists one fixed finite B same forever.')
    print('LIMIT: predefined Z labels, GF(2), local update rule,'
          ' central probe and global discrete clock are REP assumptions.')
if __name__=='__main__':main()
