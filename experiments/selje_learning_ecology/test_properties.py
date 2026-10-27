#!/usr/bin/env python3
"""No-network regression/property checks for the Selje benchmark.
Run after needs_mentoring_gpu.py and needs_feedback_robustness.py.
"""
import json
from pathlib import Path
import numpy as np
from needs_mentoring_gpu import exact_no_feedback_counterexample

HERE=Path(__file__).resolve().parent

def check():
    assert exact_no_feedback_counterexample(), "paired indistinguishable worlds"
    d=json.loads((HERE/"needs_mentoring_result.json").read_text())
    rel=d["relationships"]
    def get(s,m): return rel[s]["scores"][m]["mean"]
    assert all(abs(get("ambiguous",m)-.5)<1e-6 for m in rel["ambiguous"]["scores"])
    assert get("aligned","full_history")>.83
    assert get("discordant","full_history")>.83
    assert get("late_alignment_break","full_history")<.20
    assert get("late_alignment_break","recent_080")>.74
    assert get("late_alignment_repair","hazard_filter")>.75
    g=d["group_specific"]["0.1"]["futures"]
    assert g["rare_need"]["group_history"]["score_or_success_rate"]>.75
    assert g["rare_need"]["global_history"]["score_or_success_rate"]<.35
    # Model abstention must NEVER be evaluated as normal conditional accuracy.
    assert g["rare_need"]["refuse_without_evidence"]["action_coverage"]<1.0
    rb=json.loads((HERE/"needs_feedback_robustness_result.json").read_text())
    assert len(rb["results"])==64
    def r(regime,feedback,noise,method):
        return rb["results"][f"{regime}/feedback={feedback}/noise={noise}"]["means"][method]
    assert abs(r("opposite",0.0,0.2,"cumulative")-.15)<1e-5
    assert r("opposite",0.05,0.2,"cumulative")>.60
    assert r("late_reversal",1.0,0.2,"decay_080")>.7
    assert r("late_reversal",1.0,0.48,"decay_080")<.6
    assert r("late_reversal",0.05,0.2,"decay_080")<.6
    curriculum=json.loads((HERE/"curriculum_cost_result.json").read_text())
    school=curriculum["scenarios"]["both_need_independent_adaptation/noise=0.2"]["allocations"]
    common_best=max(range(9),key=lambda i:school[str(i)]["future"]["mostly_common"]["mean"])
    rare_best=max(range(9),key=lambda i:school[str(i)]["future"]["mostly_rare"]["mean"])
    assert common_best==1 and rare_best==7, (common_best,rare_best)
    assert school["1"]["future"]["mostly_common"]["mean"] > school["7"]["future"]["mostly_common"]["mean"]
    assert school["7"]["future"]["mostly_rare"]["mean"] > school["1"]["future"]["mostly_rare"]["mean"]
    print("PASS synthetic benchmark invariants and negative controls")
if __name__=="__main__":check()
