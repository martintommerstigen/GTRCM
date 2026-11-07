#!/usr/bin/env python3
"""Riss R12 - post-lock experimental audit of pion and kaon ratios.

Run next to riss_r12_leptonic_ratio_prediction.py (locked before kaon lookup).
This file intentionally contains OBSERVED branching ratios and is never imported
by the prediction-only module.

Experiments:
NA62 2013 R_K=(2.488+/-0.010)*10^-5
  https://doi.org/10.1016/j.physletb.2013.01.037
PIENU, cited PIONEER 2026 R_pi=1.2344(23)(19)*10^-4
  https://pioneer.triumf.ca/
Theory context: Cirigliano & Rosell, R_K^SM=(2.477+/-0.001)*10^-5,
  cited https://agenda.infn.it/event/50498/contributions/288100/attachments/147616/225451/RK_at_NA62.pdf
This is NOT a statistically blind test; both experimental values had been
publicly available well before the current ChatGPT model was trained.
"""
import math
from riss_r12_leptonic_ratio_prediction import Inputs, derived_predictions

OBS_K=2.488e-5
OBS_K_SIGMA=0.010e-5
OBS_PI=1.2344e-4
OBS_PI_SIGMA=math.hypot(0.0023,0.0019)*1e-4
REFERENCE_SM_K=2.477e-5


def relative_deviation(predicted,measured):
    return (predicted/measured-1)*100.0


def main():
    p=derived_predictions(Inputs())
    print('TIMELINE: model code and prediction manifest committed before looking up measured kaon R_K.')
    print('This is archive retrieval holdout, NOT new independent prospective prediction.')
    print('Observable check: radiative-inclusive kaon and pion e/mu modes, with finite radiative corrections omitted in this simplified model.')
    print()
    for name,obs,uncert in [('K',OBS_K,OBS_K_SIGMA),('pi',OBS_PI,OBS_PI_SIGMA)]:
        tree=p['R_'+name+'_tree']
        ll=p['R_'+name+'_LL']
        print(f'{name}: measured {obs:.9e} +/- {uncert:.2e}; tree {tree:.9e}; leading-log {ll:.9e}')
        print(f'  tree signed relative deviation {relative_deviation(tree,obs):+.5f}%, leading-log {relative_deviation(ll,obs):+.5f}%')
    print('K full SM benchmark (not fitted to R12):',REFERENCE_SM_K)
    print('R12 leading log vs full SM benchmark %:',relative_deviation(p['R_K_LL'],REFERENCE_SM_K))
    double_obs=OBS_K/OBS_PI
    print('Observed double ratio R_K/R_pi:',double_obs)
    print('Model double ratio:',p['double_ratio_tree'])
    print('Double-ratio signed relative deviation %:',relative_deviation(p['double_ratio_tree'],double_obs))
    print('Diagnostic g_e/g_mu if interpreting K LL mismatch as coupling alone (NOT legitimate due omitted corrections):',math.sqrt(OBS_K/p['R_K_LL']))
    print()
    checks={
        'prelocked K leading-log within 1% of measured': abs(relative_deviation(p['R_K_LL'],OBS_K)) < 1.0,
        'prelocked double ratio within 2% measured': abs(relative_deviation(p['double_ratio_tree'],double_obs)) < 2.0,
        'leading log improves over tree for K': abs(p['R_K_LL']-OBS_K)<abs(p['R_K_tree']-OBS_K),
        'leading log improves over tree for pi': abs(p['R_pi_LL']-OBS_PI)<abs(p['R_pi_tree']-OBS_PI),
        'K leading-log not claimed exactly equal to measured': not math.isclose(p['R_K_LL'],OBS_K,rel_tol=1e-5),
        'pion leading-log not claimed exactly equal to measured': not math.isclose(p['R_pi_LL'],OBS_PI,rel_tol=1e-5),
        'helicity-unsuppressed toy strongly falsified K': p['R_K_unsuppressed_toy']/OBS_K > 10000,
        'helicity-unsuppressed toy strongly falsified pi': p['R_pi_unsuppressed_toy']/OBS_PI > 10000,
    }
    for k,v in checks.items():
        print(('PASS' if v else 'FAIL')+': '+k)
    if not all(checks.values()):raise AssertionError('At least one predeclared/diagnostic check failed')
    print(f'POST-LOOKUP AUDIT: {len(checks)}/{len(checks)} PASS; NO NEW FUNDAMENTAL THEORY CLAIM')

if __name__=='__main__':main()
```