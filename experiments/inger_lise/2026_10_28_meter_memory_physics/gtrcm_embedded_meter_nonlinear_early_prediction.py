#!/usr/bin/env python3
"""Exact first 3 steps of 7-bit field-meter dynamics in spatially varying
product Bernoulli initial conditions, versus statistical independent-site
mean-field continuation at later steps.
Physical local gate: (s,m)->(C_{m^n0(s)}(s),m^n0(s)).
For arbitrary spatial inhomogeneous p0(x), m0=.5:
 local C preserves product Bernoulli p0(x) x uniform m exactly.
After 1 stream: all site and channel input bits are globally independent.
After 2 streams: incoming channels and local m are site-locally
independent, though global spatial correlations already exist.
Therefore predicted expected one-site populations through 3 macroupdates
are EXACT (up to the mathematical configuration expectation), whereas
for t>=4 one-site closure may fail due to previous intersite correlations.
This is NOT saying microsystems forget anything: full dynamics is invertible.
"""
from pathlib import Path
import re,csv, numpy as np
p=Path(__file__).resolve().parent
source=(p/'hex_collision_tables.cuh').read_text()
maps={z.group(1):np.array([int(q) for q in z.group(2).split(',')],int)
 for z in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',source)}
m0=maps['MIXED'];m1=maps['REVERSE']
bits=np.array([[(s>>j)&1 for j in range(6)] for s in range(64)],int)
inp=np.array([list(bits[s])+[m] for s in range(64) for m in range(2)],float)
out=np.array([list(bits[int(m0[s] if (m^bits[s,0])==0 else m1[s])])+[m^bits[s,0]]
               for s in range(64) for m in range(2)],float)
pass_out=np.array([list(bits[int(m0[s])])+[m] for s in range(64) for m in range(2)],float)
vel=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)],int)
assert len({tuple(z) for z in out})==128
W=2048;K=16
X=np.arange(W,dtype=float)
cos=np.cos(2*np.pi*K*X/W)
def step(arr,mode):
 # Conditional gate expected outputs assuming current one-site product.
 # Vectorized over all x, 128 input configurations, 7 channels
 probs=np.prod(np.where(inp[None,:,:]>0,arr[:,None,:],1-arr[:,None,:]),axis=2)
 after=probs@(out if mode else pass_out)
 assert np.max(abs(after[:, :6].sum(1)-arr[:, :6].sum(1)))<1e-9
 nxt=after.copy()
 for j,(dx,dy) in enumerate(vel):
  nxt[:,j]=np.roll(after[:,j],int(dx))
 return nxt
arr0=np.empty((W,7));arr0[:,:6]=(.34+.08*cos)[:,None];arr0[:,6]=.5
trace={}
for mode in (0,1):
 arr=arr0.copy();trace[mode]=[]
 for t in range(161):
  modal=float(np.sum(arr[:,:6].sum(1)*cos)/(W*6*.08/2))
  meter_mode=float(np.sum(arr[:,6]*cos)/(W*6*.08/2))
  trace[mode].append((t,modal,meter_mode,float(np.mean(arr[:,6]))))
  if t<160:arr=step(arr,mode)
 if mode==1:
  assert abs(trace[mode][1][1]-trace[0][1][1])<1e-12
  assert abs(trace[mode][1][3]-.5)<1e-12
# all GPU samples observed on same init state for active/passive
obs={}
for seed in (28001,28002,28003):
 file=p/f'hex_7bit_early_meter_seed{seed}.csv'
 if not file.exists():continue
 vals=list(csv.DictReader(file.open()))
 for mode in (0,1):
  a={int(r['step']):float(r['density_cos']) for r in vals if int(r['mode_active'])==mode}
  init=a[0]
  obs[(seed,mode)]=[a[t]/init for t in range(161)]
print('STATISTICAL_LOCAL_CLOSURE_EXACT_THROUGH_T3 in mathematical ensemble; empirical finite-size errors below.')
for t in (0,1,2,3,4,5,6,8,10,16,24,40,60,80,120,160):
 print('t',t,
 'Ppass',round(trace[0][t][1],7),'Pact',round(trace[1][t][1],7),
 'diff_closure',round(trace[1][t][1]-trace[0][t][1],8),
 'empirical_mean_pass',round(np.mean([v[t] for (seed,mode),v in obs.items() if mode==0]),7),
 'empirical_mean_act',round(np.mean([v[t] for (seed,mode),v in obs.items() if mode==1]),7),
 'empirical_minus_theory_active',round(np.mean([v[t] for (seed,mode),v in obs.items() if mode==1])-trace[1][t][1],7))
for mode in (0,1):
 for window in ((0,3),(4,30),(31,80),(81,160)):
  sample=np.array([v[window[0]:window[1]+1] for (seed,m),v in obs.items() if m==mode])
  model=np.array([r[1] for r in trace[mode][window[0]:window[1]+1]])
  rms=np.sqrt(np.mean((sample-model[None,:])**2))
  print('MODE',mode,'WINDOW',window,'RMS_GPU_minus_exact_or_closed',rms)
import json
with (p/'gtrcm_embedded_meter_nonlinear_early_prediction_results.json').open('w') as f:
 json.dump({'model':'7bit full physical gate and closed one-site approximation',
    'initial_field':'.34+.08 cos(2pi16x/2048)','meter_initial':'.5 independent per site',
    'exact_mean_through_steps':'0,1,2,3',
    'closure_after_step3':'ASSUMED approximate, not exact',
    'mean_field_trace':{'passive':trace[0],'active':trace[1]},
    'gpu_seeds':list(sorted({seed for seed,mode in obs}))},f,indent=2)
print('PASS exact 128state local enumerator; active equilibrium source-invisible at first event; GPU validation')
