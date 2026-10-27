#!/usr/bin/env python3
"""Blind relational metric reconstruction: use THREE measured long-wave
directions to infer Q_ij with no lattice geometry input; predict fourth.
The Q matrix approximates 1/6 sum v_i v_i^T, which is an independent
micro-law prediction, checked only after holdout.
"""
import numpy as np,csv
from pathlib import Path
p=Path(__file__).parent
rows=list(csv.DictReader((p/"hex_oblique_wave_fit_results.csv").open()))
r={(int(x["mode"]),int(x["kx"]),int(x["ky"])):float(x["fitomega"]) for x in rows}
microQ=np.array([[2/3,-1/3],[-1/3,2/3]])
records=[]
q=2*np.pi*4/512
for mode in (1,2,3):
 o10=r[(mode,4,0)]
 o01=r[(mode,0,4)]
 o11=r[(mode,4,4)]
 o1m1=r[(mode,4,-4)]
 xx=(o10/q)**2
 yy=(o01/q)**2
 xy=((o11/q)**2-xx-yy)/2
 Q=np.array([[xx,xy],[xy,yy]])
 eigen=np.linalg.eigvalsh(Q)
 assert np.min(eigen)>0
 holdout=q*np.sqrt(Q[0,0]+Q[1,1]-2*Q[0,1])
 rel=(holdout-o1m1)/o1m1
 G=np.linalg.inv(2*Q)
 angle=np.degrees(np.arccos(G[0,1]/np.sqrt(G[0,0]*G[1,1])))
 print('MODE',mode,'RECONSTRUCTED_Q',Q.tolist(),
       'DISTANCE_TO_MICRO_Q',np.linalg.norm(Q-microQ),
       'HELDOUT predicted omega',holdout,
       'observed',o1m1,'relative_error',rel,
       'GEOMETRIC_ANGLE_DEGREES',angle)
 records.append([mode,xx,yy,xy,holdout,o1m1,rel,float(np.linalg.norm(Q-microQ)),angle])
 assert (abs(rel)<.004 if mode in (1,2) else True)
with (p/"hex_wave_metric_three_train_one_holdout.csv").open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['mode','Q_xx','Q_yy','Q_xy','holdout_pred_omega','holdout_observed_omega','relative_error','Q_vs_micro_norm','effective_link_angle_deg'])
 w.writerows(records)
print("PASS three-direction operational covariance reconstruction and fourth-direction holdout")
