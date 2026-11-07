#!/usr/bin/env python3
"""Riss R22: causally bound encounter history and finite-test no-go.

An encounter records a contact path, context and observed consequence.
Paths are chosen experimental interventions, not primitive 'persons'.
Toy math, NOT actual Core learning or a measurement of natural physics.
"""
from itertools import permutations, product
from collections import Counter
from dataclasses import dataclass
ROUTES=("bro","sti")
@dataclass(frozen=True)
class E:
    route:str
    cue:int
    good:int
    label:str=""

def make(kind,order,rename=None,label=""):
    ev=tuple(E(route,c,int((i==c) != bool(kind)),label)
             for c in (0,1) for i,route in enumerate(ROUTES))
    if rename:ev=tuple(E(rename[e.route],e.cue,e.good,e.label) for e in ev)
    return tuple(ev[i] for i in order)

def marginal(h,*fields):
    return Counter(tuple(getattr(e,k) for k in fields) for e in h)

class Stateful:
    def __init__(self,routes):
        self.routes=routes;self.counts=Counter()
    def contact(self,e):
        self.counts[(e.cue,e.route)] += 2*e.good-1
    def choose(self,c):
        return max(self.routes,key=lambda r:self.counts[(c,r)])

class RouteOnly:
    def __init__(self,routes):
        self.routes=routes;self.counts=Counter()
    def contact(self,e):
        self.counts[e.route]+=2*e.good-1
    def choose(self,c):return max(self.routes,key=lambda r:self.counts[r])

class LastGood:
    def __init__(self,routes):
        self.routes=routes;self.last=None
    def contact(self,e):
        if e.good:self.last=e.route
    def choose(self,c):return self.last or self.routes[0]

class WordOnly:
    def __init__(self,routes):
        self.routes=routes;self.word=False
    def contact(self,e):self.word |= "korreksjon" in e.label
    def choose(self,c):return self.routes[int(self.word)]

class Compiled:
    """Pre-authored, completely fixed table simulates all tested histories."""
    def __init__(self,routes,ref):
        self.routes=routes;self.ref=ref;self.trace=[]
    def contact(self,e):self.trace.append(e)
    def choose(self,c):return self.ref[(tuple(self.trace),c)]

def decisions(model,h,routes=ROUTES):
    a=model(routes)
    for e in h:a.contact(e)
    return tuple(a.choose(c) for c in (0,1))

def main():
    orders=list(permutations(range(4)))
    reference={}
    for kind,order in product((0,1),orders):
        h=make(kind,order)
        for c in (0,1):
            reference[(h,c)]=ROUTES[c^kind]
    assert len(reference)==96
    checks=Counter()
    for kind,order in product((0,1),orders):
        h=make(kind,order)
        want=(ROUTES[kind],ROUTES[1-kind])
        assert decisions(Stateful,h)==want
        lookup=Compiled(ROUTES,reference)
        for e in h:lookup.contact(e)
        assert tuple(lookup.choose(c) for c in (0,1))==want
        checks["stateful_and_precompiled_agree"]+=1
        for mark in ("","korreksjon","ingen korreksjon"):
            assert decisions(Stateful,make(kind,order,label=mark))==want
            checks["marker_perturbations"]+=1
    a,b=make(0,(0,1,2,3)),make(1,(0,1,2,3))
    for field_pair in (("route","cue"),("route","good"),("cue","good")):
        assert marginal(a,*field_pair)==marginal(b,*field_pair)
        checks["equal_two_way_marginals"]+=1
    assert marginal(a,"route","cue","good")!=marginal(b,"route","cue","good")
    checks["three_way_coupling_difference"]+=1
    rename={"bro":"north","sti":"south"}
    for kind,order in product((0,1),orders):
        h=make(kind,order)
        renamed=make(kind,order,rename=rename)
        assert decisions(Stateful,renamed,routes=("north","south"))==tuple(rename[x] for x in decisions(Stateful,h))
        checks["local_label_reparametrizations"]+=1
    for model in (RouteOnly,LastGood,WordOnly):
        correct=0
        for kind,order in product((0,1),orders):
            observed=decisions(model,make(kind,order))
            want=(ROUTES[kind],ROUTES[1-kind])
            correct+=sum(x==y for x,y in zip(observed,want))
        assert correct==48,(model.__name__,correct)
        checks["null_models_at_half_accuracy"]+=1
    assert decisions(Stateful,a)==("bro","sti")
    assert decisions(Stateful,b)==("sti","bro")
    print("RISS R22: ALL CHECKS PASS")
    for k,n in sorted(checks.items()):print(f"  {k}: {n}")
    print("Both histories have identical pairwise marginals, changed 3-way relation.")
    print("The fixed precompiled table ALSO passes: black-box tests cannot prove a new internal rule.")
    print("Status: finite DEM/no-go, not actual self-modification or physical proof.")

if __name__=="__main__":main()
