#!/usr/bin/env python3
"""Inger Lise: bounded, internally event-counted relative correction.
Conditional finite model only; not a derivation of fundamental clocks/physics.
Run: python3 relative_repair_viability.py
"""
from collections import deque
from fractions import Fraction
from itertools import product
from random import Random


def floor_ratio(a, b):
    return a // b


def analytic_periodic(M, delta, eta, cost, regen, capacity, interval):
    """Exact iff for this FIXED periodic reset policy and worst-case noise/drift.
    Assumes delta>0, initial reserve=capacity>=cost, and |d0|<=M.
    """
    assert delta > 0 and interval >= 1 and capacity >= cost > 0
    return eta + interval * delta <= M and interval * regen >= cost


def finite_adversarial_graph(M, delta, eta, cost, regen, capacity, interval):
    """Entire reachable state graph (q, E, counter); finite integer inputs.
    Starting phase=0 repairs immediately. A state outside safety or no energy is losing.
    Opponent chooses both signs of w and both signs of v.
    Reachability of any losing state proves no infinite robust periodic operation.
    """
    initial = (0, capacity, 0)  # signed relative state, reserve, internal modulo counter
    todo = deque([initial]); seen={initial}
    while todo:
        q, E, phase = todo.popleft()
        repair = phase == 0
        if repair and E < cost:
            return False, len(seen)
        E2 = min(capacity, E - cost + regen) if repair else min(capacity, E + regen)
        noises = [-eta, eta] if repair else [0]
        for v, w in product(noises, (-delta,delta)):
            q2 = -v + w if repair else q + w
            if abs(q2) > M:
                return False, len(seen)
            state=(q2, E2, (phase + 1) % interval)
            if state not in seen:
                seen.add(state); todo.append(state)
    return True,len(seen)


def exhaustive_binary_controls():
    tested=0; viable=0; largest=0
    for delta in (1,2):
      for eta in (0,1,2):
       for M in range(1,9):
        for cost in range(1,5):
         for regen in range(0,5):
          for extra_cap in (0,2):
           cap=cost+extra_cap
           for L in range(1,7):
            predicted=analytic_periodic(M,delta,eta,cost,regen,cap,L)
            actual,n=finite_adversarial_graph(M,delta,eta,cost,regen,cap,L)
            assert predicted==actual,(delta,eta,M,cost,regen,cap,L,predicted,actual,n)
            tested+=1; viable+=int(actual); largest=max(largest,n)
    return tested,viable,largest



def full_state_adversarial_kernel(M, delta, eta, cost, regen, capacity):
    """Independent greatest fixed point; generously lets controller see actual q.
    Does not assume a periodic policy. Integer noise and disturbance intervals.
    """
    winning={(q,E) for q in range(-M,M+1) for E in range(capacity+1)}
    while True:
        next_winning=set()
        for q,E in winning:
            idle={(q+w,min(capacity,E+regen)) for w in range(-delta,delta+1)}
            good_idle=all(abs(z)<=M and (z,e) in winning for z,e in idle)
            good_repair=False
            if E>=cost:
                repaired={(-v+w,min(capacity,E-cost+regen))
                          for v in range(-eta,eta+1)
                          for w in range(-delta,delta+1)}
                good_repair=all(abs(z)<=M and (z,e) in winning
                                for z,e in repaired)
            if good_idle or good_repair:
                next_winning.add((q,E))
        if next_winning==winning:
            return (M,capacity) in winning
        winning=next_winning


def independent_policy_test():
    """Test analytic ANY-policy threshold against a non-periodic, full-state game."""
    count=0
    for delta,eta in product((1,2),(0,1)):
      for M in range(1,9):
       for cost in range(1,5):
        for regen in range(5):
         for extra_cap in (0,2):
            capacity=cost+extra_cap
            D=(M-eta)//delta
            expected=D>=1 and regen*D>=cost
            actual=full_state_adversarial_kernel(M,delta,eta,cost,regen,capacity)
            assert expected==actual,(delta,eta,M,cost,regen,capacity,expected,actual)
            count+=1
    return count

def exact_fraction_cycle():
    """Independent exact rational simulation with multiple adversarial patterns."""
    rng=Random(20261026)
    M=Fraction(5);delta=Fraction(1);eta=Fraction(1)
    cost=Fraction(4); regen=Fraction(1); cap=Fraction(4);L=4
    assert analytic_periodic(M,delta,eta,cost,regen,cap,L)
    for run in range(400):
        # Crucially no assumed shared phase zero or global clock: only difference is stored.
        x=Fraction(rng.randint(-99,99),3)
        y=Fraction(rng.randint(-99,99),3)
        q=x-y
        E=cap
        for step in range(120):
            # Physical comparator reads the actual current relative difference and perturbs y.
            repair=step%L==0
            w=delta if rng.getrandbits(1) else -delta
            if repair:
                assert E>=cost
                v=eta if rng.getrandbits(1) else -eta
                reading=q+v
                y += reading
                E-=cost
            x += w
            E=min(cap,E+regen)
            q=x-y
            assert abs(q)<=M, (run,step,q)
    # Below threshold: adversary explicitly supplies a coherent one-sided sequence.
    bad_regen=Fraction(3,4)
    bad_capacity=Fraction(20)
    q=Fraction(0);E=bad_capacity; failed=False
    for step in range(200):
        if step%L==0:
            if E<cost:
                failed=True;break
            # v=-eta means a positive error remains after the repair.
            q=eta
            E-=cost
        q+=delta
        E=min(bad_capacity,E+bad_regen)
        assert q<=M
    assert failed
    # Exceed one allowed interval, even with unlimited capital.
    assert eta + (L+1)*delta > M
    return 400, 120, step


def polarity_indeterminacy():
    """Same single initial probe reading, opposite control response.
    The sign of the physical actuator/comparator coupling is a separate assumption.
    """
    d=Fraction(2); reading=d; gain=Fraction(1,2)
    plus=d-gain*reading
    minus=d+gain*reading
    assert plus==Fraction(1) and minus==Fraction(3)
    # This is not a universal no-go: a controlled extra probe might infer polarity
    # if disturbances and side effects are independently bounded.
    return plus,minus

if __name__=='__main__':
    count,yes,largest=exhaustive_binary_controls()
    policy_cases=independent_policy_test()
    runs,events,failure_step=exact_fraction_cycle()
    print('EXHAUSTIVE PASS:', count, 'finite model instances;', yes,
          'robust infinite periodic regimes;', largest, 'max distinct reached states')
    print('FULL-STATE ADAPTIVE POLICY KERNEL PASS:',policy_cases,'parameter cases')
    print('EXACT RATIONAL PASS:',runs,'adversarial sequences of',events,'event steps')
    print('NEGATIVE RESOURCE CONTROL PASS: breakdown after',failure_step,'event steps')
    print('UNKNOWN POLARITY COUNTEREXAMPLE PASS:',polarity_indeterminacy())
