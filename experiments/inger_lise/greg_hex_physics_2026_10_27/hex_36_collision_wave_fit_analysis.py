#!/usr/bin/env python3
"""Fit compressive Fourier mode response of 36 rotationally equivariant
number/momentum-conserving reversible collision rules. No sonic claim
without independent cross-directions and wavelengths.
"""
import csv
import numpy as np
from scipy.optimize import least_squares
from collections import defaultdict
from pathlib import Path
home=Path(__file__).parent
traits={int(q['mode']):q for q in csv.DictReader((home/'hex_rotational_collision_36.csv').open())}
data=defaultdict(list)
for r in csv.DictReader((home/'hex_rotational36_density_modes.csv').open()):
 data[int(r['mode'])].append((int(r['step']),float(r['cos_mode']),float(r['sin_mode'])))
results=[]
for mode in range(36):
 x=np.array(data[mode]);tt=x[:,0]
 yy=x[:,1]/x[0,1]
 p=tt<=560
 t=tt[p];y=yy[p]
 def f(v):
  A,lam,omega,phi,B=v
  return B+A*np.exp(-lam*t)*np.cos(omega*t+phi)-y
 fits=[]
 for seedfreq in (0.026,0.03471,0.04008,0.049087,0.060):
  for offset in (0,1/3):
   try:
    z=least_squares(f,[1-offset,.002,seedfreq,0,offset],
      bounds=([-.2,0,.004,-np.pi,-.9],[1.5,.2,.1,np.pi,1.2]),max_nfev=600)
    fits.append((np.sqrt(np.mean(z.fun**2)),z.x))
   except Exception:pass
 rmse,pars=min(fits,key=lambda a:a[0])
 A,lam,omega,phase,offset=pars
 result={'mode':mode,'additive_invariant_dim':int(traits[mode]['invariant_dim']),
   'reflection_symmetric':int(traits[mode]['reflection_symmetric']),
   'changed_states':int(traits[mode]['changed_states']),
   'omega':omega,'c_axial':omega/(2*np.pi*4/512),
   'damping':lam,'offset':offset,'amplitude':A,'phase':phase,'fit_rmse':rmse,
   'signal_at_t400':float(yy[list(tt).index(400)])}
 results.append(result)
 print(f"MODE {mode:02} invariants={result['additive_invariant_dim']}, sym={result['reflection_symmetric']} changed={result['changed_states']:2d} speed={result['c_axial']:.6f} damp={lam:.6f} offset={offset:.4f} rmse={rmse:.5f}")
fields=list(results[0])
with (home/'hex_36_wave_fits.csv').open('w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=fields);w.writeheader();w.writerows(results)
for d in (3,4,5,6):
 v=[r for r in results if r['additive_invariant_dim']==d]
 print('INVARIANT_CLASS',d,'n',len(v),
       'speed_range',min(r['c_axial'] for r in v),max(r['c_axial'] for r in v),
       'median_speed',np.median([r['c_axial'] for r in v]),
       'median_damping',np.median([r['damping'] for r in v]),
       'max_fit_rmse',max(r['fit_rmse'] for r in v))
print('EXPECTED_AXIAL_SOUND',np.sqrt(2/3))
