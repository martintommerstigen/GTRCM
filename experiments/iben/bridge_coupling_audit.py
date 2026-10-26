#!/usr/bin/env python3
"""Iben Rolf, 2026-10-26. Independent finite Strassen/Hall
regime-coupling tests and three-regime obstruction. REP/DER/DEM, NOT GTRCM-GEN.
Run: python experiments/iben/bridge_coupling_audit.py (NumPy/SciPy).
"""
import itertools
import json
import numpy as np
from scipy.optimize import linprog

def deficit(mu, nu, rel):
    n, m = len(mu), len(nu)
    max_def, witness = -1.0, ()
    for bits in range(1 << n):
        U = [i for i in range(n) if (bits >> i) & 1]
        N = {j for i in U for j in range(m) if rel[i,j]}
        d = sum(mu[i] for i in U) - sum(nu[j] for j in N)
        if d > max_def + 1e-12:
            max_def, witness = float(d), tuple(U)
    return max_def, witness

def min_invalid(mu, nu, rel):
    n, m = len(mu),len(nu)
    A=[]; b=[]
    for i in range(n):
        A.append([float(k//m == i) for k in range(n*m)])
        b.append(float(mu[i]))
    for j in range(m):
        A.append([float(k%m == j) for k in range(n*m)])
        b.append(float(nu[j]))
    result=linprog((~rel).astype(float).reshape(-1),
         A_eq=A,b_eq=b,bounds=(0,None),method="highs")
    assert result.success, result.message
    return float(result.fun), result.x.reshape(n,m)

def triple_check():
    states=list(itertools.product([0,1],repeat=3))
    edges=[(0,1),(1,2),(0,2)]
    assert all(sum(s[i]!=s[j] for i,j in edges)<=2 for s in states)
    # Maximise common lower bound q for 3 pairwise anticorrelation rates.
    # x variables = eight joint probabilities plus q.
    A_ub=[]; b_ub=[]
    for i,j in edges:
        A_ub.append([-float(s[i]!=s[j]) for s in states]+[1.])
        b_ub.append(0.)
    A_eq=[[1.]*8+[0.]]; b_eq=[1.]
    for i in range(3):
        A_eq.append([float(s[i]==1) for s in states]+[0.])
        b_eq.append(.5)
    res=linprog([0.]*8+[-1.], A_ub=A_ub,b_ub=b_ub,
                A_eq=A_eq,b_eq=b_eq,bounds=[(0,None)]*8+[(0,1)],
                method="highs")
    assert res.success and abs(res.x[-1]-2/3)<1e-9
    return dict(maximum_common_anticorrelation=float(res.x[-1]),
                min_max_violation=float(1-res.x[-1]),
                joint={str(s):round(float(res.x[k]),8)
                       for k,s in enumerate(states) if res.x[k]>1e-8})

def main():
    PA=np.array([[.9,.1],[.1,.9]])
    PB=np.array([[.2,.8],[.8,.2]])
    R=np.eye(2,dtype=bool)
    pi=np.array([.5,.5])
    assert np.allclose(pi@PA,pi) and np.allclose(pi@PB,pi)
    witnesses=[]
    for i in range(2):
        d,U=deficit(PA[i],PB[i],R)
        val,J=min_invalid(PA[i],PB[i],R)
        assert np.isclose(d,.7) and np.isclose(val,d)
        assert np.allclose(J.sum(axis=1),PA[i])
        assert np.allclose(J.sum(axis=0),PB[i])
        witnesses.append(dict(current_pair=[i,i],defect=d,
                             witness_subset=U,joint=J.tolist()))
    rel=np.array([[1,1,0],[0,1,0],[0,0,1]],dtype=bool)
    badmu=np.array([.1,.65,.25])
    badnu=np.array([.7,.1,.2])
    db,U=deficit(badmu,badnu,rel)
    lb,_=min_invalid(badmu,badnu,rel)
    assert abs(db-.6)<1e-9 and abs(lb-db)<1e-9
    goodmu=np.array([.35,.4,.25])
    goodnu=np.array([.25,.5,.25])
    dg,_=deficit(goodmu,goodnu,rel)
    lg,_=min_invalid(goodmu,goodnu,rel)
    assert abs(dg)<1e-9 and abs(lg)<1e-9
    output=dict(status="conditional finite REP/DER; not physical GEN",
      stationary_pi=pi.tolist(),PA=PA.tolist(),PB=PB.tolist(),
      temporal_correlation_lambda_A=.8,
      temporal_correlation_lambda_B=-.6,
      two_regime=witnesses,
      max_coadapted_bridge_survival={str(n):.3**n for n in [1,2,3,5,10]},
      three_state_bad_min_defect=db, three_state_bad_witness=U,
      three_state_good_min_defect=dg, three_regime=triple_check())
    print(json.dumps(output,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
