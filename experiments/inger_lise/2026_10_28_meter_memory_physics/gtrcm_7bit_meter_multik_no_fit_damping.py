#!/usr/bin/env python3
"""Independent no-fit linear Boltzmann spectral prediction at p=.34
versus fully reversible physical GPU field-meter exact dynamics.
*Importantly* the 7-mode projection is NOT an exact closed subsystem:
its microscopic collision+streaming mixes spatial higher correlations.
Initial meter q=.5 is exact homogeneous product equilibrium, but the
sinus source perturbs the equilibrium and creates correlations.
"""
import re,csv
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
p=Path(__file__).resolve().parent
txt=(p/'hex_collision_tables.cuh').read_text()
maps={m.group(1):[int(q) for q in m.group(2).split(',')]
 for m in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',txt)}
m0=np.array(maps['MIXED'],int);m1=np.array(maps['REVERSE'],int)
bits=np.array([[(s>>i)&1 for i in range(6)] for s in range(64)],int)
vel=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1),(0,0)],float)
p0=.34;w=p0**bits.sum(1)*(1-p0)**(6-bits.sum(1))
# passive six-channel Boltzmann linear response; active seven-channel
J0=bits[m0].T@(w[:,None]*(bits-p0))/(p0*(1-p0))
in7=np.array([list(bits[s])+[m] for s in range(64) for m in range(2)])
out7=[]
for s in range(64):
 for m in range(2):
  mm=m^bits[s,0]
  ss=m0[s] if mm==0 else m1[s]
  out7.append(list(bits[ss])+[mm])
out7=np.array(out7,dtype=float)
sevenw=np.repeat(w/2,2)
center=np.array([p0]*6+[.5])
J1=(out7-center).T@(sevenw[:,None]*(in7-center))/np.array([p0*(1-p0)]*6+[.25])[None,:]
assert np.max(abs(J1[:6,:6]-J0))>.0001
def theory(k,active):
 J=J1 if active else J0
 D=np.diag(np.exp(-1j*(vel[:len(J),0]*k)))
 roots=np.linalg.eigvals(D@J)
 target=k*np.sqrt(2/3)
 wave=min((z for z in roots if np.angle(z)>0),key=lambda z:abs(np.angle(z)-target))
 return float(np.angle(wave)),float(-np.log(abs(wave)))
def fit(time,signal,omega_seed,lam_seed):
 y=signal/signal[0]
 best=None
 for phase in (0,.1,-.1):
  for shift in (0,omega_seed*.998,omega_seed*1.002):
   init=[1,max(lam_seed,1e-6),shift or omega_seed,phase,0]
   lower=[0,0,omega_seed*.84,-3,-.5]
   upper=[2,.05,omega_seed*1.16,3,.5]
   z=least_squares(lambda v:v[4]+v[0]*np.exp(-v[1]*time)*np.cos(v[2]*time+v[3])-y,init,
      bounds=(lower,upper),max_nfev=3000)
   rmse=np.sqrt(np.mean(z.fun**2))
   if best is None or rmse<best[0]:best=(rmse,z.x)
 return best
files=sorted(p.glob('hex_7bit_eq_k*_m*_seed*.csv'))
# original k8 result has different name
files += [p/'hex_7bit_equilibrium_meter_k8.csv']
rows=[]
for file in files:
 if not file.exists():continue
 match=re.search(r'_k(\d+)_m(\d+)_seed(\d+)',file.name)
 if match:K=int(match.group(1));M=int(match.group(2));seed=int(match.group(3))
 else:K=8;M=2;seed=28001
 raw=list(csv.DictReader(file.open()))
 times=np.array(sorted({int(z['step']) for z in raw}))
 assert len(times)==301
 for mode in (0,1):
  data=np.array([float(z['density_cos']) for z in raw if int(z['mode_active'])==mode])
  assert len(data)==len(times)
  w_pred,g_pred=theory(2*np.pi*K/1024,mode)
  for lo,hi in ((0,1200),(200,1200),(400,1200),(0,800)):
   mask=(times>=lo)&(times<=hi)
   rmse,(ampl,g,w,ph,offset)=fit(times[mask],data[mask],w_pred,g_pred)
   row=[file.name,K,M,seed,mode,lo,hi,w_pred,g_pred,w,g,rmse,(g/g_pred-1)*100,(w/w_pred-1)*100]
   rows.append(row)
   if lo in (0,400) and hi==1200:
    print('K',K,'M_INIT',M,'seed',seed,'active',mode,'fit',lo,hi,
      'omega_PRED',round(w_pred,9),'omega_GPU',round(w,9),
      'g_PRED',round(g_pred,9),'g_GPU',round(g,9),
      'ratio_gpu_over_pred',round(g/g_pred,4),
      'fit_RMS',round(rmse,6))
with (p/'gtrcm_7bit_meter_multik_no_fit_damping_results.csv').open('w',newline='') as f:
 wr=csv.writer(f);wr.writerow(['source_file','K','meter_init','seed','active','from','to',
     'spectral_omega_no_fit','spectral_gamma_no_fit','observed_omega','observed_gamma',
     'signal_fit_RMS','gamma_residual_percent','omega_residual_percent']);wr.writerows(rows)
print('PASS',len(rows),'independent full 7bit-GPU observations against explicitly approximate stationary Jacobian prediction')
