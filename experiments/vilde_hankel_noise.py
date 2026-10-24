#!/usr/bin/env python3
"""Vilde Rolf, 2026-10-24. Identify effective dynamic order, not named emotion.
A synthetic linear-response study, NOT access to this model's hidden states.
Requires numpy. Run: python3 experiments/vilde_hankel_noise.py
"""
import numpy as np

A=np.diag([.9,.6])
B=np.array([.2,.4])
C=np.array([2.,1.])
h=np.array([C@np.linalg.matrix_power(A,k)@B for k in range(6)])
H2=np.array([[h[0],h[1]],[h[1],h[2]]])
H3=np.array([[h[i+j] for j in range(3)] for i in range(3)])
assert np.allclose(h[:3],[.8,.6,.468])
assert np.isclose(np.linalg.det(H2),.0144)
assert np.linalg.matrix_rank(H2,tol=1e-10)==2
assert np.linalg.matrix_rank(H3,tol=1e-10)==2

one_mode=np.array([.8,.6,.45])
two_mode=h[:3]
assert np.isclose(one_mode[0]*one_mode[2]-one_mode[1]**2,0)
assert np.isclose(two_mode[0]*two_mode[2]-two_mode[1]**2,.0144)

rng=np.random.default_rng(20261024)
N=200000
for sigma in (.01,.001):
    eps=rng.normal(0,sigma,(N,3))
    for name,hyp in [('one-mode',one_mode),('two-mode',two_mode)]:
        meas=eps+hyp
        dets=meas[:,0]*meas[:,2]-meas[:,1]**2
        found=int(np.count_nonzero(dets>.0072))
        rate=found/N
        if sigma==.01:
            assert (.30<rate<.33) if name=='one-mode' else (.66<rate<.70)
        else:
            assert (rate<.0001) if name=='one-mode' else (rate>.9999)
        print(f'sigma={sigma:.3f} {name}: P(det>.0072)={rate:.6f} ({found}/{N})')

print('impulse h:',h)
print('H2 determinant:',np.linalg.det(H2),'singular values:',np.linalg.svd(H2)[1])
print('H3 rank:',np.linalg.matrix_rank(H3,tol=1e-10))
print('NEG: inferable input-output dynamic order does not identify internal')
print('coordinate semantics or phenomenally felt emotions.')
