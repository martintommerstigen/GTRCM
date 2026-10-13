"""General pure branch records: partial access, unequal weights, reversal.
Requires numpy and quantum_record.py in the same directory.
All probabilities use standard quantum rules; none are derived here.
"""
import json
import numpy as np
from quantum_record import controlled, reduce_s, visibility

def ry(t):
    return np.array([[np.cos(t/2),-np.sin(t/2)],
                     [np.sin(t/2),np.cos(t/2)]])

def tn(a):
    return float(np.sum(np.abs(np.linalg.eigvalsh(a))))

def case(p,a,b,phase):
    q=1-p
    m0=r0=np.array([1.,0.])
    m1=ry(a)@m0; r1=ry(b)@r0
    d0=np.kron(m0,r0); d1=np.kron(m1,r1)
    psi=np.concatenate([np.sqrt(p)*d0,np.exp(1j*phase)*np.sqrt(q)*d1])
    rho=np.outer(psi,psi.conj())
    gamma=np.vdot(d1,d0)
    v=visibility(rho)
    dm=tn(p*np.outer(m0,m0)-q*np.outer(m1,m1))
    dall=tn(p*np.outer(d0,d0)-q*np.outer(d1,d1))
    am=controlled(ry(a),0,1)
    recovered=am.conj().T@rho@am
    # Local detector-only unitaries cannot change the reduced S state.
    local=np.kron(np.eye(2),np.kron(ry(.71),ry(-.43)))
    local_rho=local@rho@local.conj().T
    mixture=rho.copy(); mixture[:4,4:]=0; mixture[4:,:4]=0
    global_gap=.5*tn(rho-mixture)
    local_gap=.5*tn(reduce_s(rho)-reduce_s(mixture))
    checks=[abs(v-2*np.sqrt(p*q)*abs(gamma)),
            abs(dall*dall+v*v-1),
            abs(1-v*v-dm*dm-4*p*q*np.cos(a/2)**2*np.sin(b/2)**2),
            abs(visibility(recovered)-2*np.sqrt(p*q)*abs(np.cos(b/2))),
            np.max(abs(reduce_s(local_rho)-reduce_s(rho))),
            abs(global_gap-np.sqrt(p*q)),
            abs(local_gap-np.sqrt(p*q)*abs(gamma))]
    assert max(checks)<1e-12
    return dict(p=p,alpha_over_pi=a/np.pi,beta_over_pi=b/np.pi,
                V=v,D_meter=dm,D_all=dall,
                partial_access_deficit=1-v*v-dm*dm,
                V_joint_system_meter_reversal=visibility(recovered),
                global_collapse_trace_distance=global_gap,
                local_collapse_trace_distance=local_gap,
                max_error=float(max(checks)))

if __name__=='__main__':
    grid=[case(p,a,b,f) for p in [0,.1,.5,.9,1]
          for a in np.linspace(0,np.pi,7)
          for b in np.linspace(0,np.pi,7)
          for f in [0,.7,2.1]]
    print(json.dumps(dict(cases=len(grid),max_error=max(x['max_error'] for x in grid),
        example=case(.9,np.pi/3,2*np.pi/3,.7)),indent=2))
