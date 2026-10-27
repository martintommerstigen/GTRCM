#!/usr/bin/env python3
import numpy as np
import csv
from scipy.optimize import least_squares
from scipy.signal import find_peaks
from collections import defaultdict
D=defaultdict(list)
for line in csv.DictReader(open('hex_fhp_density_modes.csv')):
 D[int(line['mode'])].append((int(line['step']),float(line['cos_mode']),float(line['sin_mode'])))
N=512
k=4
theoretical_omega=(2*np.pi*k/N)/np.sqrt(2)
omega_free=2*np.pi*k/N
print('expected kinetic sound omega',theoretical_omega,'period',2*np.pi/theoretical_omega,'free streaming omega',omega_free)
for mode in sorted(D):
 arr=np.array(D[mode]);t=arr[:,0];y=arr[:,1];y=y/y[0]
 # Fit two separately: first 450 and first 800. amplitude + offset with damp.
 for cutoff in (300,550,900):
  sel=t<=cutoff
  tt=t[sel];yy=y[sel]
  def f(u):
   amp,lam,omega,phase,offset=u
   return amp*np.exp(-lam*tt)*np.cos(omega*tt+phase)+offset-yy
  init=[.98,.003,theoretical_omega,.01,0] if mode else [.667,0,omega_free,0,.333]
  bounds=([-.2,0,.001,-np.pi,-.9],[1.4,.08,.12,np.pi,.9])
  r=least_squares(f,init,bounds=bounds,max_nfev=4000)
  print('MODEL',mode,'CUTOFF',cutoff,'fit amp,decay,omega,phase,offset',np.round(r.x,7),'effective_velocity',r.x[2]*512/(2*np.pi*k),'RMS',np.sqrt(np.mean(r.fun**2)))
 print('SAMPLES',[(int(ti),round(float(y[int(ti/4)]),4)) for ti in (0,40,80,120,160,200,240,280,320,400,480,600,800,1000,1200,1400)])
 print('MAX_SIN_REL',round(max(abs(arr[:,2]))/abs(arr[0,1]),4))
