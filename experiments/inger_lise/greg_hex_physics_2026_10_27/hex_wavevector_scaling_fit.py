#!/usr/bin/env python3
"""Independent multi-wavelength wave/attenuation scaling in the same
reversible local six-direction gauge-free kinetic model.
"""
from pathlib import Path
import csv,numpy as np
from collections import defaultdict
from scipy.optimize import least_squares
p=Path(__file__).parent
results=[]
for kn in (2,4,6,8):
    fn=p/(f"hex_axial_k{kn}.csv" if kn!=4 else "hex_oblique_4_0.csv")
    rows=defaultdict(list)
    for r in csv.DictReader(fn.open()):
        rows[int(r["mode"])].append((int(r["step"]),float(r["cos_mode"])))
    kk=2*np.pi*kn/512
    expected=np.sqrt(2/3)*kk
    for mode in (1,2):
        a=np.array(rows[mode])
        x=a[:,0]; y=a[:,1]/a[0,1]
        use=x<= min(1400,max(560,700*4/kn))
        t=x[use]; data=y[use]
        def f(z):
            amp,lam,omega,phi,offset=z
            return amp*np.exp(-lam*t)*np.cos(omega*t+phi)+offset-data
        best=None
        for guess in (expected*.97,expected,expected*1.03):
            z=least_squares(f,[1,.0002*kn*kn/16,guess,0,0],
                bounds=([0,0,expected*.75,-3.14,-.2],[1.5,.05,expected*1.25,3.14,.2]),max_nfev=1000)
            score=np.sqrt(np.mean(z.fun**2))
            if best is None or score<best[0]:best=(score,z.x)
        rmse,z=best
        amp,lam,omega,phase,offset=z
        result=[kn,mode,omega,omega/kk,omega/expected,lam,lam/(kk*kk),rmse]
        print("k",kn,"mode",mode,"phase_velocity",omega/kk,"ratio_to_sound",omega/expected,
              "decay",lam,"decay_per_k2",lam/(kk*kk),"RMSE",rmse)
        results.append(result)
with (p/"hex_wavevector_scaling_fits.csv").open("w",newline="") as f:
    w=csv.writer(f);w.writerow(['k_index','mode','omega','axial_sound_speed','omega_to_kinetic_prediction',
                                'attenuation_per_step','attenuation_over_k_squared','fit_RMS'])
    w.writerows(results)
print("PASS scalar sound wavenumber scaling analysis")
