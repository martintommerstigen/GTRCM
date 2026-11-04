#!/usr/bin/env python3
"""Kime R89: a deliberately SMALL Core-style active inquiry on an
observationally unidentifiable source-vs-instrument problem.

Using Kime R88's already-tested PHYSICAL MODEL REPRESENTATIONS
(not actual external device access):
 Hyp S: true three-bit source CTMC delta=.3 with independent local
        measurement errors eps=.2.
 Hyp I: source CTMC delta=0 with correlated (but every PROPER marginal
        calibrated identical) apparatus error Qtheta chosen to make
        all passive records EXACTLY match S.

The toy Core receives candidate physical probes, their permissions
and their SOURCE-CONDITIONED predicted response distributions.
It computes Jensen-Shannon divergence between hypotheses; if ALL
allowed probes have 0 divergence, returns UNRESOLVED instead of
fabricating an answer. If source-reset is permitted and verified,
it chooses the time tau with largest JS information gain, then
updates Bayesian model odds from a simulated physically prepared
response stream. The source of data is a simulated external truth
selector and isn't known to the planner.

IMPORTANT: candidate hypothesis class, permitted probes, source
baseline, external reset independence, information-gain score and
simulation measurement law are supplied by programmers. The Core
does NOT invent an unknown intervention or genuinely autonomously
learn the fundamental laws; it can only identify supported alternatives.

This file imports the complete tested Kime R88 experiment module in
this same research directory; both source files are stored in repo.
"""
import numpy as np
from math import exp,ceil,log
from scipy.special import rel_entr
from source_noise_hidden_parity_local_calibration import (
    timed,noise,obs,tv
)

def js(p,q):
    m=(p+q)/2
    return .5*sum(rel_entr(p,m))+.5*sum(rel_entr(q,m))

def kl(p,q):
    return float(sum(rel_entr(p,q)))

def models(n,times,delta,eps):
    size=1<<n
    C0=exp(-size*max(times))
    Cplus=exp(-size*max(times)+size*delta*min(times))
    independent=noise(n,eps)
    theta=(1-2*eps)**n * (Cplus/C0-1)
    shared=noise(n,eps,theta)
    return independent,shared,theta

def predicted_pair(n,times,delta,eps,probe):
    Qs,Qi,_=models(n,times,delta,eps)
    typ,parameter=probe
    if typ=="passive":
        return obs(timed(n,times,delta),Qs),obs(timed(n,times,0),Qi)
    if typ=="XOR":
        mask=parameter
        a,b=predicted_pair(n,times,delta,eps,("passive",None))
        return (np.array([a[y^mask] for y in range(1<<n)]),
                np.array([b[y^mask] for y in range(1<<n)]))
    if typ=="RESET":
        return (obs(timed(n,times,delta,parameter),Qs),
                obs(timed(n,times,0,parameter),Qi))
    raise ValueError(probe)

def plan(n,times,delta,eps,allowed):
    scores=[]
    for probe in allowed:
        p,q=predicted_pair(n,times,delta,eps,probe)
        d=js(p,q)
        scores.append((d,probe,p,q))
        print('candidate',probe,'JS nats=',format(d,'.12g'),
              'TV=',format(tv(p,q),'.12g'))
    winner=max(scores,key=lambda x:x[0])
    if winner[0]<=1e-14:
        print('UNRESOLVED: no currently allowed physical contact discriminates hypotheses')
        return None
    print('SELECT physical probe',winner[1],
          'by maximum predicted Jensen-Shannon information')
    return winner

def data_update(p,q,n,seed,truth):
    rng=np.random.default_rng(seed)
    hidden=p if truth=="source" else q
    observations=rng.choice(len(hidden),size=n,p=hidden)
    counts=np.bincount(observations,minlength=len(hidden))
    llr=float(np.dot(counts,np.log(p/q)))
    # equal prior, posterior odds log-space
    posterior_source=1/(1+np.exp(-np.clip(llr,-700,700)))
    print('actual simulated truth',truth,'n=',n,
          'loglikelihood source/instrument=',round(llr,6),
          'posterior_source=',round(posterior_source,8))
    if truth=="source":
        assert posterior_source>.95
    else:
        assert posterior_source<.05
    return posterior_source

def main():
    n=3;times=(.1,.15,.2);delta=.3;eps=.2
    # Make sure the stronger source-vs-instrument calibrated-alias
    # construction has strictly positive coherent shared apparatus noise.
    Qs,Qi,theta=models(n,times,delta,eps)
    assert min(Qi)>0
    print('source n-way rate deviation=',delta,
          'instrument sole n-way shared noise perturbation=',round(theta,9))
    initial=[("passive",None),("XOR",1),("XOR",3),("XOR",7)]
    assert plan(n,times,delta,eps,initial) is None
    allowed=initial+[("RESET",.11),("RESET",.125),("RESET",.14)]
    result=plan(n,times,delta,eps,allowed)
    assert result is not None
    score,chosen,p,q=result
    assert chosen==("RESET",.14)
    assert tv(p,q)>0
    k1=kl(p,q);k2=kl(q,p)
    assert k1>0 and k2>0
    nrep=ceil(12*log(19)/min(k1,k2))
    assert nrep<5000000
    print('KL source||instrument nats=',round(k1,12),
          'KL instrument||source=',round(k2,12),
          'model-guided independent repeat count',nrep)
    data_update(p,q,nrep,20261104,"source")
    data_update(p,q,nrep,20261105,"instrument")
    print('PASS: autonomous selection WITHIN a given probe menu,'
          ' abstention if contacts insufficient, and true-model posterior update')
    print('LIMIT: not a generally learning physical Core and not a GTRCM GEN law.')
if __name__=='__main__':main()
