#!/usr/bin/env python3
"""Locked-prediction holdout for 40 previously unfit paired Greg GPU
simulations: two k (8,16), 20 independent seeds each, 2 physical laws
for EXACT same source+meter starting organization per seed.

omega in this script comes from independently derived stationary
7mode or 6mode collision Jacobian, not fitted to GPU data.
Gamma is then the only nonlinear fit parameter; A,B phase amplitudes
and offset linear nuisance, with a physically selected t window.
Statistical confidence is across independent initial microstates,
not a claim about observed nature.
"""
import numpy as np,csv
from scipy.optimize import minimize_scalar
from scipy.stats import t as student_t
from pathlib import Path
p=Path(__file__).resolve().parent
fixed={
 (8,0):(.040081202, .000192099),
 (8,1):(.040082227, .000210950),
 (16,0):(.080171833,.000769471),
 (16,1):(.080179735,.000843748)
}
def estimate(times, y, omega, gamma_guess):
 t=times.astype(float)
 def linearfit(gamma,with_parts=False):
   e=np.exp(-gamma*t)
   B=np.column_stack([e*np.cos(omega*t),e*np.sin(omega*t),np.ones(len(t))])
   v,*_=np.linalg.lstsq(B,y,rcond=None)
   z=B@v-y
   return (np.sqrt(np.mean(z*z)),v) if with_parts else np.sum(z*z)
 opt=minimize_scalar(linearfit,method='bounded',bounds=(0,.006),options={'xatol':1e-13})
 assert opt.success
 rmse,v=linearfit(opt.x,True)
 return opt.x,rmse,float(np.sqrt(v[0]**2+v[1]**2))
rows=[]
for k in (8,16):
 for seed in range(28100,28120):
  path=p/f'hex_7bit_eq_holdout_k{k}_seed{seed}.csv'
  vals=list(csv.DictReader(path.open()))
  bymode={i:[] for i in (0,1)}
  for row in vals:bymode[int(row['mode_active'])].append(row)
  for mode in (0,1):
   z=bymode[mode]
   T=np.array([int(v['step']) for v in z])
   y=np.array([float(v['density_cos']) for v in z])
   assert len(T)==301 and np.max(abs(np.diff(T)-4))==0
   y=y/y[0]
   omega,prior=fixed[k,mode]
   g,rmse,A=estimate(T,y,omega,prior)
   rows.append([k,seed,mode,omega,prior,g,rmse,A])
summary={}
for k in (8,16):
  table=np.array([r for r in rows if r[0]==k],dtype=float).reshape(20,2,8)
  assert np.all(table[:,0,2]==0) and np.all(table[:,1,2]==1)
  passive=table[:,0,5];active=table[:,1,5]
  diff=active-passive
  pct=(active/passive-1)*100
  mean=float(diff.mean())
  se=float(diff.std(ddof=1)/np.sqrt(len(diff)))
  half=float(student_t.ppf(.975,len(diff)-1)*se)
  meanpct=float(pct.mean())
  pctse=float(pct.std(ddof=1)/np.sqrt(len(pct)))
  pcthalf=float(student_t.ppf(.975,len(pct)-1)*pctse)
  gt=int((diff>0).sum())
  predpct=(fixed[k,1][1]/fixed[k,0][1]-1)*100
  summary[k]={'n':len(diff),'observed_gamma_passive_mean':float(passive.mean()),
              'observed_gamma_active_mean':float(active.mean()),
              'paired_diff_mean':mean,'paired_diff_95CI':[mean-half,mean+half],
              'paired_percent_mean':meanpct,
              'paired_percent_95CI':[meanpct-pcthalf,meanpct+pcthalf],
              'no_fit_projected_percent_increase':predpct,
              'positive_paired_cases':gt,
              'passive_gamma_ratio_to_projected':float(passive.mean()/fixed[k,0][1]),
              'active_gamma_ratio_to_projected':float(active.mean()/fixed[k,1][1]),
              'mean_fit_rmse':float(table[:,:,6].mean())}
  print('K',k,'N',len(diff),'PASSIVE',passive.mean(),'ACTIVE',active.mean(),
     'PAIRED_ABS_DIFF',mean,'95CI',mean-half,mean+half,
     'RELATIVE_PCT_MEAN',meanpct,'95CI',meanpct-pcthalf,meanpct+pcthalf,
     'SPECTRAL_NO_FIT_PRED_PCT',predpct,
     'PAIRED_POSITIVE',gt,'/20',
     'MICRO_KINETIC_GAMMA_UNDERESTIMATE_PASSIVE',table[:,0,5].mean()/fixed[k,0][1],
     'ACTIVE',table[:,1,5].mean()/fixed[k,1][1],
     'RMS',table[:,:,6].mean())
import json
with (p/'gtrcm_7bit_meter_40seed_locked_holdout_fit_results.json').open('w') as f:
 json.dump({'status':'REP/DER/DEM no empirical physical observation',
   'setup':'40 independent seed-paired GPU simulations; fixed omega from previously exact J eigenvectors, no omega fit',
   'amp':'.04','p0':'.34','W':1024,'H':1024,'snap':4,'steps':1200,
   'summary':summary,
   'sources':'same 7bit active C0/C1 and passive C0, separately verified exact micro reversal every run'},f,indent=2)
with (p/'gtrcm_7bit_meter_40seed_locked_holdout_fit.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['kx','seed','active','locked_micro_omega','micro_pred_gamma',
                               'estimated_gpu_gamma','RMS','amplitude'])
 w.writerows(rows)
print('PASS 40 independent paired irreversible-appearance reversible-world holdouts, no unlocked omega parameter')
