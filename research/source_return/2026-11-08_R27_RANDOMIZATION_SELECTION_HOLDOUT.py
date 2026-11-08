#!/usr/bin/env python3
"""R27 source-return holdout: selective witness sampling breaks naive randomization p-values.
All 2^8 paired assignment schedules enumerated, no live Core or network actions.
REP/NEG: this is a constructed sharp-null test, not a production error estimate.
"""
from itertools import product
from math import comb
from fractions import Fraction
from collections import Counter
import json

N=8
A,B="motor_0.5","motor_1.5"
LIGHT,TONE="light","tone"

def assigned_pairs(bits):
    # Under the sharp null, time/slot (not action) determines the response.
    return [((A,LIGHT),(B,TONE)) if b else ((B,LIGHT),(A,TONE)) for b in bits]

def analyze(bits, policy):
    pairs=assigned_pairs(bits)
    if policy=="complete":
        visible=[True]*N
    elif policy=="precommitted":
        visible=[i<6 for i in range(N)]  # fixed before assignment
    elif policy=="selective":
        # Missingness is POST-treatment: only retain pairs with favorable assignment.
        visible=[bool(b) for b in bits]
    else: raise ValueError(policy)
    obs=[p for p,seen in zip(pairs,visible) if seen]
    k=len(obs)
    # For complete observed pairs, count wins of A over B.
    wins=0
    for p in obs:
        effects={arm:eff for arm,eff in p}
        wins += effects[A]==LIGHT and effects[B]==TONE
    assert wins==sum(bool(b) for b,seen in zip(bits,visible) if seen)
    # Sharp-null randomization tail, incorrectly conditional on selection
    # when policy=selective. For precommitted/complete it is valid.
    naive_p=Fraction(sum(comb(k,j) for j in range(wins,k+1)),2**k)
    # Worst-case completed assigned-arm contrast: each missing pair
    # can favor B by one; observed pair contributes +1 or -1.
    lower=Fraction(2*wins-k-(N-k),N)
    upper=Fraction(2*wins-k+(N-k),N)
    return {"observed_pairs":k,"wins":wins,"naive_p":naive_p,
            "lower":lower,"upper":upper,
            "flag":naive_p<=Fraction(1,20) and lower>0}

def run():
    outcomes={}
    for policy in ("complete","precommitted","selective"):
        rows=[analyze(bits,policy) for bits in product((0,1),repeat=N)]
        count=sum(r["flag"] for r in rows)
        outcomes[policy]={
            "flagged":count,"schedules":2**N,
            "rate":str(Fraction(count,2**N)),
            "by_observed_pairs":dict(sorted(Counter(r["observed_pairs"] for r in rows).items())),
            "example":next(({"bits":"".join(map(str,bits)),
                             "observed_pairs":r["observed_pairs"],
                             "naive_p":str(r["naive_p"]),
                             "sharp_lower":str(r["lower"]),
                             "sharp_upper":str(r["upper"])}
                          for bits,r in zip(product((0,1),repeat=N),rows) if r["flag"]),None)
        }
    # Independently derived binomial counts; no randomness in the enumeration.
    assert outcomes["complete"]["flagged"]==comb(8,7)+comb(8,8)==9
    assert outcomes["precommitted"]["flagged"]==4  # 4 choices for 2 unobserved bits
    assert outcomes["selective"]["flagged"]==sum(comb(8,k) for k in range(5,9))==93
    assert outcomes["selective"]["rate"]=="93/256"
    assert outcomes["precommitted"]["rate"]=="1/64"
    assert outcomes["complete"]["rate"]=="9/256"
    # Positive control: real motor causation, all 8 pairs visible.
    # All pairs have A->LIGHT, B->TONE regardless of slot order.
    causal_p=Fraction(1,2**N)
    result={
      "date":"2026-11-08",
      "question":"Can outcome-dependent witness inclusion invalidate both robust contrast bounds and a naive exact randomization test under a true sharp null?",
      "design":"8 paired assignments, exhaustive 256 schedules, slot-driven sharp null: first slot light, second tone; within pair exactly one A and one B",
      "one_sided_alpha":"1/20",
      "worlds":outcomes,
      "causal_positive_control":{"observed_pairs":8,"contrast":"1","one_sided_p":str(causal_p)},
      "meaning":"Post-assignment selection invalidates conditioning on observed pairs: under a true sharp null, a naive paired randomization p<=0.05 and sharp completed-arm contrast lower>0 co-occur for 93/256 schedules. Precommitting missingness reduces this to 1/64 for the specified two missing blocks.",
      "limitations":"Constructed adversarial missingness and deterministic clock null, not empirical failure rate. Complete-data randomization p is exact; selected-data naive p is NOT valid. Sharp bounds cover assigned-arm outcomes, not individual causal effects.",
      "passed":True
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":run()
