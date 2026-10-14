"""Field-coordinate audit of the shared-response model.
Python/NumPy/SciPy. A representation check, not generated spacetime.
"""
import json
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh

def main():
    beta=2.; n=400
    x=np.linspace(-15,15,n+2)[1:-1]; dx=30/(n+1)
    phi=np.tanh(x); derivative=1/np.cosh(x)**2
    k=1+beta/np.cosh(x)**4
    h=np.diag(2/dx**2+4-6/np.cosh(x)**2)
    h+=np.diag(-np.ones(n-1)/dx**2,1)+np.diag(-np.ones(n-1)/dx**2,-1)
    mass=np.diag(k)
    original=eigh(h,mass,subset_by_index=[0,2],eigvals_only=True)
    canonical=h/np.sqrt(k[:,None]*k[None,:])
    changed=eigh(canonical,subset_by_index=[0,2],eigvals_only=True)
    inertia=quad(lambda y:(1+beta/np.cosh(y)**4)/np.cosh(y)**4,-20,20)[0]
    rows=[]
    for scale in [.5,1.,3.]:
        # z=scale*phi: both derivative coefficients divide by scale^2.
        at=k/scale**2; bx=np.ones(n)/scale**2
        transformed=eigh(h/scale**2,mass/scale**2,
                         subset_by_index=[0,2],eigvals_only=True)
        mnew=quad(lambda y:((1+beta/np.cosh(y)**4)/scale**2)
                  *(scale/np.cosh(y)**2)**2,-20,20)[0]
        rows.append({'field_scale':scale,'temporal_coefficient_at_center':3/scale**2,
                     'spatial_coefficient':1/scale**2,'inertia':mnew,
                     'max_spectral_difference':float(np.max(abs(transformed-original))),
                     'max_characteristic_speed_difference':float(np.max(abs(np.sqrt(bx/at)-1/np.sqrt(k))))})
    result={'original_eigenvalues':original.tolist(),
            'canonical_eigenvalues':changed.tolist(),
            'canonical_max_error':float(np.max(abs(changed-original))),
            'inertia_original':inertia,'inertia_canonical':inertia,
            'canonical_inertia_reason':'d chi/dx = sqrt(K)*d phi/dx',
            'field_relabelings':rows,
            'center_characteristic_speed_relative_to_far':1/np.sqrt(3)}
    assert result['canonical_max_error']<1e-9
    assert max(r['max_spectral_difference'] for r in rows)<1e-9
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()
