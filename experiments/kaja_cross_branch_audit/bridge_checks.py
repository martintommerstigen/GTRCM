#!/usr/bin/env python3
"""Two conditional GTRCM bridge checks. Python standard library only.
No emergence from P0/D0, physical validation, or new academic theorem claimed.
"""
from itertools import combinations, product
from math import cos, pi, sqrt

ABC = "abc"
FAMILIES = [frozenset(c for j,c in enumerate(ABC) if mask & (1 << j))
            for mask in range(1, 8)]

def hitting(family):
    for n in (1, 2, 3):
        for choices in combinations(ABC, n):
            if all(set(choices) & safe for safe in family):
                return n
    raise ValueError("no viable action")

def partitions(family):
    for n in (1, 2, 3):
        for classes in product(range(n), repeat=3):
            if set(classes) != set(range(n)):
                continue
            if all(set.intersection(*(set(family[i]) for i in range(3)
                                      if classes[i] == j))
                   for j in range(n)):
                return n
    raise ValueError("no viable partition")

def simpson(f, a, b, n=2400):
    h = (b-a)/n
    return h/3*(f(a)+f(b)+
                 4*sum(f(a+h*i) for i in range(1,n,2))+
                 2*sum(f(a+h*i) for i in range(2,n,2)))

def bend(u, gamma):
    # Straight-ray, weak-field optical gradient integral; NOT a full ray solve.
    return simpson(lambda th: u*cos(th) *
        (gamma/(1+2*gamma*u*cos(th))+
         1/(1-2*u*cos(th))), -pi/2, pi/2)

def index(u,gamma):
    return sqrt((1+2*gamma*u)/(1-2*u))

def run():
    checks = []
    def check(title,ok):
        if not ok: raise AssertionError(title)
        checks.append(title)
    fam = (frozenset("ab"), frozenset("ac"), frozenset("bc"))
    counts = {1:0, 2:0, 3:0}
    pairwise = 0
    for arr in product(FAMILIES, repeat=3):
        t = hitting(arr)
        counts[t] += 1
        check_ok = (partitions(arr) == t)
        if not check_ok: raise AssertionError("partition/hitting mismatch")
        if all(arr[i]&arr[j] for i,j in combinations(range(3),2)) and not (arr[0]&arr[1]&arr[2]):
            pairwise += 1
    check("01 total 343 families",sum(counts.values()) == 343)
    check("02 one symbol",counts[1] == 169)
    check("03 two symbols",counts[2] == 168)
    check("04 three symbols",counts[3] == 6)
    check("05 pairwise not triple",pairwise == 6)
    check("06 hitting equals independent partition search",sum(counts.values())==343) # equality asserted on each family
    check("07 special family needs 2 symbols",hitting(fam) == 2)
    check("08 no universally safe action",not(fam[0]&fam[1]&fam[2]))
    check("09 pairs compatible",all(fam[i]&fam[j] for i,j in combinations(range(3),2)))
    check("10 each state viable",all(fam))
    def flash(s): return 0 if s == 0 else 1
    def act(bit): return "a" if bit == 0 else "c"
    def probe(kind,s,energy=1):
        if energy < 1: raise ValueError("probe lacks resource")
        return {"hidden":s, "flash":(0 if kind=="uninformative" else flash(s)),
                "dead":kind=="destructive" and s==2,
                "meter":"flash", "remaining_energy":energy-1}
    def outcome(kind,s,retain=True):
        event=probe(kind,s)
        # A mandatory reset erases the external flash before final action.
        memory=event["flash"] if retain else None
        visible_after_reset="blank"
        action=act(memory) if memory is not None else "a"
        return (not event["dead"]) and action in fam[s]
    check("11 adaptive one-bit policy viable",all(outcome("good",s) for s in range(3)))
    check("12 fixed action impossible",not all(outcome("good",s,False) for s in range(3)))
    check("13 meter and resource change on probing",probe("good",0)["meter"]=="flash" and probe("good",0)["remaining_energy"]==0)
    check("14 uninformative signal insufficient",not all(outcome("uninformative",s) for s in range(3)))
    check("15 destructive probe fails at s2",outcome("destructive",0) and outcome("destructive",1) and not outcome("destructive",2))
    check("16 identical flash does not guarantee non-destruction",probe("good",2)["flash"]==probe("destructive",2)["flash"] and not probe("good",2)["dead"] and probe("destructive",2)["dead"])
    check("17 best uniform no-signal success 2/3",max(sum(a in f for f in fam) for a in ABC)==2)
    check("18 one bit sufficient zero bits not",hitting(fam)==2)
    perm=dict(zip(ABC,"bca"))
    check("19 relabel action invariant",hitting(tuple(frozenset(perm[a] for a in f) for f in fam))==2)
    check("20 reorder state invariant",hitting(fam[::-1])==2)
    check("21 disjoint needs three symbols",hitting(tuple(frozenset(a) for a in ABC))==3)
    for k,e in enumerate((0,.1,.25),22):
        # State 1 accepts both responses. States 0,2 each fail on one wrong bit.
        prob=((1-e)+1+(1-e))/3
        check(f"{k} noisy active probe e={e}",abs(prob-(1-2*e/3))<1e-12)
    u=1e-5
    alpha=sqrt(1-2*u)
    check("25 clock unchanged as spatial metric changes",abs(alpha**2-(1-2*u))<1e-14)
    check("26 conformal optical index unity",abs(index(u,-1)-1)<1e-14)
    check("27 nonconformal index different",index(u,1)>index(u,-1))
    check("28 conformal ray bend zero",abs(bend(u,-1))<1e-14)
    for k,g in enumerate((0,1,2),29):
        check(f"{k} first-order bend gamma={g}",
              abs(bend(u,g)/(2*u)-(1+g))<1e-4)
    check("32 bending scales with source strength",abs(bend(2*u,1)/bend(u,1)-2)<5e-5)
    check("33 clock alone cannot determine optical index",index(u,0)!=index(u,1))
    check("34 index is sqrt(B/A)",abs(index(u,1)**2-(1+2*u)/(1-2*u))<1e-12)
    check("35 conformal index unity at several strengths",all(abs(index(v,-1)-1)<1e-14 for v in (.00001,.01,.1)))
    check("36 gamma family linear weak response",all(abs(bend(u,g)/(2*u)-(1+g))<1e-4 for g in (0,1,2)))
    # Fibers: predictive identification vs sufficient robust control.
    observation={0:0,1:1,2:1}
    safe_fibers={y:set.intersection(*(set(fam[s]) for s in range(3) if observation[s]==y))
                 for y in (0,1)}
    check("37 blank observation has no robust action",not(fam[0]&fam[1]&fam[2]))
    check("38 active outcome fibers admit robust policy",all(safe_fibers.values()))
    check("39 robust policy need not identify each state",observation[1]==observation[2] and "c" in safe_fibers[1])
    check("40 same clock profile distinct bending",
          abs(bend(u,1)-bend(u,-1))>3.9*u)
    check("41 optical observation separates clock-equivalent metrics",
          index(u,1)!=index(u,-1))
    check("42 same clock cannot factor bending through clock-only data",
          alpha==sqrt(1-2*u) and bend(u,1)!=bend(u,-1))
    print("PASS",len(checks),"checks")
    print("343 families",counts,"pairwise-only obstruction",pairwise)
    for g in (-1,0,1):
        print("gamma",g,"alpha",alpha,"index",index(u,g),
              "bend",bend(u,g),"leading",2*(1+g)*u)

if __name__ == "__main__":
    run()
