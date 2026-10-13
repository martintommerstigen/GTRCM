"""Three-qubit measurement/record/reversal REP. Requires NumPy.
Basis order: system S, meter M, record R. No collapse or Born derivation.
Run python quantum_record.py for the full numerical report.
"""
import json
import numpy as np

I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])

def controlled(gate, control, target):
    u = np.zeros((8, 8), dtype=complex)
    for j in range(8):
        bits = [(j >> (2-k)) & 1 for k in range(3)]
        if not bits[control]:
            u[j,j] = 1
        else:
            for out in range(2):
                dest = bits.copy()
                dest[target] = out
                i = sum(b << (2-k) for k,b in enumerate(dest))
                u[i,j] = gate[out,bits[target]]
    return u

def reduce_s(rho):
    t = rho.reshape(2,2,2,2,2,2)
    return np.einsum('abcdbc->ad', t)

def visibility(rho):
    return float(2*abs(reduce_s(rho)[0,1]))

def run(theta):
    ry = np.array([[np.cos(theta/2),-np.sin(theta/2)],
                   [np.sin(theta/2), np.cos(theta/2)]])
    a = controlled(X,0,1)
    b = controlled(ry,1,2)
    initial = np.zeros(8,dtype=complex)
    initial[0] = initial[4] = 1/np.sqrt(2)
    psi = b@a@initial
    rho = np.outer(psi,psi.conj())
    undo_meter = a@rho@a.conj().T
    full_inverse = a@b.conj().T
    recovered = full_inverse@rho@full_inverse.conj().T
    # Nonselective projective collapse is a separate, explicitly added map.
    p0 = np.diag([1]*4+[0]*4)
    p1 = np.eye(8)-p0
    mixture = p0@rho@p0+p1@rho@p1
    mixture_recovered = full_inverse@mixture@full_inverse.conj().T
    # Trace distance of conditional pure record states, with equal priors.
    r0 = np.array([1.,0.]); r1 = ry@r0
    distinguishability = .5*np.sum(np.abs(np.linalg.eigvalsh(
        np.outer(r0,r0)-np.outer(r1,r1))))
    v = visibility(undo_meter)
    checks = [np.max(abs(b.conj().T@b-np.eye(8))),
              abs(v-abs(np.cos(theta/2))),
              abs(v*v+distinguishability**2-1),
              abs(visibility(recovered)-1),
              visibility(mixture_recovered),
              np.max(abs(reduce_s(rho)-reduce_s(mixture)))]
    assert max(checks)<1e-12
    return dict(theta_over_pi=theta/np.pi,
        local_visibility=visibility(rho),
        visibility_after_meter_only_reversal=v,
        record_distinguishability=float(distinguishability),
        visibility_after_full_reversal=visibility(recovered),
        visibility_of_collapsed_mixture_after_full_reversal=visibility(mixture_recovered),
        global_purity=float(np.trace(rho@rho).real),
        collapsed_purity=float(np.trace(mixture@mixture).real),
        max_check_error=float(max(checks)))

if __name__ == '__main__':
    print(json.dumps([run(t) for t in [0,np.pi/3,np.pi/2,2*np.pi/3,np.pi]],indent=2))
