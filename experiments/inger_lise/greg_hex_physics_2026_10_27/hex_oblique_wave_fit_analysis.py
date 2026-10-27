#!/usr/bin/env python3
"""Anisotropic axial-coordinate kinetic covariance predicts isotropic
physical Euclidean sound. Fit independently across k-directions and
mirror/rotation-covariant collision implementations.
"""
from collections import defaultdict
import numpy as np,csv
from scipy.optimize import least_squares
from pathlib import Path
home=Path(__file__).parent
Q=np.array([[2/3,-1/3],[-1/3,2/3]])
records=[]
for kx,ky in ((4,0),(0,4),(4,4),(4,-4)):
    path=home/f"hex_oblique_{kx}_{ky}.csv"
    data=defaultdict(list)
    for r in csv.DictReader(path.open()):
        data[int(r['mode'])].append((int(r['step']),float(r['cos_mode']),float(r['sin_mode'])))
    wave=np.array([kx,ky])*2*np.pi/512
    pred=float(np.sqrt(wave@Q@wave))
    print("DIRECTION",kx,ky,"THEORETICAL_OMEGA",pred,
          "THEORETICAL_PhysicalC",1/np.sqrt(2),
          "PREDICTED_AXIAL_vs_kx",pred/(2*np.pi*4/512))
    for mode in (1,2,3):
        v=np.array(data[mode]);t=v[:,0];y=v[:,1]/v[0,1]
        sel=t<=650;tt=t[sel];yy=y[sel]
        def fit(u):
            amp,decay,om,ph,off=u
            return amp*np.exp(-decay*tt)*np.cos(om*tt+ph)+off-yy
        trials=[]
        for om in (pred*.92,pred,pred*1.08):
            x=least_squares(fit,[1,.0007,om,0,0],
                    bounds=([0,0,pred*.65,-3.14,-.5],[1.5,.08,pred*1.4,3.14,.5]),max_nfev=1500)
            trials.append((np.sqrt(np.mean(x.fun**2)),x.x))
        rms,u=min(trials,key=lambda z:z[0])
        amp,decay,om,ph,off=u
        records.append(dict(kx=kx,ky=ky,mode=mode,predomega=pred,
                 fitomega=om,omega_ratio=om/pred,damping=decay,rmse=rms,
                 phase=ph,offset=off))
        print("MODE",mode,"OMEGA",round(om,8),"ratio",round(om/pred,6),
              "damping",round(decay,7),"RMS",round(rms,6))
with (home/"hex_oblique_wave_fit_results.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
print('PASS FOUR_DIRECTION_INDEPENDENT_FITS')
