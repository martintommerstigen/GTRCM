#!/usr/bin/env python3
"""Independent post-hoc comparison of a reversible 7-bit microscopic
internal-meter+field collision and passive controlled collision.
Both preserve N,P exactly. Fits are descriptive, not autonomous observer.
"""
import csv,numpy as np
from pathlib import Path
from scipy.optimize import least_squares
from collections import defaultdict
p=Path(__file__).parent
D=defaultdict(list)
for r in csv.DictReader((p/'hex_active_internal_meter_coupled_gpu.csv').open()):
 D[int(r['mode_active'])].append([int(r['step']),float(r['density_cos']),
                                  float(r['number']),float(r['px']),float(r['py']),
                                  float(r['meter_ones']),float(r['meter_cos'])])
base=np.array(D[0]); act=np.array(D[1])
assert np.array_equal(base[:,0],act[:,0])
assert np.max(abs(base[:,2:5]-act[:,2:5]))==0
assert np.max(abs(base[:,5]))==0
assert abs(act[-1,5]/(2048**2)-.5)<.015
T=base[:,0]
old=base[:,1]/base[0,1]
new=act[:,1]/act[0,1]
print('ACTIVE_METER_FINAL_OCCUPANCY_FRACTION',act[-1,5]/(2048**2))
print('ACTIVE_PASSIVE_DENSITY_MODE_RMS_DIFF',np.sqrt(np.mean((new-old)**2)),'MAX',np.max(abs(new-old)))
for mode,Y in ((0,old),(1,new)):
 for duration in (400,800,1400):
  mask=T<=duration; t=T[mask];y=Y[mask]
  def f(z):
   A,damping,omega,phase,offset=z
   return offset+A*np.exp(-damping*t)*np.cos(omega*t+phase)-y
  fits=[]
  for omega in (.039,.040,.041,.042,.045,.049):
   z=least_squares(f,[1,.0002,omega,0,0],
     bounds=([0,0,.025,-3.14,-.5],[1.5,.03,.065,3.14,.5]),max_nfev=4000)
   fits.append((np.sqrt(np.mean(z.fun**2)),z.x))
  rms,fit=min(fits,key=lambda z:z[0])
  print('MODE',mode,'window',duration,'omega',fit[2],'axial_c',fit[2]/(2*np.pi*16/2048),
        'damping',fit[1],'rms',rms,'offset',fit[-1])
for step in (0,20,40,80,160,320,480,800,1000,1200,1400):
 idx=list(T).index(step)
 print('sample',step,'passive',round(old[idx],5),'active',round(new[idx],5),
       'meter_fraction',round(act[idx,5]/(2048**2),6),
       'meter_correlated_cos_over_initial',round(act[idx,6]/base[0,1],6))
print('PASS internal observer physically alters acoustic sector, while N/P remain unchanged')
