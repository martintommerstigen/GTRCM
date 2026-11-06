#!/usr/bin/env python3
"""Riss R11b: exactly matched fundamental Wilson-loop one-point values,
but distinguishable charge-two Wilson loops, in selected open-boundary 2D
compact U(1) lattice gauge models. Not a model of 3+1D SU(3) QCD.

Important: individual fundamental Wilson loop EXPECTATION values match.
Products/overlapping loops or multi-point correlations need not match.
"""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

CHECKS=[]
def check(label,pass_condition):
    assert pass_condition,label
    CHECKS.append(label)

def coeff(charge,beta,gamma):
    def density(x):return math.exp(beta*math.cos(x)+gamma*math.cos(2*x))
    z=quad(density,-math.pi,math.pi,epsabs=1e-12,epsrel=1e-12)[0]
    zz=quad(lambda x:math.cos(charge*x)*density(x),-math.pi,math.pi,epsabs=1e-12,epsrel=1e-12)[0]
    return zz/z

def sample_plaquette(rng,beta,gamma,count):
    # Proposal density exp(beta*cos x); rejection for gamma>=0.
    if gamma == 0:
        return rng.vonmises(0.,beta,size=count)
    out=np.empty(count)
    offset=0
    while offset<count:
        cand=rng.vonmises(0.,beta,size=max(1024,int((count-offset)*1.8)))
        keep=rng.random(cand.size)<np.exp(gamma*(np.cos(2*cand)-1))
        accepted=cand[keep]
        use=min(len(accepted),count-offset)
        out[offset:offset+use]=accepted[:use]
        offset+=use
    return out

def run():
    base_beta,base_gamma=2.,0.
    alternate_gamma=0.4
    c1_target=coeff(1,base_beta,base_gamma)
    def eq(beta):return coeff(1,beta,alternate_gamma)-c1_target
    check("strict opposite bracket signs",eq(0.1)<0 and eq(5)>0)
    alt_beta=brentq(eq,0.1,5,xtol=5e-15)
    models=((base_beta,base_gamma),(alt_beta,alternate_gamma))
    check("fundamental coefficient equal to numerical precision",abs(eq(alt_beta))<2e-14)
    check("different beta local action",abs(alt_beta-base_beta)>0.3)
    check("different gamma local action",alternate_gamma!=base_gamma)
    for b,g in models:
        # E[cos theta] derivative wrt beta = Var(cos theta), positive.
        h=1e-4
        deriv=(coeff(1,b+h,g)-coeff(1,b-h,g))/(2*h)
        check(f"strictly increasing fundamental response at ({b:.6f},{g})",deriv>0.1)
        check(f"real positive one-plaquette fundamental response ({b:.6f},{g})",0<coeff(1,b,g)<1)
        check(f"positive local weight ({b:.6f},{g})",all(math.exp(b*math.cos(x)+g*math.cos(2*x))>0 for x in np.linspace(-math.pi,math.pi,31)))
    c2_base=coeff(2,*models[0]);c2_alt=coeff(2,*models[1])
    check("charge-two probe separates models strongly",c2_alt-c2_base>0.09)
    for A in range(1,21):
        check(f"all single charge-one Wilson loop areas match A={A}",abs(coeff(1,*models[0])**A-coeff(1,*models[1])**A)<4e-14)
    for A in range(1,11):
        check(f"double-charge Wilson loop distinguishes A={A}",abs(c2_base**A-c2_alt**A)>1e-6)
    rng=np.random.default_rng(11162026)
    n=110000; areas=(1,2,4)
    estimates={}
    for b,g in models:
        samples=sample_plaquette(rng,b,g,n*max(areas)).reshape(n,max(areas))
        phases=np.cumsum(samples,axis=1)
        for q in (1,2):
            for A in areas:
                X=np.cos(q*phases[:,A-1]); obs=float(X.mean()); sem=float(X.std(ddof=1)/np.sqrt(n))
                pred=coeff(q,b,g)**A
                check(f"MC agrees with theory b={b:.6f} g={g:.1f} q={q} A={A}",abs(obs-pred)<5*sem+0.001)
                estimates[(b,g,q,A)]=(obs,sem)
    # Separating predictions are not just numeric noise at one plaquette.
    a=estimates[(*models[0],2,1)]
    bb=estimates[(*models[1],2,1)]
    z=abs(bb[0]-a[0])/np.sqrt(a[1]**2+bb[1]**2)
    check("charge-two difference detectable in synthetic MC > 8 sigma",z>8)
    # Both models are gauge invariant by construction: depend on plaquette holonomy.
    print("R11b models (beta,gamma):",models)
    print(f"  c1_base={c1_target:.15f} c1_alt={coeff(1,*models[1]):.15f}; all single q=1 loop expectations r^A coincide")
    print(f"  c2_base={c2_base:.12f}; c2_alt={c2_alt:.12f}; difference={c2_alt-c2_base:.12f}")
    print(f"  synthetic independent charge-2 A=1 difference: {z:.1f} Monte Carlo standard errors")
    print("RISS R11b PASS",len(CHECKS),"assertions")
    print("NEG: same gauge symmetry and every single fundamental Wilson loop expectation cannot uniquely identify the chosen local action")
    print("LIMIT: overlapping loop correlations/charge-two probe distinguish them; model assumes 2D open-boundary compact U(1) and plaquette action")
if __name__=="__main__":run()
