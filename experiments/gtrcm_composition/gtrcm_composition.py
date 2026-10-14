"""GTRCM bridge audit: composites, admissible maps, transport.
REP/DER/DEM only. Python + NumPy + SciPy. No generated Born rule or time.
"""
import json
import numpy as np
from scipy.linalg import expm

I=np.eye(2); X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1.,-1.])

def pt(r):
    return r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)

def composites():
    yy=np.kron(Y,Y)
    plus=(np.eye(4)+yy)/4; minus=(np.eye(4)-yy)/4
    differences=[abs(np.trace((plus-minus)@np.kron(a,b)))
                 for a in [I,X,Z] for b in [I,X,Z]]
    return {'real_composite_dimension':9,'local_product_dimension':8,
            'state_eigenvalues':np.linalg.eigvalsh(plus).tolist(),
            'max_real_local_product_difference':float(max(differences)),
            'global_YY_expectations':[float(np.trace(r@yy).real) for r in [plus,minus]],
            'global_trace_distance':float(.5*np.sum(abs(np.linalg.eigvalsh(plus-minus))))}

def admissibility():
    bell=np.array([1,0,0,1])/np.sqrt(2)
    rho=np.outer(bell,bell)
    rows=[]
    for eta in [0,1/3,.5,1.]:
        # (id tensor [eta transpose +(1-eta) completely depolarize])(Bell).
        choi=eta*pt(rho)+(1-eta)*np.eye(4)/4
        eig=np.linalg.eigvalsh(choi)
        rows.append({'eta':eta,'composite_eigenvalues':eig.tolist(),
                     'analytic_min':(1-3*eta)/4})
        assert abs(eig.min()-(1-3*eta)/4)<1e-12
    return rows

def transport():
    # Same 3-node path Laplacian in three different evolution laws.
    l=np.array([[1.,-1.,0.],[-1.,2.,-1.],[0.,-1.,1.]])
    start=np.array([1.,0.,0.]); rows=[]
    for s in [0,.5,1.,np.pi,2*np.pi]:
        classical=expm(-s*l)@start
        amplitude=expm(-1j*s*l)@start
        rows.append({'parameter':s,'diffusive_probabilities':classical.tolist(),
                     'unitary_probabilities':(abs(amplitude)**2).tolist(),
                     'diffusion_l2_squared':float(classical@classical),
                     'amplitude_l2_squared':float(np.vdot(amplitude,amplitude).real)})
        assert abs(classical.sum()-1)<1e-12
        assert abs(np.vdot(amplitude,amplitude)-1)<1e-12
    return {'laplacian_eigenvalues':np.linalg.eigvalsh(l).tolist(),'rows':rows,
            'classical_wave_frequencies':np.sqrt([0,1,3]).tolist(),
            'unitary_recurrence_error_at_2pi':float(np.linalg.norm(expm(-2j*np.pi*l)@start-start))}

def unified_transport():
    d=np.array([[1.,0.],[-1.,1.],[0.,-1.]])
    l=d@d.T
    init=np.array([1.,0.,0.,0.,0.])
    rows=[]
    for gamma in [0.,1.,20.,100.]:
        a=np.block([[np.zeros((3,3)),-d],
                    [d.T,-gamma*np.eye(2)]])
        endpoint=1. if gamma<2 else gamma
        y=expm(a*endpoint)@init
        derivative=y@(a@y)
        expected=-gamma*(y[3:]@y[3:])
        assert abs(derivative-expected)<1e-12
        assert abs(y[:3].sum()-1)<1e-11
        rows.append({'damping':gamma,'parameter_endpoint':endpoint,
                     'q':y[:3].tolist(),'energy_half_norm':float(y@y/2),
                     'energy_derivative_error':float(abs(derivative-expected)),
                     'diffusion_error_at_slow_parameter_1':None if gamma<2 else
                         float(np.linalg.norm(y[:3]-expm(-l)@init[:3]))})
    undamped=np.block([[np.zeros((3,3)),-d],[d.T,np.zeros((2,2))]])
    return {'rows':rows,'wave_return_error_at_2pi':
                float(np.linalg.norm(expm(2*np.pi*undamped)@init-init)),
            'assumed_structure':'q prime=-D j; j prime=D transpose q - gamma j'}

def main():
    print(json.dumps({'composites':composites(),'admissibility':admissibility(),
                      'transport':transport(),'unified_transport':unified_transport()},indent=2))

if __name__=='__main__': main()
