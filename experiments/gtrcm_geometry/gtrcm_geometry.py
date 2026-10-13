"""Conditional geometry audit, not a derivation of geometry from GTRCM.
Requires NumPy/SciPy. Prints JSON. No physical realizability of p-boxes assumed.
"""
import json
import numpy as np
from scipy.optimize import minimize, linprog
import itertools

def gram(t,a=0.,b=0.):
    return np.array([[1,a,t,t],[a,1,t,-t],[t,t,1,b],[t,-t,b,1.]])

def round1():
    runs=[]
    for initial in [[.4,0.,0.],[.2,.3,-.2],[.6,-.1,.2]]:
        result=minimize(lambda x:-x[0],initial,method='SLSQP',
            bounds=[(0,1),(-1,1),(-1,1)],
            constraints=[{'type':'ineq','fun':lambda x:np.linalg.eigvalsh(gram(*x))}],
            options={'ftol':1e-12,'maxiter':1000})
        runs.append(dict(success=bool(result.success),t=float(result.x[0]),
                         a=float(result.x[1]),b=float(result.x[2]),
                         min_eigenvalue=float(np.linalg.eigvalsh(gram(*result.x)).min())))
    return {'optimizations':runs,'exact_t':1/np.sqrt(2),
            'boundary_eigenvalues':np.linalg.eigvalsh(gram(1/np.sqrt(2))).tolist(),
            'PR_symmetric_eigenvalues':np.linalg.eigvalsh(gram(1)).tolist()}

def norm(v,p):
    return float(np.sum(np.abs(v)**p)**(1/p))

def dual_witness(v,p):
    return np.sign(v)*np.abs(v)**(p-1)/norm(v,p)**(p-1)

def round2():
    rows=[]
    for p in [1.25,1.5,2.,3.,4.,8.]:
        if p<=2:
            a0=np.array([1.,0.]); a1=np.array([0.,1.])
        else:
            a0=np.array([1.,1.])/2**(1/p)
            a1=np.array([1.,-1.])/2**(1/p)
        b0=dual_witness(a0+a1,p); b1=dual_witness(a0-a1,p)
        q=p/(p-1)
        e=np.array([[a@b for b in [b0,b1]] for a in [a0,a1]])
        s=e[0,0]+e[0,1]+e[1,0]-e[1,1]
        probs=np.array([[(1+a*b*e)/4 for b in [-1,1]] for a in [-1,1]])
        assert probs.min()>=-1e-12
        assert np.max(abs(probs.sum(axis=0)-.5))<1e-12
        assert np.max(abs(probs.sum(axis=1)-.5))<1e-12
        assert max(abs(norm(v,p)-1) for v in [a0,a1])<1e-12
        assert max(abs(norm(v,q)-1) for v in [b0,b1])<1e-12
        rows.append({'p':p,'dual_q':q,'witness_S':float(s),
                     'minimum_probability':float(probs.min()),
                     'parallelogram_axis_defect':2*2**(2/p)-4})
    return rows

def round3():
    assignments=list(itertools.product([-1,1],repeat=4))
    columns=[]
    for a0,a1,b0,b1 in assignments:
        columns.append([1,a0,a1,b0,b1,a0*b0,a0*b1,a1*b0,a1*b1])
    matrix=np.array(columns,dtype=float).T
    rows=[]
    for t in [.5,1/np.sqrt(2),1.]:
        rhs=np.array([1,0,0,0,0,t,t,t,-t])
        nonnegative=linprog(np.zeros(16),A_eq=matrix,b_eq=rhs,
                           bounds=(0,None),method='highs')
        signed=linprog(np.r_[np.zeros(16),np.ones(16)],
                       A_eq=np.c_[matrix,-matrix],b_eq=rhs,
                       bounds=(0,None),method='highs')
        assert signed.success
        assert abs(signed.fun-max(0,t-.5))<1e-10
        rows.append({'t':t,'S':4*t,
            'nonnegative_joint_exists':bool(nonnegative.success),
            'nonnegative_solver_status':int(nonnegative.status),
            'minimum_signed_negative_mass':float(signed.fun)})
    return rows

if __name__=='__main__':
    print(json.dumps({'round1':round1(),'round2':round2(),'round3':round3()},indent=2))
