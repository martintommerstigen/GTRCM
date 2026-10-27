#!/usr/bin/env python3
"""Check pathwise independence from collision mapping of conserved site
density under full-site unbiased swaps; compare modal decay to exactly
derived expected random-match diffusion eigenvalue.
"""
from pathlib import Path
from collections import defaultdict
import csv,numpy as np
p=Path(__file__).parent
D=defaultdict(list)
for row in csv.DictReader((p/'hex_unbiased_exchange_countermodel.csv').open()):
  D[int(row['collision_mode'])].append([int(row['step']),float(row['density_cos_mode']),
                                        float(row['total_number']),float(row['Px']),float(row['Py'])])
M=np.array([D[i] for i in range(4)])
assert M.shape==(4,36,5),M.shape
assert np.max(abs(M[:, :, 1:] - M[0:1,:,1:]))==0
q=2*np.pi*16/2048
lam=np.cos(q)**2
times=M[0,:,0]
response=M[0,:,1]/M[0,0,1]
pred=lam**times
rms=np.sqrt(np.mean((response-pred)**2))
print('PASS all four collision laws produce EXACTLY identical density, N, Px, Py at EVERY measured instant')
print('THEORETICAL_DIFFUSION_FACTOR_PER_LOCAL_PAIR_MATCHING_ROUND',lam)
print('MODE_RMS_VS_NO_FIT_MARKOV_EXPECTATION',rms,'MAX',max(abs(response-pred)))
for step in [0,40,80,160,240,400,600,800,1000,1200,1400]:
 idx=list(times).index(step)
 print('step',step,'observed',round(response[idx],7),'predicted',round(pred[idx],7),'error',round(response[idx]-pred[idx],7))
# sign oscillations check; acoustic would have negative excursions.
print('HAS_NEGATIVE_MODAL_EXCURSIONS',bool(np.any(response<-.02)))
print('FIRST_10',response[:10])
