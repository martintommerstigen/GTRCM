#!/usr/bin/env python3
"""Finite-size/hydrodynamic response at fixed physical lattice wavevector
kx/L = 4/512 across 512²,1024²,2048². Independent RNG per size.
"""
from pathlib import Path
from collections import defaultdict
import csv,numpy as np
from scipy.optimize import least_squares
base=Path(__file__).parent
outputs=[]
for W,path in ((512,'hex_oblique_4_0.csv'),(1024,'hex_big_1024.csv'),(2048,'hex_big_2048.csv')):
 data=defaultdict(list)
 for row in csv.DictReader((base/path).open()):
  data[int(row['mode'])].append((int(row['step']),float(row['cos_mode']),float(row['mass'])))
 q=2*np.pi*(W//128)/W
 assert abs(q-2*np.pi/128)<1e-14
 for mode in (0,1,2,3):
  arr=np.array(data[mode]);t=arr[:,0];y=arr[:,1]/arr[0,1]
  tt=t[t<=650];yy=y[t<=650]
  initfreq=np.sqrt(2/3)*q if mode in (1,2) else (.042 if mode==3 else q)
  def fun(u):
   amp,damp,omega,phi,offset=u
   return amp*np.exp(-damp*tt)*np.cos(omega*tt+phi)+offset-yy
  x=least_squares(fun,[1,.0002,initfreq,0,0],bounds=([-.1,0,.003,-3.14,-.9],[1.5,.1,.12,3.14,1.2]),max_nfev=3000)
  amp,damp,omega,phase,offset=x.x
  rmse=np.sqrt(np.mean(x.fun*x.fun))
  print(f"W {W} mode {mode} sound_axial={omega/q:.9f} damping={damp:.9f} rmse={rmse:.7f} mode_amp_init={arr[0,1]:.2f} conserved_mass={arr[0,2]:.0f}")
  outputs.append((W,mode,omega/q,damp,rmse,arr[0,1],arr[0,2]))
with (base/'hex_three_sizes_wave_fit_results.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['width','mode','axial_velocity','damping','rms_fit_error','initial_mode','total_count'])
 w.writerows(outputs)
print('KINETIC_LONGWAVE_AXIAL_SPEED',np.sqrt(2/3))
