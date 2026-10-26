#!/usr/bin/env python3
"""Inger Lise 2026-10-27: robust endpoint identification of operational
sensor-actuator sign in a bounded interactive toy regime.
REP/DER/DEM/NEG; NOT GTRCM-GEN or empirical clock physics.
Requires only the Python standard library; exact rational tests.
"""
from fractions import Fraction as F
from itertools import product
from random import Random

def min_pulses(a,delta,eta):
    if a<=delta:return None
    return 2*eta//(a-delta)+1

def can_learn_safely(a,delta,eta,margin,budget,cost,regen):
    n=min_pulses(a,delta,eta)
    if n is None:return False,None
    needed=cost+(n-1)*max(cost-regen,F(0))
    return n*(a+delta)<=margin and budget>=needed,n

def update_resources(balance,cost,regen,capacity):
    if balance<cost:return None
    return min(capacity,balance-cost+regen)

def exhaustive():
    trials=0; cases=0
    for delta in range(4):
      for a in range(1,6):
       for eta in range(4):
        for n in range(1,6):
         plus_lo=n*a-n*delta-2*eta
         plus_hi=n*a+n*delta+2*eta
         minus_lo=-n*a-n*delta-2*eta
         minus_hi=-n*a+n*delta+2*eta
         unique=(plus_lo>minus_hi or minus_lo>plus_hi)
         assert unique==(n*(a-delta)>2*eta)
         cases+=1
         if n<=4:
          for s,t in product((-1,1),repeat=2):
           for ws in product((-delta,delta),repeat=n):
            for v0,vn in product((-eta,eta),repeat=2):
             d=F(0)
             for w in ws:d+=s*a+w
             y0=v0;yn=t*d+vn
             change=yn-y0
             if unique:
                 assert change!=0 and ((change>0)==(t*s==1))
             trials+=1
    assert cases==400 and trials==38400
    return cases,trials

def resource_exhaustive():
    checks=0
    for n,c,r,E0,cap in product(range(1,8),range(1,6),range(6),
                                range(21),range(1,21)):
      if E0>cap:continue
      expected=E0>=c+(n-1)*max(0,c-r)
      balance=E0
      for j in range(n):
        balance=update_resources(balance,c,r,cap)
        if balance is None:break
      assert expected==(balance is not None),(n,c,r,E0,cap)
      checks+=1
    assert checks==48300
    return checks

def restart_reserve_threshold():
    checks=0
    for n,c,rho in product(range(1,9),range(1,7),range(7)):
      if rho>c:continue
      for budget in range(65):
        E=budget;worked=True
        for _ in range(n):
          if E<c:worked=False;break
          E=E-c+rho
        assert worked==(budget>=c+(n-1)*(c-rho))
        assert (worked and E>=c)==(budget>=c+n*(c-rho))
        checks+=1
    assert checks==14040
    return checks

def random_exact_safe_trials():
    rng=Random(20261027);total=0
    for _ in range(2000):
      a=F(rng.randint(2,9),rng.randint(1,3))
      delta=F(rng.randint(0,3),rng.randint(1,4))
      eta=F(rng.randint(0,5),rng.randint(1,3))
      q0=F(rng.randint(0,3),2)
      n=min_pulses(a,delta,eta)
      if n is None or n>40:continue
      M=q0+n*(a+delta)
      for s,t in product((-1,1),repeat=2):
        d=F(rng.choice((-1,1)))*q0
        v0=F(rng.choice((-1,1)))*eta
        y0=t*d+F(7)+v0
        for k in range(n):
          d+=s*a+rng.choice((-1,1))*delta
          assert abs(d)<=M
        vn=F(rng.choice((-1,1)))*eta
        change=(t*d+F(7)+vn)-y0
        assert change!=0 and ((change>0)==(s*t==1))
        total+=1
    assert total==7184
    return total

def counterexamples():
    a,delta,eta,h=map(F,(2,1,1,1))
    assert min_pulses(a,delta,eta)==3
    good,n=can_learn_safely(a,delta,eta,F(9),F(4),F(2),F(1))
    assert good and n==3
    bad,_=can_learn_safely(a,delta,eta,F(8),F(4),F(2),F(1))
    assert not bad
    no_budget,_=can_learn_safely(a,delta,eta,F(9),F(3),F(2),F(1))
    assert not no_budget
    # n=2: equal endpoints under opposite polarity and distinct
    # unknown but within-trajectory constant sensor biases.
    assert (-1+1,2-1-1)==(1-1,-2+1+1)==(0,0)
    # Latent offset, compensated by unknown meter bias.
    for t in (-1,1):
      for d,b,k in product(range(-2,3),repeat=3):
        assert t*d+b==t*(d+k)+(b-t*k)
    # Same recorded value, different safety under identical intervention.
    M=F(6,5)
    d1,b1=F(0),F(1)
    d2,b2=F(1),F(0)
    u=F(3,10)
    assert d1+b1==d2+b2
    assert abs(d1)<=M and abs(d2)<=M
    assert abs(d1+u)<=M<abs(d2+u)
    # Disturbance can cancel the control in each event if a<=delta.
    for s in (-1,1):
      for a in (F(1),F(1,2)):
        w=-s*a
        assert abs(w)<=1 and s*a+w==0
    return "n=2 ambiguity; unknown bias safety split; a<=delta no-go; finite learning != recovery"

if __name__=="__main__":
    print("PASS interval / signed event trials:",exhaustive())
    print("PASS resource cases:",resource_exhaustive())
    print("PASS exact rational trials:",random_exact_safe_trials())
    print("PASS next-action reserve cases:",restart_reserve_threshold())
    print("PASS counterexamples:",counterexamples())
