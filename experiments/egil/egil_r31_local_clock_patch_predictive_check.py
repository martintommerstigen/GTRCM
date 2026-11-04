#!/usr/bin/env python3
"""Egil R31: retrospective alternate-clock reconstruction in public data.

For each EXACT repeated reported entropy-time tau with >=3 lab-time rows,
fit a straight line of measured width sigma against independently reported
center phi using FIRST AND LAST rows ONLY. Predict the middle row (withheld
from fitting). Compare to constant-from-endpoints tau-only baseline.

This is exploratory and selected after inspecting the dataset; it is NOT an
independent preregistered prediction, nor a proposed universal sigma(phi)
law. The local phase proxy phi may fail to be monotone or accurately resolved.
"""
from pathlib import Path
from collections import defaultdict
import json
from egil_r27_real_cold_atom_clock import FILES,load

def run(folder):
    predictions=[]
    for setting in FILES:
        rows,_=load(folder,setting,False)
        by_tau=defaultdict(list)
        for row in rows: by_tau[row['tau']].append(row)
        for tau,group in by_tau.items():
            if len(group)!=3: continue
            a,m,b=sorted(group,key=lambda x:x['t'])
            dphi=float(b['phi']-a['phi'])
            if dphi==0 or float(m['sigma'])==0: continue
            fraction=float(m['phi']-a['phi'])/dphi
            prediction=float(a['sigma']) + fraction*float(b['sigma']-a['sigma'])
            naive=(float(a['sigma'])+float(b['sigma']))/2
            actual=float(m['sigma'])
            predictions.append({
               'V':setting,'tau':str(tau),'t_abc':[float(x['t']) for x in (a,m,b)],
               'local_phi_fraction':fraction,
               'phi_monotone_for_this_triplet':0<=fraction<=1,
               'sigma_observed':actual,
               'sigma_phi_clock_prediction':prediction,
               'sigma_tau_only_constant_baseline':naive,
               'relative_error_phi_clock':abs(prediction-actual)/abs(actual),
               'relative_error_tau_only_baseline':abs(naive-actual)/abs(actual)
            })
    assert len(predictions)>=7
    x=next(z for z in predictions if z['V']=='V06' and z['t_abc']==[40.,42.,44.])
    assert x['phi_monotone_for_this_triplet']
    assert x['relative_error_phi_clock']<.01
    assert x['relative_error_tau_only_baseline']>.20
    failures=[z for z in predictions if z['relative_error_phi_clock']>.10]
    assert failures
    return {'status':'PASS','n_tested_triplets':len(predictions),
            'selected_V06_40_42_44':x,
            'number_phi_interpolation_errors_above_10pct':len(failures),
            'all_triplets':predictions,
            'interpretation':'one locally successful alternate-clock chart does not make phi a universal time or sigma a single-valued function of phi',
            'limitations':'retrospective model and triplet selection; published clocks rounded/clipped; width/position errors correlated and ~5% figures rough; no fundamental time law'}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--data-dir',default='/tmp/gtrcm_egil_R27_empiri')
    a=p.parse_args()
    print(json.dumps(run(Path(a.data_dir)),indent=2,ensure_ascii=False))
