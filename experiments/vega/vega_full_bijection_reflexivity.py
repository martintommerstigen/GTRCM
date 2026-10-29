#!/usr/bin/env python3
"""Independent exhaustive 4!=24 non-linear-inclusive map audit.
Source x and current representation register r are selected REP roles.
No claim of universal physical law, phenomenal experience or general GEN.
"""
from itertools import product, permutations

S = tuple(product((0,1), repeat=2))
B = (0,1)

def F(s):
    x,r=s
    return (x^r,x)

def G(s):
    x,r=s
    return (x,x^r)

all_bijections=tuple(dict(zip(S, perm)) for perm in permutations(S))
assert len(all_bijections)==24
first_read=[T for T in all_bijections
            if all(T[(x,0)] == (x,x) for x in B)]
assert len(first_read)==2
assert {tuple(T[s] for s in S) for T in first_read} == {
    tuple(F(s) for s in S), tuple(G(s) for s in S)}

# Test physically counterfactual sensitivity, with the same full event under
# alternate currently prepared register contents; no pre-event oracle.
def r_changes_source(T):
    return any(T[(x,0)][0] != T[(x,1)][0] for x in B)

def x_changes_r(T):
    return any(T[(0,r)][1] != T[(1,r)][1] for r in B)

assert all(x_changes_r(T) for T in first_read)
mutual=[T for T in first_read if r_changes_source(T) and x_changes_r(T)]
assert len(mutual)==1
assert all(mutual[0][s]==F(s) for s in S)
nonmutual=[T for T in first_read if not r_changes_source(T)]
assert len(nonmutual)==1
assert all(nonmutual[0][s]==G(s) for s in S)

# Negative control: in blank preparation the SOURCE x is unaltered in both
# laws, so potential bidirectional sensitivity is not itself an actual
# simultaneous two-way change at this first chosen preparation.
for T in first_read:
    assert all(T[(x,0)][0] == x for x in B)

# At the next contact, a now-present r=1 makes a material difference for F
# but no difference to the source for G.
assert F((1,1))==(0,1)
assert G((1,1))==(1,0)

# Deliberate counterfactual difference between preparable and reachable states:
# a single blank-register observation determines only a restricted transition
# table, not the law on newly generated nonblank states.
print('PASS: all 24 bijections of four physical register states exhausted')
print('PASS: precisely 2 bijections implement (x,0)->(x,x), without a linearity assumption')
print('PASS: precisely 1 of those responds to existing r by changing x, while still responding x->r')
print('PASS: first blank-prepared contact leaves x unchanged for both; potential reciprocity not yet enacted')
print('PASS: second same contact F(1,1)=(0,1), G(1,1)=(1,0) distinguishes physically')
print('NEG: uniqueness is conditional on chosen 2 bits, blank prep, full bijection and operational sensitivity')
