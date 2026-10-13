"""Iterated GTRCM bridge audit. Finite REP models, not an ontological GEN.
Run with Python and numpy. Each round is separately reported.
"""
import itertools
import json
import numpy as np

def round1():
    # Column-stochastic maps: flip, and reset to zero.
    flip=np.array([[0.,1.],[1.,0.]])
    reset=np.array([[1.,1.],[0.,0.]])
    start=np.array([1.,0.])
    return {'reset_then_flip':(flip@reset@start).tolist(),
            'flip_then_reset':(reset@flip@start).tolist(),
            'total_variation':float(.5*np.sum(abs(flip@reset@start-reset@flip@start)))}

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])

def state(gamma):
    r=np.zeros((4,4),dtype=complex)
    r[0,0]=r[3,3]=.5
    r[0,3]=r[3,0]=gamma/2
    return r

def corr(r,a,b):
    return float(np.trace(r@np.kron(a,b)).real)

def chsh(r,a0,a1,b0,b1):
    return corr(r,a0,b0)+corr(r,a0,b1)+corr(r,a1,b0)-corr(r,a1,b1)

def round2():
    values=[a0*b0+a0*b1+a1*b0-a1*b1
            for a0,a1,b0,b1 in itertools.product([-1,1],repeat=4)]
    rows=[]
    for g in [0,.1,.25,.5,.75,1.]:
        r=state(g)
        b0=(Z+g*X)/np.sqrt(1+g*g)
        b1=(Z-g*X)/np.sqrt(1+g*g)
        s=chsh(r,Z,X,b0,b1)
        # Independent correlation-matrix singular-value calculation.
        t=np.array([[corr(r,a,b) for b in [X,Y,Z]] for a in [X,Y,Z]])
        eigen=np.linalg.eigvalsh(t.T@t)
        spectral=2*np.sqrt(eigen[-1]+eigen[-2])
        assert abs(s-spectral)<1e-12
        rows.append({'gamma':g,'chsh_adapted':s,
                     'chsh_fixed':chsh(r,Z,X,(Z+X)/np.sqrt(2),(Z-X)/np.sqrt(2))})
    return {'classical_deterministic_cases':len(values),
            'classical_unique_values':sorted(set(values)), 'quantum_rows':rows}

def round3():
    rows=[]; worst_marginal=0.; minimum_probability=1.
    for g in [0,.1,.25,.5,.75,1.]:
        for eta in [.8,.9,.95,1.]:
            r=state(g)
            aa=[Z,X]
            bb=[(Z+g*X)/np.sqrt(1+g*g),(Z-g*X)/np.sqrt(1+g*g)]
            # Actual binary POVMs E_a=(I+a*eta*A)/2, no discarded trials.
            probabilities=np.zeros((2,2,2,2))
            for x,y,ai,bi in itertools.product(range(2),repeat=4):
                a=[-1,1][ai]; b=[-1,1][bi]
                probabilities[x,y,ai,bi]=np.trace(r@np.kron(
                    (I+a*eta*aa[x])/2,(I+b*eta*bb[y])/2)).real
            assert np.max(abs(probabilities.sum(axis=(2,3))-1))<1e-12
            marginal=max(np.max(abs(probabilities.sum(axis=3)-.5)),
                         np.max(abs(probabilities.sum(axis=2)-.5)))
            worst_marginal=max(worst_marginal,float(marginal))
            minimum_probability=min(minimum_probability,float(probabilities.min()))
            signed=np.einsum('xyab,a,b->xy',probabilities,[-1,1],[-1,1])
            s=signed[0,0]+signed[0,1]+signed[1,0]-signed[1,1]
            assert abs(s-2*eta*eta*np.sqrt(1+g*g))<1e-12
            rows.append({'gamma':g,'eta':eta,'S':float(s),
                         'violation':bool(s>2+1e-12)})
    return {'rows':rows,'max_marginal_error':worst_marginal,
            'min_probability':minimum_probability,
            'gamma_threshold_eta_point9':float(np.sqrt(.9**(-4)-1))}

def round4():
    # Formal no-signalling probability box, not a physical construction.
    prob=np.zeros((2,2,2,2))
    for x,y,a,b in itertools.product(range(2),repeat=4):
        prob[x,y,a,b]=.5 if (a^b)==x*y else 0.
    e=np.einsum('xyab,a,b->xy',prob,[1,-1],[1,-1])
    s=e[0,0]+e[0,1]+e[1,0]-e[1,1]
    assert np.allclose(prob.sum(axis=(2,3)),1)
    assert np.allclose(prob.sum(axis=3),.5)
    assert np.allclose(prob.sum(axis=2),.5)
    # Explicit qubit CHSH operator norm at optimal quantum settings.
    b0=(Z+X)/np.sqrt(2); b1=(Z-X)/np.sqrt(2)
    operator=np.kron(Z,b0+b1)+np.kron(X,b0-b1)
    return {'no_signalling_box_S':float(s),
            'local_marginals':[.5,.5],
            'qubit_CHSH_operator_norm':float(np.max(abs(np.linalg.eigvalsh(operator)))),
            'interpretation':'normalization and no signalling alone do not enforce quantum bound'}

if __name__=='__main__':
    print(json.dumps({'round1':round1(),'round2':round2(),'round3':round3(),
                      'round4':round4()},indent=2))
