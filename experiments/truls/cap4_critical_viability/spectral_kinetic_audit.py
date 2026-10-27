#!/usr/bin/env python3
"""Exact finite reversible-ensemble kinetic spectroscopy.
For identical stationary pi, theta varies normalized relaxation spectrum.
Requires NumPy; no ontology or empirical physics is claimed.
"""
import numpy as np
from exact_cap4 import birth, degrees_edges
root=frozenset(((0,1),(0,2),(1,2)))
layers={3:{root}}
for n in range(3,8):
    layers[n+1]={birth(g,e) for g in layers[n] for e in degrees_edges(g)[1]}
states=sorted(set().union(*layers.values()),key=lambda g:(len(g),tuple(sorted(g))))
assert len(states)==199
ix={g:i for i,g in enumerate(states)}
node_count=lambda g:1+max(max(e) for e in g)
Z=sum(2**node_count(g) for g in states)
pi=np.array([2**node_count(g)/Z for g in states],float)
for theta in (-2,-1,0,1,2):
    S=np.zeros((len(states),len(states)))
    Q=np.zeros_like(S)
    n_edges=0
    for n in range(3,8):
        for x in layers[n]:
            i=ix[x];deg,allowed=degrees_edges(x)
            for e in allowed:
                y=birth(x,e);j=ix[y]
                r=(deg[e[0]]*deg[e[1]])**theta
                Q[i,j]+=r;Q[j,i]+=r/2
                Q[i,i]-=r;Q[j,j]-=r/2
                S[i,j]+=r/(2**0.5);S[j,i]+=r/(2**0.5)
                S[i,i]-=r;S[j,j]-=r/2
                n_edges+=1
    assert n_edges==198
    assert np.max(np.abs(pi@Q))<1e-10
    assert np.max(np.abs(S-S.T))<1e-10
    eigen=np.linalg.eigvalsh(S)
    assert abs(eigen[-1])<1e-8
    gap=-eigen[-2]
    avg_activity=-pi@np.diag(Q)
    print(f'theta={theta:+d}; gap={gap:.12g}; mean_activity={avg_activity:.12g}; normalized_gap={gap/avg_activity:.12g}')
print('PASS 199 microstates; five different kinetics, identical stationary microstate law')
