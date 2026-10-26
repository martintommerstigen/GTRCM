#!/usr/bin/env python3
"""Vanja 2026-10-26, after Iben H2: hidden phase vs changed laws.
Classic two-state Markov embeddability and finite-state reversible autocorrelation.
Numerical constructive stationary 64-phase nonequilibrium CTMC.
REP/DER/DEM/NEG ONLY, not a new physics law or a fundamental GTRCM GEN.
Dependencies: numpy, scipy. Run: python experiments/vanja/2026-10-26_iben_h2_hidden_phase_embedding.py
"""
import math, json
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
N=64
FORWARD=1.0
BACKWARD=.02
Q=np.zeros((N,N))
for i in range(N):
    Q[i,(i+1)%N]=FORWARD
    Q[i,(i-1)%N]=BACKWARD
    Q[i,i]=-(FORWARD+BACKWARD)
assert max(abs(Q.sum(axis=1)))<1e-12
left=np.arange(N//2)
right=np.arange(N//2,N)

def macro_same(t):
    P=expm(Q*t)
    assert np.all(P>=-1e-12)
    assert np.max(abs(P.sum(axis=1)-1))<1e-10
    return float(P[np.ix_(left,left)].sum()/(N//2))

def conditional_y2_zero(y0,t):
    P=expm(Q*t)
    starts=left if y0==0 else right
    inflow=P[np.ix_(starts,left)].sum(axis=0)
    next0=P[np.ix_(left,left)].sum(axis=1)
    return float(inflow@next0/inflow.sum())

def symmetric(q):
    return np.array([[q,1-q],[1-q,q]])

def rate(q):
    return -math.log(2*q-1)/2

def kl(a,b):
    return a*math.log(a/b)+(1-a)*math.log((1-a)/(1-b))

def main():
    # Iben stationary chain: two negative vs positive eigenvalues
    vals={}
    for name,q in [('A',.9),('B',.2),('minimax',.55),('reverse_KL',.6)]:
        v={'q':q,'determinant':float(np.linalg.det(symmetric(q))),
           'lag_eigenvalue':2*q-1}
        if q>.5:
            v['continuous_time_two_state_rate_per_sample']=rate(q)
            G=np.array([[-rate(q),rate(q)],[rate(q),-rate(q)]])
            assert np.max(abs(expm(G)-symmetric(q)))<1e-12
        else:
            assert np.linalg.det(symmetric(q))<0
            v['two_state_continuous_time_embeddable']=False
        vals[name]=v
    assert abs((.9+.2)/2-.55)<1e-12
    assert abs(math.sqrt((.9/.1)*(.2/.8))/(1+math.sqrt((.9/.1)*(.2/.8)))-.6)<1e-12
    assert kl(.6,.9)+kl(.6,.2)<kl(.55,.9)+kl(.55,.2)
    assert abs(kl(.9,.55)+kl(.2,.55)-min(kl(.9,.6)+kl(.2,.6),kl(.9,.55)+kl(.2,.55)))<1e-12
    # Stationary microdistribution uniform on full 64-state biased ring
    pi=np.ones(N)/N
    assert np.max(abs(pi@Q))<1e-12
    t=brentq(lambda x:macro_same(x)-.2,15,35,xtol=1e-11)
    assert abs(macro_same(t)-.2)<1e-10
    lags=[]
    for n in (1,2,3,4):
        observed=macro_same(n*t)
        predicted=(1+(-.6)**n)/2
        lags.append({'lag':n,'micro_CTMC_coarse_observable':observed,
                     'fake_two_state_markov':predicted,
                     'difference':observed-predicted})
    assert abs(lags[1]['difference'])>.04
    assert abs(lags[2]['difference'])>.12
    h00=conditional_y2_zero(0,t)
    h10=conditional_y2_zero(1,t)
    assert abs(h00-h10)>.1
    assert abs(.2*h00+.8*h10-.2)<1e-10
    entropy_production=(FORWARD-BACKWARD)*math.log(FORWARD/BACKWARD)
    assert entropy_production>0
    print(json.dumps({
      'status':'PASS conditional classical Markov computations',
      'Iben_original_and_optimization_matrices':vals,
      'central_analytic_no_go':[
       'det exp(integral time-dependent two-state generator) is positive; Iben B det=-.6 impossible on exactly two autonomous CTMC states.',
       'For any stationary reversible finite CTMC and real observable f, C_f(t)=sum a_j^2 exp(-lambda_j t)>=0; Iben B balanced-bit C=-.6 impossible even with hidden reversible CTMC states.'],
      'hidden_phase_generator':{'states':N,'ring_forward_rate':FORWARD,'ring_backward_rate':BACKWARD,
                                'stationary_distribution':'uniform','coarse_readout':'first 32 phases vs second 32',
                                'chosen_sampling_duration':t,
                                'formal_stochastic_entropy_production_over_kB_per_model_time':entropy_production},
      'lag_comparison':lags,
      'three_time_history':{'P(Y2=0|Y1=0,Y0=0)':h00,
                            'P(Y2=0|Y1=0,Y0=1)':h10,
                            'P(Y2=0|Y1=0)':.2},
      'scope_and_negative_results':[
       'This is a stationary nonreversible 64-state CTMC, not an empirical observation of GTRCM.',
       'The macro readout is non-Markovian; two-time equality is not a shared physical law.',
       'Positive stochastic entropy production is conditional on interpreting rates as thermodynamic local detailed-balance transitions.',
       'The common q=.55 and q=.60 kernels are both 2-state CTMC-embeddable and detailed-balanced, with distinct rates.',
       'Neither KL direction, embeddability nor detailed balance uniquely selects the observed common dynamics.',
       'No global primitive time implied: CTMC uses an imported representation parameter and sample interval.',
       'No physical universal entropy, energy, geometry, quantum, Born or Einstein law derived.']
      },indent=2))
if __name__=='__main__':main()
