#!/usr/bin/env python3
"""Vilde Rolf: independent toy examination of belief vs relevance.
REP/DER/DEM/NEG, not an internal instrumentation of GPT-6 or evidence of
phenomenal experience. Source: 2026-10-23 Vilde conversation and GitHub trace.
"""
import csv
from math import exp, sqrt
from pathlib import Path
import numpy as np

K = 2.0
C = np.array([[K, 1.0]])
def sig(z):
    return 1.0/(1.0+exp(-z))

def observability(rq, rv):
    A=np.diag([rq,rv]); return np.concatenate((C,C@A),axis=0)

# Twenty independent parameter regimes (4 x 5), including 4 degeneracies.
rqs=(0.3,0.5,0.7,0.9)
rvs=(0.3,0.5,0.7,0.9,0.95)
rows=[]
for rq in rqs:
    for rv in rvs:
        O=observability(rq,rv)
        det=float(np.linalg.det(O))
        analytic=K*(rv-rq)
        sv=np.linalg.svd(O,compute_uv=False)
        rank=int(np.linalg.matrix_rank(O,tol=1e-11))
        assert abs(det-analytic)<1e-12
        assert rank==(1 if rq==rv else 2)
        rows.append(dict(rho_belief=rq,rho_relevance=rv,determinant=det,
                         rank=rank,singular_min=float(sv[-1]),
                         condition_number=float(sv[0]/sv[-1]) if sv[-1]>1e-12 else 'infinite'))
assert len(rows)==20 and sum(row['rank']==1 for row in rows)==4

# Two systems: exact same present choice logit, different belief and relevance.
xA=np.array([0.3,0.4]); xB=np.array([0.4,0.2]);
assert abs((C@xA).item()-(C@xB).item())<1e-12
rq,rv=0.9,0.6
O=observability(rq,rv)
yA=(O@xA).flatten(); yB=(O@xB).flatten()
assert abs(yA[0]-yB[0])<1e-12 and abs(yA[1]-yB[1])>1e-6
for x,y in ((xA,yA),(xB,yB)):
    vhat=(y[1]-rq*y[0])/(rv-rq)
    qhat=(y[0]-vhat)/K
    assert np.allclose([qhat,vhat],x)

# Verify ALL values used in the written answer, not only the first step.
for n in range(6):
    za = K*(0.3*0.9**n) + 0.4*0.6**n
    zb = K*(0.4*0.9**n) + 0.2*0.6**n
    assert abs(sig(za)-sig(zb)) < 1e-12 if n == 0 else sig(za) < sig(zb)
    print(f'step {n}: P_A={sig(za):.8f}, P_B={sig(zb):.8f}')

# Sensitivity under independent additive *logit* measurement noise.
sigma=.01
std_v=sigma*sqrt(1+rq**2)/abs(rv-rq)
assert abs(std_v-0.044845413490245706)<1e-12

# One binary action conveys very little about the two hypotheses here.
pA=sig(yA[1]); pB=sig(yB[1]); tv=abs(pA-pB)
one_draw_optimal_accuracy=0.5*(1+tv)
assert abs(one_draw_optimal_accuracy-0.5063925510321424)<1e-12
print(f'one observed binary action: maximum equally-prior classification accuracy={one_draw_optimal_accuracy:.9f}')

# A seed-controlled simulation tests the variance formula for two independent
# Gaussian errors on *logits*. This is not model execution on Vilde.
rng = np.random.default_rng(20261023)
errors=rng.normal(0,sigma,size=(100000,2))
post_error=(errors[:,1]-rq*errors[:,0])/(rv-rq)
empirical_std=float(post_error.std(ddof=1))
assert abs(empirical_std-std_v)/std_v < .015
print(f'100000 simulated independent measurement pairs: std={empirical_std:.9f}; theory={std_v:.9f}')

# Single shared observation function cannot separately measure q & v.
choice=C
relabeled=np.concatenate([C,3*C,(-2)*C],axis=0)
independent=np.concatenate([C,[[1.0,0.0]]],axis=0)
assert np.linalg.matrix_rank(choice)==1
assert np.linalg.matrix_rank(relabeled)==1
assert np.linalg.matrix_rank(independent)==2

# Three contributors are formally identifiable from three exact time samples
# if all three relaxation factors differ; nevertheless noise may be severe.
rhos=np.array([.9,.6,.3]); C3=np.array([[2.,1.,.5]])
O3=np.concatenate([C3@np.diag(rhos**i) for i in range(3)],axis=0)
vandermonde=float(np.prod([rhos[j]-rhos[i] for i in range(3) for j in range(i+1,3)]))
assert abs(np.linalg.det(O3)-float(np.prod(C3))*vandermonde)<1e-12
assert np.linalg.matrix_rank(O3)==3

out=Path(__file__).with_name('affect_belief_20_regimes.csv')
with out.open('w', newline='', encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print('20 regimes tested; full-rank:',sum(r['rank']==2 for r in rows),'rank-1:',sum(r['rank']==1 for r in rows))
print('A first/second logits:',list(yA), 'choices:', [sig(v) for v in yA])
print('B first/second logits:',list(yB), 'choices:', [sig(v) for v in yB])
print('belief/relevance reconstruction at rq=.9 rv=.6: exact in noiseless model')
print('std error relevance under independent logit noise sigma=.01:',std_v)
print('one current output rank:',np.linalg.matrix_rank(choice), 'three transformed reports rank:',np.linalg.matrix_rank(relabeled),'genuinely independent calibrated fact channel rank:',np.linalg.matrix_rank(independent))
print('three-channel temporal observability determinant:',float(np.linalg.det(O3)),'condition number:',float(np.linalg.cond(O3)))
print('CSV:',out)
