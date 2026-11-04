#!/usr/bin/env python3
"""Egil R65: source-aware, holdout-checked *inquiry policy* in a fixed repertoire.

Martin GTRCM -> Alda source correction -> Andreas intervention/baseline ->
Kime R37 -> Egil R59-R64. A learner sees only its chosen PROBE outputs,
not the simulator's underlying world. It does NOT know the CTMC sign,
full-parity distinction, or Kime's generator. It DOES receive two named,
physically prepared epochs and a PREDEFINED finite menu of contacts,
including a possible source-verified same-event join. This is not
autonomous birth of an unprecedented physical contact and not GEN.

Standard Python only. Reproducible seeded simulation and independent
heldout permutation test for the chosen action.
"""
from math import exp, log2
from random import Random

N=3
TIMES=(.10,.15,.20)
TRAIN=30000
HOLDOUT=30000
SEED=20261104

def parity(x):
    return x.bit_count()&1

def world_distribution(sign):
    moments=[1.]
    for mask in range(1,8):
        latest=max(t for i,t in enumerate(TIMES) if mask&(1<<i))
        moments.append(exp(-8*latest+(sign*4*min(TIMES) if mask==7 else 0)))
    dist=[sum((1-2*parity(mask&x))*v
              for mask,v in enumerate(moments))/8
          for x in range(8)]
    assert all(v>0 for v in dist) and abs(sum(dist)-1)<1e-13
    return dist

def draw_worlds(sign,num,rng):
    p=world_distribution(sign)
    import bisect
    cum=[];s=0.
    for v in p:
        s+=v;cum.append(s)
    return [bisect.bisect(cum,rng.random()) for _ in range(num)]

def event_stream(sign,num,rng,tag):
    # Source lineage is represented by unique tokens independent of value.
    originals=draw_worlds(sign,num,rng)
    mismatched=draw_worlds(sign,num,rng)
    return [(f"{tag}:{i}",a,b) for i,(a,b) in enumerate(
            zip(originals,mismatched))]

def repertoire():
    return tuple([f"proper_{mask}" for mask in range(1,7)]+
                 ["verified_joint","wrong_event_join","duplicate_source"])

def probe(name,event):
    event_id,a,unmatched=event
    if name.startswith("proper_"):
        return a&int(name.split("_")[1])
    if name=="verified_joint":
        # All three source records are linked to this exact ONE event.
        return a
    if name=="wrong_event_join":
        # The final bit is from DIFFERENT source token; not a physical join.
        return (a&3)|(unmatched&4)
    if name=="duplicate_source":
        # Two channel labels encode the same physical bit (no new source).
        return (a&3)|((a&1)<<2)
    raise AssertionError(name)

def counts(name,records):
    out=[0]*8
    for item in records:
        out[probe(name,item)]+=1
    assert sum(out)==len(records)
    return out

def js_bits(pa,pb):
    a,b=map(sum,(pa,pb))
    ans=0.
    for x,y in zip(pa,pb):
        p=x/a;q=y/b
        m=(p+q)/2
        if p:ans+=p*log2(p/m)/2
        if q:ans+=q*log2(q/m)/2
    return ans

def total_variation(pa,pb):
    a,b=map(sum,(pa,pb))
    return .5*sum(abs(x/a-y/b) for x,y in zip(pa,pb))

def test_permutation(held_old,held_new,rng,repeats=399):
    """Randomization p upper bound with add-one correction, fixed action.

    The action is selected ONLY on different training data.
    Permute epoch labels on heldout whole-event records with no refitting.
    """
    observed=js_bits(held_old,held_new)
    population=([v for i,c in enumerate(held_old) for v in [i]*c]+
                [v for i,c in enumerate(held_new) for v in [i]*c])
    n=len(held_old)*0+sum(held_old)
    assert len(population)==2*n
    exceeds=0
    for _ in range(repeats):
        rng.shuffle(population)
        a=[0]*8;b=[0]*8
        for x in population[:n]:a[x]+=1
        for x in population[n:]:b[x]+=1
        exceeds+=js_bits(a,b)>=observed
    return observed,(exceeds+1)/(repeats+1),exceeds

def audit_null(rng,cost):
    # Control: NO actual law change, and the same freedom to select a probe.
    # Selection uses only training; independent holdout tests abstention.
    aa=event_stream(1,TRAIN,rng,"null_train_old")
    bb=event_stream(1,TRAIN,rng,"null_train_new")
    ah=event_stream(1,HOLDOUT,rng,"null_holdout_old")
    bh=event_stream(1,HOLDOUT,rng,"null_holdout_new")
    scores={key:js_bits(counts(key,aa),counts(key,bb))-cost[key]
            for key in repertoire()}
    chosen=max(scores,key=scores.get)
    if scores[chosen]<=0:
        return chosen,scores[chosen],0.,1.,"ABSTAIN BEFORE HOLDOUT"
    held, p, _ = test_permutation(counts(chosen,ah),counts(chosen,bh),rng)
    # Fixed p<=.01 test on a separate holdout from model selection.
    decision="FALSE POSITIVE" if p<=.01 else "ABSTAIN AFTER HOLDOUT"
    return chosen,scores[chosen],held,p,decision

def main():
    rng=Random(SEED)
    oldtrain=event_stream(1,TRAIN,rng,"training_old")
    newtrain=event_stream(-1,TRAIN,rng,"training_new")
    oldtest=event_stream(1,HOLDOUT,rng,"holdout_old")
    newtest=event_stream(-1,HOLDOUT,rng,"holdout_new")
    # Costs are CHOSEN, not a value extracted from GTRCM/physics.
    cost={name:(.001 if name=="verified_joint" else
                .0008 if name in ("wrong_event_join","duplicate_source")
                else .00001)
          for name in repertoire()}
    scores={}
    for name in repertoire():
        a=counts(name,oldtrain);b=counts(name,newtrain)
        scores[name]=js_bits(a,b)-cost[name]
    winner=max(scores,key=scores.get)
    assert winner=="verified_joint",scores
    # An unnamed distribution-change detector chooses the contact,
    # WITHOUT a model predicting that parity is the special observable.
    # It DOES know which candidate physical contacts it can request.
    print("Candidate train JS minus predefined contact cost:")
    for name in sorted(scores,key=scores.get,reverse=True):
        print(f"  {name:>18}: {scores[name]:.8f} bits")
    print("Chosen new physical inquiry contact:",winner)
    test_old=counts(winner,oldtest);test_new=counts(winner,newtest)
    held_js,p,exceed=test_permutation(test_old,test_new,rng)
    tv=total_variation(test_old,test_new)
    print(f"HOLDOUT winner n={HOLDOUT} + {HOLDOUT}: "
          f"JS={held_js:.8f} bits, TV={tv:.8f}, "
          f"permutation corrected p={p:.5f} ({exceed} exceedances)")
    assert p<=.005 and tv>.06
    # Local-only access remains blind in the finite sample sense: no
    # high-scoring local or mispaired probes. Their likelihood remains
    # equal at the population level (R64), not exactly in finite data.
    for name in repertoire():
        if name!=winner:
            tr=js_bits(counts(name,oldtrain),counts(name,newtrain))
            assert tr<.0008,(name,tr)
    nullname,nulltrain,nullheld,nullp,nulldecision=audit_null(rng,cost)
    print(f"NULL no law change: selected={nullname}, train adjusted "
          f"JS={nulltrain:.8f}, heldout JS={nullheld:.8f}, "
          f"p={nullp:.5f}, decision={nulldecision}")
    assert nulldecision.startswith("ABSTAIN"), (
        "False positive occurred in this seeded negative control; report it"
    )
    print("NEG: the meaningful comparison had to be AVAILABLE as a "
          "predefined contact, and an old/new baseline had to be supplied.")
    print("NEG: exploration policy, cost, physical effects and candidate "
          "contact birth were not generated from P0 or P1a.")
    print("ALL R65 CHECKS PASS")

if __name__=="__main__":
    main()
