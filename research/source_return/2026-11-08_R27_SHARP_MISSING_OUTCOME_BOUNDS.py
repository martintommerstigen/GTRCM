#!/usr/bin/env python3
"""Eik source-return 2026-11-08: sharp missing-outcome bounds for R27.
Isolated synthetic SQLite Core/Skin tests; no live transport or production DB.
This bounds *observed assigned-arm response contrasts*, not a causal ATE.
"""
from __future__ import annotations
import importlib.util, itertools, json
from fractions import Fraction
from pathlib import Path

SOURCE=Path("/tmp/eik_r27_selective_witness_2026_11_08.py")
spec=importlib.util.spec_from_file_location("eik_prior_selection",SOURCE)
prior=importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
LIGHT="simulated_light_state"

def bounds(schedule, effects):
    assert len(schedule)==len(effects)==16
    d={}
    for arm in (0.5,1.5):
        idx=[i for i,x in enumerate(schedule) if x==arm]
        n=len(idx)
        assert n==8, (arm,n)
        seen=[effects[i] for i in idx if effects[i] is not None]
        yes=sum(x==LIGHT for x in seen)
        missing=n-len(seen)
        d[arm]=(Fraction(yes,n),Fraction(yes+missing,n),yes,missing,n)
    lo=d[0.5][0]-d[1.5][1]
    hi=d[0.5][1]-d[1.5][0]
    return lo,hi,d

def exact_extrema(schedule,effects):
    miss=[i for i,x in enumerate(effects) if x is None]
    assert len(miss)<=8
    vals=[]
    for assignment in itertools.product((LIGHT,"simulated_tone_pulse"),repeat=len(miss)):
        completed=list(effects)
        for i,x in zip(miss,assignment): completed[i]=x
        a=sum(x==LIGHT for s,x in zip(schedule,completed) if s==0.5)
        b=sum(x==LIGHT for s,x in zip(schedule,completed) if s==1.5)
        vals.append(Fraction(a-b,8))
    return min(vals),max(vals),len(vals)

def format_result(schedule,effects):
    lo,hi,d=bounds(schedule,effects)
    assert (lo,hi)==exact_extrema(schedule,effects)[:2]
    return {"lower":str(lo),"upper":str(hi),
            "missing_per_arm":{str(k):v[3] for k,v in d.items()},
            "robust_positive":lo>0,
            "possible_zero":lo<=0<=hi,
            "completions_checked":exact_extrema(schedule,effects)[2]}

def main():
    rows=[]
    for seed in range(16):
        causal=prior.run("causal",seed)
        null=prior.run("clock_null",seed)
        selected=prior.run("clock_null",seed,selective=True)
        assert causal["schedule"]==null["schedule"]==selected["schedule"]
        s=causal["schedule"]
        full_c=format_result(s,causal["observed_effects"])
        full_n=format_result(s,null["observed_effects"])
        selective_n=format_result(s,selected["observed_effects"])
        # Two entire predesignated blocks withheld, independent of motor/outcome.
        # Four missing outcomes, two in each assigned arm.
        partial=list(causal["observed_effects"])
        for i in (0,1,8,9): partial[i]=None
        partial_c=format_result(s,partial)
        assert (full_c["lower"],full_c["upper"])==("1","1")
        assert (full_n["lower"],full_n["upper"])==("0","0")
        assert (selective_n["lower"],selective_n["upper"])==("0","1")
        assert (partial_c["lower"],partial_c["upper"])==("1/2","1")
        assert not selective_n["robust_positive"] and partial_c["robust_positive"]
        assert selected["ready_r27_complete_case"] is True
        assert causal["ready_r27_complete_case"] is True
        assert null["ready_r27_complete_case"] is False
        rows.append((full_c,full_n,selective_n,partial_c))
    result={
      "date":"2026-11-08",
      "source":str(SOURCE),
      "seeds":len(rows),"contacts_per_case":16,
      "full_causal":rows[0][0],"full_clock_null":rows[0][1],
      "selected_clock_null":rows[0][2],"partially_missing_causal":rows[0][3],
      "robust_positive_counts":{"full_causal":sum(x[0]["robust_positive"] for x in rows),
        "full_clock_null":sum(x[1]["robust_positive"] for x in rows),
        "selected_clock_null":sum(x[2]["robust_positive"] for x in rows),
        "partially_missing_causal":sum(x[3]["robust_positive"] for x in rows)},
      "negative_control":"R27 complete-case rule returns ready in all selected clock-null runs, whereas full-denominator lower bound is zero.",
      "meaning":"Sharp deterministic missing-outcome bounds for assigned-arm response difference; nonzero interval lower bound is necessary but not sufficient for causal control. Randomization inference and independent environment checks remain OPEN.",
      "limitations":"Synthetic deterministic outcomes, four post-hoc suppressed causal outcomes (preselected blocks), selection mechanism adversarial in null, R27 test subclass not production; no model-weight or consciousness inference.",
      "passed":True}
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
