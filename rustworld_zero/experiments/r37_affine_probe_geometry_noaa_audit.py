#!/usr/bin/env python3
"""Roger R37: algebraic identifiability is not physical law discovery.

Re-evaluate R36's *real, frozen, SHA-checked* NOAA Kp source (62 observations)
across seven non-overlapping 8-slot windows. Evaluate every 4-probe basis of
the assumed affine Boolean family and all 256 possible 8-bit response tables.
Model uniqueness after 4 linearly independent probes is algebraically GUAR-
ANTEED, irrespective of whether nature obeys any affine law.

Status: GTRCM REP/DEM/NEG; no generated physical micro-law or future forecast.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from pathlib import Path
from collections import Counter

THRESHOLD=150
SPECIAL_TRAIN=(0,1,2,4)
SPECIAL_HOLD=(3,5,6,7)
EXPECTED_SHA="6d5484ee2d78e2c75d1421d9938d35b4039d9fc85d7f1c5613d2a1c22848d1bc"

def affine(model:int, x:int)->int:
    return ((model&1) ^ (((model>>1)&1)*(x&1))
        ^ (((model>>2)&1)*((x>>1)&1))
        ^ (((model>>3)&1)*((x>>2)&1)))

def candidates(bits:list[int], train:tuple[int,...])->list[int]:
    return [m for m in range(16) if all(affine(m,p)==bits[p] for p in train)]

def rank_gf2(rows):
    xs=[int(1 | ((p&1)<<1) | ((p&2)<<1) | ((p&4)<<1)) for p in rows]
    rank=0
    for col in range(4):
        found=next((i for i in range(rank,len(xs)) if xs[i]&(1<<col)),None)
        if found is None:continue
        xs[rank],xs[found]=xs[found],xs[rank]
        for j in range(len(xs)):
            if j!=rank and (xs[j]&(1<<col)):xs[j]^=xs[rank]
        rank+=1
    return rank

def inspect(raw:bytes)->dict:
    if hashlib.sha256(raw).hexdigest()!=EXPECTED_SHA:
        raise AssertionError("R37 refuses unverified or altered raw NOAA publication")
    doc=json.loads(raw)
    if not isinstance(doc,list) or len(doc)!=62:
        raise AssertionError("unexpected frozen NOAA publication")
    windows=[doc[i:i+8] for i in range(6,62,8)] # 7 non-overlapping 8-event windows, latest 56
    assert len(windows)==7 and all(len(w)==8 for w in windows)
    possible=tuple(itertools.combinations(range(8),4))
    bases=[x for x in possible if rank_gf2(x)==4]
    assert SPECIAL_TRAIN in bases
    assert len(bases)>0
    # Exhaustive 2^8 truth tables: any affine BASIS of four independent
    # query coordinates has precisely ONE affine interpolant by construction.
    interpolation_checks=0
    for mask in range(256):
        y=[(mask>>p)&1 for p in range(8)]
        for probes in bases:
            assert len(candidates(y,probes))==1,(mask,probes)
            interpolation_checks+=1

    scores=[]
    all_special=0;all_majority=0;all_full_fit=0
    for ix,window in enumerate(windows):
        ys=[int(round(r["Kp"]*100)>=THRESHOLD) for r in window]
        picked=candidates(ys,SPECIAL_TRAIN)
        assert len(picked)==1
        model=picked[0]
        held_correct=sum(affine(model,p)==ys[p] for p in SPECIAL_HOLD)
        majority=int(sum(ys[p] for p in SPECIAL_TRAIN)>2)  # ties predict 0
        naive_correct=sum(majority==ys[p] for p in SPECIAL_HOLD)
        best_error=min(sum(affine(m,p)!=ys[p] for p in range(8)) for m in range(16))
        exact=best_error==0
        # Alternative permitted Core access geometries. Each four-probe
        # basis uniquely interpolates, but heldout performance may differ.
        across_bases=[]
        for q in bases:
            model_q=candidates(ys,q)[0]
            test=tuple(p for p in range(8) if p not in q)
            across_bases.append(sum(affine(model_q,p)==ys[p] for p in test))
        # Vary only the relationship between heldout physical slots and
        # their *representation labels*; the source samples are unchanged.
        held_obs=[ys[p] for p in SPECIAL_HOLD]
        held_predictions=[affine(model,p) for p in SPECIAL_HOLD]
        relabel_scores=[sum(int(a==b) for a,b in zip(held_predictions,permutation))
              for permutation in itertools.permutations(held_obs)]
        assert len(relabel_scores)==24

        scores.append({
           "window":ix,
           "start_utc":window[0]["time_tag"],
           "last_utc":window[-1]["time_tag"],
           "actual_kp":[r["Kp"] for r in window],
           "represented_bits":"".join(map(str,ys)),
           "affine_4_train_unique_by_design":True,
           "special_basis_heldout_correct_of_4":held_correct,
           "constant_majority_heldout_correct_of_4":naive_correct,
           "best_affine_full_8_mismatches":best_error,
           "any_affine_full_fit":exact,
           "all_basis_heldout_score_min":min(across_bases),
           "all_basis_heldout_score_max":max(across_bases),
           "all_basis_heldout_score_mean":round(sum(across_bases)/len(across_bases),5),
           "fixed_training_heldout_encoding_permutation_min":min(relabel_scores),
           "fixed_training_heldout_encoding_permutation_max":max(relabel_scores),
        })
        all_special+=held_correct
        all_majority+=naive_correct
        all_full_fit+=int(exact)
    assert all_special==14 and all_majority==17
    assert all_full_fit==2
    assert scores[-1]["special_basis_heldout_correct_of_4"]==1
    assert scores[-1]["fixed_training_heldout_encoding_permutation_min"]==1
    assert scores[-1]["fixed_training_heldout_encoding_permutation_max"]==3
    return {
      "status":"REP/DEM/NEG: no physical law GEN",
      "source_sha256":EXPECTED_SHA,
      "total_source_rows":62,
      "used_nonoverlapping_three_hour_windows":7,
      "total_physical_historical_observations":56,
      "predeclared_binary_transform":"Kp >= 1.50",
      "all_four_probe_subsets":len(possible),
      "invertible_affine_four_probe_bases":len(bases),
      "all_256_binary_response_functions_checked":256,
      "uniqueness_assertions_on_basis_samples":interpolation_checks,
      "core_four_probe_uniqueness_is_guaranteed_by_algebra":True,
      "special_probe_holdout_correct":all_special,
      "special_probe_holdout_total":28,
      "constant_majority_holdout_correct":all_majority,
      "constant_majority_holdout_total":28,
      "full_window_affine_exact_fit":all_full_fit,
      "full_window_affine_not_exact_fit":7-all_full_fit,
      "last_window_fixed_data_holdout_score_under_relabeling":[1,3],
      "caveats":[
         "historical within-one-publication comparisons, NOT forward chronological forecast",
         "seven windows share an upstream NOAA product and cannot be treated as independent instruments",
         "choosing a binary coding for time slots has no demonstrated physical invariance",
         "small descriptive test; 14/28 vs 17/28 is not inferential proof of systematic superiority",
         "a unique interpolating model is mathematical algebra, not source reality"
      ],
      "windows":scores
    }

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--raw",type=Path,required=True)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    report=inspect(args.raw.read_bytes())
    content=json.dumps(report,indent=2,sort_keys=True,ensure_ascii=False)+"\n"
    if args.out:
        with args.out.open("x",encoding="utf8") as f:f.write(content)
    print(content)
    print("R37 ALL SOURCE-CHECKED IDENTIFIABILITY AND HOLDOUT AUDITS PASS")
if __name__=="__main__":
    main()