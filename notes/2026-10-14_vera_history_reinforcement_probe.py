#!/usr/bin/env python3
"""Vera, 2026-10-14. Symmetric historical reinforcement; REP/DER/DEM, not GEN.
Requires Python3 numpy scipy. Fixed seed. Run directly.
"""
import math
import numpy as np
from scipy.special import zeta

def p_forever(alpha, n0=20):
    if alpha <= 1: return 0.0
    logp = -sum(math.log1p(2/n**alpha) for n in range(2,n0))
    for k in range(1,256):
        term = (-1)**k * 2**k * float(zeta(alpha*k,n0))/k
        logp += term
        if abs(term)<1e-15: break
    return math.exp(logp)

def trial(alpha, histories=4000, steps=3000):
    rng = np.random.default_rng(64002026+round(alpha*1000))
    counts=np.zeros((histories,3),dtype=int)
    for t in range(1,steps+1):
        w=(counts+1).astype(float)**alpha
        cs=np.cumsum(w,axis=1)
        u=rng.random(histories)*cs[:,-1]
        j=(u>=cs[:,0]).astype(int)+(u>=cs[:,1]).astype(int)
        counts[np.arange(histories),j]+=1
        if t in (100,1000,steps):
            f=counts/t; H=np.sum(f*f,axis=1)
            print(alpha,t,round(float(H.mean()),8),
                  'max>=.8',round(float(np.mean(np.max(f,axis=1)>=.8)),6))
    print('P_forever(alpha)',p_forever(alpha))
for alpha in (.5,1,1.5,2):
    trial(alpha)
exact=3*math.pi*math.sqrt(2)/math.sinh(math.pi*math.sqrt(2))
assert math.isclose(p_forever(2),exact,rel_tol=1e-13)
print('P_forever(2) exactly',exact)

# Enumeration of whole-word distributions for two balanced histories.
def words(init,length):
    d={(): (init,1.)}
    for _ in range(length):
        nxt={}
        for word,(ct,prob) in d.items():
            w=[(x+1)**2 for x in ct]; norm=sum(w)
            for i in range(3):
                after=list(ct); after[i]+=1
                nxt[word+(i,)]=(tuple(after),prob*w[i]/norm)
        d=nxt
    return {w:p for w,(_,p) in d.items()}
for length in range(1,9):
    A=words((0,0,0),length);B=words((1,1,1),length)
    tv=.5*sum(abs(A[w]-B[w]) for w in A)
    print('length',length,'TV',round(tv,9))
assert math.isclose(.5*sum(abs(words((0,0,0),2)[w]-
                              words((1,1,1),2)[w]) for w in words((0,0,0),2)),
                    7/51,rel_tol=1e-13)
for k in (0,1,10,100):
    v=(k+2)**2/((k+2)**2+2*(k+1)**2)
    print('balanced history',k,'p_repeat',v,'delta',v-1/3)
