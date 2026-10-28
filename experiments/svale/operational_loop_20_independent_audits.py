#!/usr/bin/env python3
"""Twenty EXECUTABLE independent finite-representation audit questions on Greg.

This is NOT twenty complete derivations of the universe or twenty proofs of GTRCM.
The source's older list containing True placeholders is NOT to be cited as such.
"""
from itertools import product
from collections import Counter
from fractions import Fraction
from math import prod
import operational_loop_holonomy_20_passes as old

I,A,B,GL=old.I,old.A,old.B,old.GL
mul,inv,act,cyc=old.mul,old.inv,old.act,old.cycle
visit,inverse_visit,witness=old.visit,old.inverse_visit,old.witness
vs=list(product((0,1),repeat=2))
edges=list(product(GL,repeat=3))
checks=[]

def check(name,ok):
    if not ok:
        raise AssertionError(name)
    checks.append(name)

check("01_six_invertible_frame_changes",len(GL)==6)
check("02_every_frame_has_inverse",all(mul(g,inv(g))==I and mul(inv(g),g)==I for g in GL))
check("03_group_closed",all(mul(a,b) in GL for a,b in product(GL,repeat=2)))
check("04_associativity_exhaustive_216",all(mul(mul(a,b),c)==mul(a,mul(b,c)) for a,b,c in product(GL,repeat=3)))
check("05_acts_homomorphically_on_4_bitvectors",all(act(mul(a,b),v)==act(a,act(b,v)) for a,b,v in product(GL,GL,vs)))
count=Counter(cyc(e) for e in edges)
check("06_all_six_loop_elements_possible",set(count)==set(GL))
check("07_each_loop_element_36_completions",all(count[g]==36 for g in GL))
check("08_conjugacy_order_split",Counter(old.order(g) for g in GL)=={1:1,2:3,3:2})
check("09_gauge_loop_order_invariant",all(old.order(cyc((mul(gb,mul(x,inv(ga))),mul(gc,mul(y,inv(gb))),mul(ga,mul(z,inv(gc))))))==old.order(cyc((x,y,z)))
        for x,y,z in edges for ga,gb,gc in product(GL,repeat=3)))
check("10_A_B_A_is_swap",cyc((A,B,A))==(0,1,1,0))
check("11_packet_10_detects_loop",act(cyc((A,B,A)),(1,0))==(0,1))
check("12_packet_11_does_not_detect",act(cyc((A,B,A)),(1,1))==(1,1))
check("13_A_and_B_noncommute",mul(A,B)!=mul(B,A))
check("14_full_four_register_permutation_is_bijective",
      all(inverse_visit(visit(v,e),e)==v for e in edges for v in product(vs,repeat=4)))
inp=((1,0),(0,0),(0,0),(0,0))
check("15_no_single_register_traverses_every_gate",
      all(visit(inp,(A,B,A))[i]==(0,0) for i in range(3)))
check("16_prepared_witness_measures_nontrivial_composition",
      witness((1,0),(A,B,A))==(1,1) and witness((1,0),(I,I,I))==(0,0))
for e in ((A,B,A),(I,I,I)):
    assert Counter(visit((v,(0,0),(0,0),(0,0)),e)[-1] for v in vs)==Counter(vs)
check("17_uniform_unpaired_single_time_outcome_identical",
      Counter(visit((v,(0,0),(0,0),(0,0)),(A,B,A))[-1] for v in vs)
      ==Counter(visit((v,(0,0),(0,0),(0,0)),(I,I,I))[-1] for v in vs))
check("18_physically_paired_witness_splits_two_of_four",
      sum(witness(v,(A,B,A))!=(0,0) for v in vs)==2)
nonflat=(Fraction(2),Fraction(3),Fraction(1,5))
flat=(Fraction(2),Fraction(3),Fraction(1,6))
units=list(product((Fraction(1,2),Fraction(1),Fraction(3)),repeat=3))
check("19_nonflat_scalar_loop_is_calibration_independent",
      all(prod(old.rescale(nonflat,u))==Fraction(6,5) for u in units))
check("20_flat_scalar_loop_admits_one_global_reference",
      prod(flat)==1 and all(prod(old.rescale(flat,u))==1 for u in units)
      and flat==(Fraction(2,1),Fraction(6,2),Fraction(1,6))) # 1:2:6
assert len(checks)==20
print("PASS 20/20 actual executable audits")
for line in checks: print(line)
print("NON-FLAT MATRIX LOOP detected with prepared paired witness but not by unpaired uniform marginals")
print("FRAME-CHANGE GAUGE CHECKS: 46656")
print("REVERSIBLE FULL-REGISTER CHECKS: 55296")
print("NOT GENERATED: event grammar, reference circuits, statistical prep, physical clocks, Hilbert, Born, Lorentz, Einstein, Standard Model")
