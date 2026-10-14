"""Classical quadratic sensitivity versus quantum continuation.
Run with Python and NumPy. No Born-rule derivation is claimed.
"""
import json
import numpy as np

def main():
    p=np.array([.2,.3,.5]); d=np.array([.1,-.04,-.06])
    k=np.array([[.8,.1,.2],[.2,.9,.8]])
    fisher=float(np.sum(d*d/p))
    coarse=float(np.sum((k@d)**2/(k@p)))
    checks=[]
    for eps in [.1,.01,.001,.0001]:
        q=p+eps*d
        distance=float(np.sum((np.sqrt(q)-np.sqrt(p))**2))
        checks.append({'epsilon':eps,'squared_root_distance':distance,
                       'ratio_to_quadratic_prediction':distance/(eps**2*fisher/4)})
    # Column stochastic infinitesimal generator. Reverse direction must
    # preserve positivity as well if evolution is continuously reversible.
    generator=np.array([[-1.,1.],[1.,-1.]])
    forward=np.eye(2)+.01*generator
    reverse=np.eye(2)-.01*generator
    h=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    phases=[]
    for phi in [0,np.pi/2,np.pi]:
        psi=np.array([1,np.exp(1j*phi)])/np.sqrt(2)
        phases.append({'phase_over_pi':phi/np.pi,
                       'before':(abs(psi)**2).tolist(),
                       'after':(abs(h@psi)**2).tolist()})
    assert coarse<=fisher
    assert abs(checks[-1]['ratio_to_quadratic_prediction']-1)<1e-4
    print(json.dumps({'classical_metric':{'fisher':fisher,'coarse_fisher':coarse,
                 'sqrt_coordinate_checks':checks},
          'classical_reversibility':{'forward_min_entry':float(forward.min()),
                                    'reverse_min_entry':float(reverse.min())},
          'phase_continuations':phases},indent=2))

if __name__=='__main__':
    main()
