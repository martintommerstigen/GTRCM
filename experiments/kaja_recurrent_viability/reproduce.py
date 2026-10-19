#!/usr/bin/env python3
"""Conditional robust-closure game (GTRCM REP/DER/NEG, not physical GEN).
Run: python3 experiments/kaja_recurrent_viability/reproduce.py
Python standard library only. No global physical clock is assumed.
"""
from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from collections import Counter

@dataclass(frozen=True)
class P:
    capacity:int=5
    gain:int=2
    probe_cost:int=1
    specialist_cost:int=1
    universal_cost:int=3
    env:str="adversarial"       # static, flip, adversarial
    disturbance:str="none"      # none, flip, uncertain
    memory:str="keep"           # keep, erase

class Game:
    def __init__(self,p):
        self.p=p
        self.states=tuple((phase,B,e) for phase in (0,1)
                          for B in (1,2,3) for e in range(p.capacity+1))
    def service(self,B,e,cost):
        p=self.p
        if e<cost:return None
        e=min(p.capacity,e-cost+p.gain)
        if p.env=="flip":B=((B&1)<<1)|((B&2)>>1)
        elif p.env=="adversarial":B=3
        if p.memory=="erase":B=3
        return (0,B,e)
    def options(self,z):
        phase,B,e=z;p=self.p;answer={}
        if B in (1,2) and e>=p.specialist_cost:
            answer["specialist"]=(self.service(B,e,p.specialist_cost),)
        if e>=p.universal_cost:
            answer["universal"]=(self.service(B,e,p.universal_cost),)
        if phase==0 and e>=p.probe_cost:
            kids=[]
            for q in (1,2):
                if not B&q:continue
                if p.disturbance=="none":q2=q
                elif p.disturbance=="flip":q2=3-q
                else:q2=3
                kids.append((1,q2,e-p.probe_cost))
            if kids:answer["probe"]=tuple(kids)
        return answer
    def kernel(self):
        W=set(self.states);i=0
        while True:
            N={z for z in W if any(all(child in W for child in kids)
                                  for kids in self.options(z).values())}
            i+=1
            if N==W:return W,i
            W=N
    @lru_cache(None)
    def horizon(self,z,n):
        if n==0:return True
        for action,kids in self.options(z).items():
            m=n if action=="probe" else n-1
            if all(self.horizon(child,m) for child in kids):return True
        return False
    def min_energy(self):
        W,_=self.kernel()
        return next((e for e in range(self.p.capacity+1)
                     if (0,3,e) in W),None)

def derived_threshold(p):
    T=p.probe_cost+p.specialist_cost
    candidates=[]
    if p.universal_cost<=p.capacity and p.gain>=p.universal_cost:
        candidates.append(p.universal_cost)
    if p.disturbance!="uncertain" and T<=p.capacity:
        if p.memory=="keep" and p.env in ("static","flip"):
            if p.gain>=p.specialist_cost:candidates.append(T)
        elif p.gain>=T:candidates.append(T)
    return min(candidates) if candidates else None

def main():
    baseline=P()
    assert Game(P(env="static",gain=1)).min_energy()==2
    assert Game(P(env="flip",gain=1)).min_energy()==2
    assert Game(P(env="adversarial",gain=1)).min_energy() is None
    assert Game(P(env="adversarial",gain=2)).min_energy()==2
    assert Game(P(env="static",gain=1,memory="erase")).min_energy() is None
    assert Game(P(disturbance="flip",gain=2)).min_energy()==2
    assert Game(P(disturbance="uncertain",gain=2)).min_energy() is None
    assert Game(P(disturbance="uncertain",gain=3)).min_energy()==3
    assert not Game(P(capacity=1,gain=10)).kernel()[0].__contains__((0,3,1))
    assert Game(P(gain=1)).horizon((0,3,5),4)
    assert not Game(P(gain=1)).horizon((0,3,5),5)
    tested=0;freq=Counter()
    for cap,c,s,u,g,env,dist,mem in product(
            (2,3,5,7),(1,2),(1,2),(2,3,4),range(5),
            ("static","flip","adversarial"),
            ("none","flip","uncertain"),("keep","erase")):
        p=P(cap,g,c,s,u,env,dist,mem)
        observed=Game(p).min_energy()
        expected=derived_threshold(p)
        assert observed==expected,(p,observed,expected)
        tested+=1
        freq[str(observed)]+=1
    assert tested==4320
    assert freq==Counter({"None":2436,"2":1200,"3":588,"4":96}),freq
    # Longer-horizon and greatest fixedpoint agree for 90 selected models.
    checked=0
    for env,dist,mem,g in product(
        ("static","flip","adversarial"),
        ("none","flip","uncertain"),("keep","erase"),range(5)):
        p=P(env=env,disturbance=dist,memory=mem,gain=g)
        game=Game(p);W,_=game.kernel()
        for e in range(p.capacity+1):
            assert game.horizon((0,3,e),14)==((0,3,e) in W)
            checked+=1
    assert checked==540
    print("PASS 4320 analytically predicted thresholds and 540 fixedpoint/horizon comparisons")
    print("min-energy histogram",dict(freq))
    print("static g1:2; adversarial g1:none; adversarial g2:2; unknown probe-flip g3:3")

if __name__=="__main__":main()
