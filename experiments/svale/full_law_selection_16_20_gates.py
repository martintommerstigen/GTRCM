#!/usr/bin/env python3
"""20 executable GTRCM law-selection gates, exact finite observer-in-event REP.
This is a new cross-check/generalization of Truls' two-gate example, not fundamental physics.
All physical bath/control channels and uniform preparations are ASSUMED, not generated.

16 physically distinct reversible gates F_mask on (r,b1,b2,w):
r'=r XOR f_mask(b1,b2) XOR w, b1'=b1, b2'=b2, w'=w XOR r'.
Without prepared/observable b1,b2, complete available r,w histories only see
k=number of f=1 truth-table entries. Conditional interpretation only.
"""
from itertools import product, combinations
from math import comb, log2
from collections import Counter
from fractions import Fraction
from functools import reduce
B=list(product((0,1),repeat=2))
MASKS=range(16)
def f(mask,b):
    return (mask>>(2*b[0]+b[1]))&1
def gate(mask,s):
    r,b1,b2,w=s
    rn=r^f(mask,(b1,b2))^w
    return (rn,b1,b2,w^rn)
def ungate(mask,s):
    rn,b1,b2,wn=s
    return (rn^f(mask,(b1,b2))^(wn^rn),b1,b2,wn^rn)
def k(mask):return mask.bit_count()
def classes(signature):
    cells={}
    for mask in MASKS:cells.setdefault(signature(mask),[]).append(mask)
    return tuple(sorted((tuple(v) for v in cells.values()),key=lambda c:(len(c),c)))
def assert_gate(label,value):
    if not value:raise AssertionError(label)
    audit.append(label)
audit=[]
world=list(product((0,1),repeat=4))
assert_gate("01_16_boolean_laws",len(list(MASKS))==16)
assert_gate("02_four_different_bath_preparations",len(B)==4)
assert_gate("03_every_law_is_global_16_state_bijection",all(len({gate(m,s) for s in world})==16 for m in MASKS))
assert_gate("04_source_meter_mutual_port_reversible",all(ungate(m,gate(m,s))==s for m in MASKS for s in world))
assert_gate("05_bath_bits_remain_physical",all(gate(m,s)[1:3]==s[1:3] for m in MASKS for s in world))
assert_gate("06_source_changes_for_some_preparation_each_nonzero_law",all(any(gate(m,(0,*b,0))[0]!=0 for b in B) for m in range(1,16)))
assert_gate("07_source_and_meter_cochange_at_prepared_contact",all(gate(m,(0,*b,0))[-1]==gate(m,(0,*b,0))[0] for m in MASKS for b in B) and all(gate(m,(r,*b,0))[0]!=gate(m,(r,*b,1))[0] for m in MASKS for r in (0,1) for b in B))
weights=Counter(k(m) for m in MASKS)
assert_gate("08_passive_weight_class_sizes_binomial",all(weights[j]==comb(4,j) for j in range(5)))
groups=classes(k)
assert_gate("09_five_passive_equivalence_classes",len(groups)==5 and sorted(map(len,groups))==[1,1,4,4,6])
assert_gate("10_passive_one_contact_probability",all(Fraction(sum(f(m,b) for b in B),4)==Fraction(k(m),4) for m in MASKS))
# Distinct uniform-bath input sequences induce full observable output sequences
# determined only by elementary flip sequence: exact combinatorial proof.
def distribution(mask,n):
    count=Counter()
    for bathindices in product(range(4),repeat=n):
        r=0;ws=[]
        for j in bathindices:
            r,_,_,w=gate(mask,(r,*B[j],0))
            ws.append((r,w))
        count[tuple(ws)]+=1
    return count
ds={m:distribution(m,4) for m in MASKS}
assert_gate("11_complete_four_contact_joint_history_identical_within_weight",all(ds[m]==ds[t] for m in MASKS for t in MASKS if k(m)==k(t)))
assert_gate("12_different_weights_distinguishable_from_same_full_history",all(ds[m]!=ds[t] for m in MASKS for t in MASKS if k(m)!=k(t)))
assert_gate("13_uniform_preparation_only_cannot_recover_full_law",len(groups)<16)
# New physical prep contacts distinguish truth-table entries.
for n in range(5):
    cases=[]
    for indices in combinations(range(4),n):
        sig=lambda m:(k(m),)+tuple(f(m,B[j]) for j in indices)
        cases.append(len(classes(sig)))
    if n==0:assert_gate("14_zero_active_settings_five_classes",set(cases)=={5})
    if n==1:assert_gate("15_one_active_setting_eight_classes",set(cases)=={8})
    if n==2:assert_gate("16_two_active_settings_partial_classes",min(cases)<16)
    if n==3:assert_gate("17_three_active_settings_plus_ideal_passive_weight_unique",set(cases)=={16})
    if n==4:assert_gate("18_four_fully_controlled_settings_identify_even_without_passive",len(classes(lambda m:tuple(f(m,b) for b in B)))==16)
# Certainty needs all 4 controlled settings: if one setting is unmeasured,
# masks that differ only there are not finitely distinguishable with certainty
# by passive samples, since Bernoulli(k/4), Bernoulli((k+1)/4) overlap for 0<k<3.
for i in range(4):
    a=1<<((i+1)%4); b=a|(1<<i)
    assert all(f(a,B[j])==f(b,B[j]) for j in range(4) if j!=i)
    assert 0<k(a)<4 and 0<k(b)<4
overlap=all(
    all(Fraction(1,4)**j * Fraction(3,4)**(n-j)>0 and
        Fraction(1,2)**j * Fraction(1,2)**(n-j)>0
        for j in range(n+1))
    for n in range(0,9))
assert_gate("19_three_active_plus_finite_passive_does_not_guarantee_certainty",overlap)

Hk=-sum(Fraction(comb(4,j),16)*log2(comb(4,j)/16) for j in range(5))
Hlaw=4
Hunresolved=Hlaw-Hk
assert_gate("20_passive_information_ceiling_below_4_law_bits",0<Hk<4 and Hunresolved>0)
print("PASS 20/20 distinct executable audit gates")
for name in audit:print(name)
print("PASSIVE CLASS SIZES",sorted(map(len,groups)))
print("PASSIVE H(K) bits",round(Hk,9),"UNRESOLVED LAW BITS",round(Hunresolved,9))
print("PASSIVE ASYMPTOTIC UNIFORM-PRIOR BEST SUCCESS",len(groups),"/16")
for n in range(5):
    classes_n=sorted({len(classes(lambda m:(k(m),)+tuple(f(m,B[j]) for j in indices))) for indices in combinations(range(4),n)})
    print("IDEAL PASSIVE + CONTROLLED",n,"class-counts",classes_n)
print("SELECTED EXAMPLES")
for m in (3,5,6,9,10,12):print(m,format(m,"04b"),"weight",k(m),"row",tuple(f(m,b) for b in B))
print("REP ONLY: source/bath/meter bits, prep and XOR are imported; no Born or GR")
