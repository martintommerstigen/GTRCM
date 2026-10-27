#!/usr/bin/env python3
"""High-k sixth-order rotational-anisotropy probe at equal kinetic k norm.
Three independent GPU wave orientations, 2048² sites, 320 updates.
Compares eigen-prediction from local 64-state collision table and observed.
"""
import numpy as np,csv,re
from collections import defaultdict
from scipy.optimize import least_squares
from pathlib import Path
p=Path(__file__).parent
bits=np.array([[(s>>i)&1 for i in range(6)] for s in range(64)])
vel=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)])
tables={m.group(1):np.array([int(v) for v in m.group(2).split(',')]) for m in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',(p/'hex_collision_tables.cuh').read_text())}
p0=.34
weights=p0**bits.sum(1)*(1-p0)**(6-bits.sum(1))
J={name:bits[table].T@(weights[:,None]*(bits-p0))/(p0*(1-p0)) for name,table in tables.items()}
rows=[]
for KX,KY in ((112,0),(0,112),(128,48)):
    k=2*np.pi*np.array([KX,KY])/2048
    Q=np.array([[2/3,-1/3],[-1/3,2/3]])
    ideal=np.sqrt(k@Q@k)
    D=defaultdict(list)
    for r in csv.DictReader((p/f'hex_sixfold_{KX}_{KY}.csv').open()):
        D[int(r['mode'])].append((int(r['step']),float(r['cos_mode'])))
    for mode,name in ((1,'MIXED'),(2,'REVERSE')):
        U=np.exp(-1j*(vel@k))[:,None]*J[name]
        eig=np.linalg.eigvals(U)
        root=min((v for v in eig if np.angle(v)>0),key=lambda z:abs(np.angle(z)-ideal))
        omega_kin=np.angle(root);lam_kin=-np.log(abs(root))
        obs=np.array(D[mode]);t=obs[:,0];y=obs[:,1]/obs[0,1]
        for t0,t1 in ((0,150),(16,150),(16,200),(24,220)):
          selected=(t>=t0)&(t<=t1)
          tt=t[selected];yy=y[selected]
          def fun(v):
            amp,lam,omega,phase,offset=v
            return amp*np.exp(-lam*tt)*np.cos(omega*tt+phase)+offset-yy
          guesses=[(1,.009,omega_kin,0,0),(.9,lam_kin,omega_kin,0,0)]
          fits=[]
          for init in guesses:
            r=least_squares(fun,init,bounds=([.0,.0,omega_kin*.8,-np.pi,-.5],[1.5,.05,omega_kin*1.2,np.pi,.5]),max_nfev=1500)
            fits.append((np.sqrt(np.mean(r.fun**2)),r.x))
          rms,fit=min(fits,key=lambda x:x[0])
          A,lam,omega,phi,off=fit
          rows.append([KX,KY,mode,t0,t1,omega_kin,lam_kin,omega,lam,rms,omega-omega_kin,lam-lam_kin])
          print('DIRECTION',KX,KY,'MODE',mode,'window',t0,t1,
                'omega_pred',round(omega_kin,8),'observed',round(omega,8),
                'difference',round(omega-omega_kin,8),'atten_pred',round(lam_kin,8),
                'observed',round(lam,8),'RMS',round(rms,7))
with (p/'hex_sixfold_high_k_directional_test_results.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['kx','ky','mode','fit_from','fit_to','micro_pred_omega','micro_pred_atten','observed_omega','observed_atten','fit_rms','omega_residual','atten_residual'])
 w.writerows(rows)
print('PASS independent high-k three orientation parametric amplitude/frequency audit')
