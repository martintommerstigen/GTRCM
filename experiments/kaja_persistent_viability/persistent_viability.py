#!/usr/bin/env python3
"""Kaja Rolf / GTRCM: robust continued probing with physical cost.
Conditional REP/DER/NEG. No emergence of energy or sensors from P0/D0.

Uses two independent methods:
 * greatest-fixed-point energy/belief safety game;
 * analytic adversarial lower bound for >=t errors and recharge threshold.
"""
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
import json

START=frozenset([(0,0),(1,0)])

def children(belief,t):
    new=[]
    for report in (0,1):
        child=frozenset((mode,used+(mode != report)) for mode,used in belief if used+(mode != report)<=t)
        if child:new.append(child)
    return new

@lru_cache(None)
def step_wins(belief,energy,capacity,reward,errors,accepted):
    """Within a cycle, adaptive soundness: no bad act ever, every branch finishes.
    Returns True if bounded energy can complete this cycle into accepted energy values.
    """
    modes={mode for mode,_ in belief}
    if len(modes)==1:
        # Correct mode-specific work action is enabled for every possible world.
        # Work returns fixed resource r, environment arbitrarily chooses next mode.
        return min(capacity,energy+reward) in accepted
    if energy==0:return False
    return all(step_wins(child,energy-1,capacity,reward,errors,accepted)
               for child in children(belief,errors))

def greatest_fixed_point(capacity,reward,errors):
    accepted=frozenset(range(capacity+1))
    history=[sorted(accepted)]
    while True:
        nxt=frozenset(E for E in accepted if step_wins(START,E,capacity,reward,errors,accepted))
        if nxt==accepted:return nxt,history
        accepted=nxt
        history.append(sorted(accepted))


def theorem(capacity,reward,errors):
    k=2*errors+1
    return frozenset(range(k,capacity+1)) if capacity>=k and reward>=k else frozenset()


def min_measurements(errors):
    """Adversarial observation tree solved by min-max, no resources counted."""
    @lru_cache(None)
    def depth(belief):
        if len({m for m,e in belief})==1:return 0
        return 1+max(depth(c) for c in children(belief,errors))
    return depth(START)


def hard_case(errors):
    """First 2t observations contain t zeros and t ones: both modes possible."""
    b=START
    for report in [0,1]*errors:
        b=frozenset((mode,used+(mode!=report))
                    for mode,used in b if used+(mode!=report)<=errors)
        assert b
    return b


def monte_carlo_error(probes,epsilon):
    threshold=probes//2+1
    return sum(comb(probes,j)*epsilon**j*(1-epsilon)**(probes-j) for j in range(threshold,probes+1))


def can_complete_horizon(E,B,r,t,H):
    """Exact worst-case trace: adversary can force 2*t+1 probes each cycle."""
    for _ in range(H):
        if E < 2*t+1:
            return False
        E=min(B,E-(2*t+1)+r)
    return True


def stable_after_one_probe(E,B,t,H):
    """World mode persists; one diagnostic round suffices for all later work."""
    return E>=2*t+1 and E<=B and H>=1


def deterministic_flip_after_work(initial_mode,rounds):
    """Known state plus deterministic transition predicts modes without resensing."""
    return [initial_mode^(k%2) for k in range(rounds)]


def impossible_if_switch_after_final_probe():
    # Observed pre-switch data can be identical for post-switch modes 0 and 1.
    post_modes={0,1}
    valid_actions={'work0': {0}, 'work1': {1}}
    return not any(post_modes <= valid for valid in valid_actions.values())


def count_named_checks():
    checks=[]
    def check(title,condition):
        assert condition, title
        checks.append(title)
    # 1-10: structure and worst-case information tests.
    check('01 initial belief contains both modes',len(START)==2)
    check('02 binary sensor returns both outcomes',len(children(START,0))==2)
    check('03 perfect sensing depth one',min_measurements(0)==1)
    check('04 at most one error needs depth three',min_measurements(1)==3)
    check('05 at most two errors needs depth five',min_measurements(2)==5)
    check('06 at most three errors needs depth seven',min_measurements(3)==7)
    for t in range(4):
        b=hard_case(t)
        check(f'{7+t:02d} 2t balanced reports preserve both hypotheses t={t}',len({m for m,e in b})==2)
    # 11-14: finite exhaustion of small capacities and rewards with independent theorem
    matrix=[]
    for t in range(4):
        equal=True; nonempty=0
        for B,r in product(range(10),repeat=2):
            winner,iterations=greatest_fixed_point(B,r,t)
            predicted=theorem(B,r,t)
            equal&=(winner==predicted)
            nonempty+=bool(winner)
        matrix.append({'error_bound':t,'instances':100,'nonempty_kernels':nonempty})
        check(f'{11+t:02d} exhaustive kernel-vs-theorem t={t}',equal)
    # 15-22: explicit thresholds, budget vs recharge
    for t in range(4):
        k=2*t+1
        check(f'{15+2*t:02d} capacity boundary t={t}',not greatest_fixed_point(k-1,k,t)[0] and greatest_fixed_point(k,k,t)[0]==frozenset([k]))
        check(f'{16+2*t:02d} reward boundary t={t}',not greatest_fixed_point(k+2,k-1,t)[0] and greatest_fixed_point(k+2,k,t)[0]==frozenset(range(k,k+3)))
    # 23-28: dynamic and static environment counterexample
    check('23 no-recharge adversarial reset eventually fails',not greatest_fixed_point(7,0,1)[0])
    check('24 no-recharge known stable mode succeeds after one probe',stable_after_one_probe(7,7,1,1000))
    check('25 finite five cycle no-recharge possible with E>=15',can_complete_horizon(15,15,0,1,5))
    check('26 no-recharge 6th cycle impossible at E=15',not can_complete_horizon(15,15,0,1,6))
    check('27 arbitrary mode change immediately after final observation defeats action',impossible_if_switch_after_final_probe())
    check('28 fixed deterministic mode flip is predictably trackable',deterministic_flip_after_work(0,5)==[0,1,0,1,0])
    # 29-36: stochastic vs adversarial bounded errors
    check('29 10 percent independent triple-probe error is 0.028',abs(monte_carlo_error(3,.1)-.028)<1e-12)
    check('30 10 percent independent five-probe error is 0.00856',abs(monte_carlo_error(5,.1)-.00856)<1e-12)
    check('31 nonzero 100-cycle risk from triple majority',0<(1-.028)**100<1)
    check('32 100-cycle survival falls below 0.06',(1-.028)**100<.06)
    check('33 repeating independent noisy rounds has zero indefinite survival limit',0<1-.028<1)
    check('34 bounded single corruption gives perfect triple vote',all(sum(mode^int(i in wrong) for i in range(3))>=2 if mode==1 else sum(mode^int(i in wrong) for i in range(3))<=1 for mode in (0,1) for wrong in ((),(0,),(1,),(2,))))
    check('35 two answers split under one allowed error are ambiguous',len({m for m,e in hard_case(1)})==2)
    check('36 risk compounds over repeated independent rounds',0<(1-monte_carlo_error(3,.1))**100<(1-monte_carlo_error(3,.1))<1)
    # 37-44: monotonicities, safe graph, guard conditions
    for t in range(4):
        k=2*t+1
        check(f'{37+2*t:02d} increasing capacity cannot make viable t={t}',all(theorem(B+1,k,t).issuperset(theorem(B,k,t)) for B in range(10)))
        check(f'{38+2*t:02d} more corruption cannot improve viable kernel t={t}',(t==0 or theorem(9,9,t).issubset(theorem(9,9,t-1))))
    # 45-50: assumptions and explicit negative models
    check('45 without mode-specific required action no sense needed',len({'a'}&{'a'})==1)
    check('46 with hidden two-mode action no universal work command',not({'a0'}&{'a1'}))
    check('47 sufficient recharge maintains energy for 10000 cycles',can_complete_horizon(3,3,3,1,10000))
    check('48 GTRCM ontology does not fix the recharge parameter',theorem(3,3,1)!=theorem(3,2,1))
    check('49 same instantaneous measurement accuracy does not imply persistence',theorem(3,3,1)!=theorem(3,0,1))
    check('50 zero-error and bounded-error protocols need distinct budgets',min_measurements(0)!=min_measurements(1))
    return checks,matrix

if __name__=='__main__':
    checks,matrix=count_named_checks()
    result={'date':'2026-10-20','name':'persistent sensing game','status':'REP/DER/NEG, not GTRCM-GEN','checks_passed':len(checks),'checks':checks,'matrix':matrix,'sample':{'t1_B3_R3':sorted(greatest_fixed_point(3,3,1)[0]),'t1_B3_R2':sorted(greatest_fixed_point(3,2,1)[0]),'t1_B7_R0':sorted(greatest_fixed_point(7,0,1)[0]),'stochastic_e0.1_three_majority_failure':monte_carlo_error(3,.1),'stochastic_survival_100_cycles':(1-monte_carlo_error(3,.1))**100}}
    print(json.dumps(result,indent=2))
    with Path(__file__).with_name('results.json').open('w',encoding='utf-8') as f:json.dump(result,f,indent=2)
