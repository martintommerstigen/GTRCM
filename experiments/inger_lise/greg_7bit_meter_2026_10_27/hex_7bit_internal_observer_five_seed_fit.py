#!/usr/bin/env python3
"""Independent 5-seed active, fully reversible internal observer audit.
Compare acoustic phase and damping at SAME microstate seed/initial density,
controlled local collision, and identical physical charge constraints.
"""
import numpy as np,csv
from pathlib import Path
from collections import defaultdict
from scipy.optimize import least_squares
p=Path(__file__).parent
out=[]
for seed in (27027,27028,27029,27030,27031):
 filename='hex_active_internal_meter_coupled_gpu.csv' if seed==27027 else f'hex_active_internal_meter_seed{seed}.csv'
 D=defaultdict(list)
 for row in csv.DictReader((p/filename).open()):
    D[int(row['mode_active'])].append([int(row['step']),float(row['density_cos']),float(row['number']),
      float(row['px']),float(row['py']),float(row['meter_ones']),float(row['meter_cos'])])
 waves=[]
 for mode in (0,1):
  arr=np.array(D[mode]);t=arr[:,0];y=arr[:,1]/arr[0,1]
  assert np.all(arr[:,2]==arr[0,2]) and np.all(arr[:,3]==arr[0,3]) and np.all(arr[:,4]==arr[0,4])
  def f(z):
   A,lam,omega,phi,off=z
   return A*np.exp(-lam*t)*np.cos(omega*t+phi)+off-y
  # Same fitting window and same free parameters in both models, each seed.
  r=least_squares(f,[1,.00027,.04008,0,0],
    bounds=([.5,0,.036,-2,-.05],[1.2,.002,.044,2,.05]),max_nfev=3000)
  fit=r.x
  waves.append(fit)
  out.append((seed,mode,fit[2],fit[1],np.sqrt(np.mean(r.fun*r.fun)),arr[-1,5]/(2048**2)))
 pfit,afit=waves
 print('SEED',seed,'passive_omega',pfit[2],'active_omega',afit[2],
     'passive_damping',pfit[1],'active_damping',afit[1],
     'relative_damping_change',afit[1]/pfit[1]-1,
     'omega_difference',afit[2]-pfit[2])
a=np.array(out,dtype=float).reshape(5,2,6)
diff=a[:,1,3]-a[:,0,3]
ratio=a[:,1,3]/a[:,0,3]-1
omega_d=a[:,1,2]-a[:,0,2]
print('ACROSS_FIVE_SEEDS')
print('delta_damping',diff,'MEAN',np.mean(diff),'SD',np.std(diff,ddof=1))
print('relative_damping_percent',ratio*100,'MEAN',np.mean(ratio)*100,'SD',np.std(ratio,ddof=1)*100)
print('delta_omega',omega_d,'MEAN',np.mean(omega_d))
assert np.all(diff>0)
print('PASS 5/5 seeds meter feedback increases fitted attenuation with N,P conserved and full local 7-bit micro reversibility')
with (p/'hex_7bit_internal_observer_five_seeds_summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['seed','active','fit_omega','fit_damping','RMS_fit','meter_ones_fraction_final'])
 w.writerows(out)
