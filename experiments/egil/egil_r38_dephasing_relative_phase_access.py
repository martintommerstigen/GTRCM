#!/usr/bin/env python3
"""Egil R38 — phase accessibility depends on which physical contact is allowed.

A *chosen* joint pure quantum state consists of a system comparison channel
and a coupled environment channel. Their overlap eta in [0,1] controls what
the reduced system can learn about a relative phase phi.

Psi(phi,eta) = (|0,e0> + exp(i*phi)|1,e1>)/sqrt(2),
e0=(1,0), e1=(eta,sqrt(1-eta^2)).
The selected local system density is
rho(phi,eta)=1/2 * [[1, eta exp(-i phi)], [eta exp(i phi),1]].

The same global pure system has phase-different branches. For eta=0, their
*local* reduced densities are identical, while a joint coherent comparator
can distinguish them. For eta>0, a local X comparator sees part of the phase.
Nothing here equates 'loss of local access' to ontological annihilation,
persistence, subject experience, or a derived quantum micro-law.

Standard pure-state QM and partial trace are chosen as the effective
representation; no Hilbert or Born structure is derived from P0/P1a.
"""
import json
import sympy as s

phi=s.symbols('phi',real=True)
I=s.I

def simp(x):
    return s.simplify(s.trigsimp(x))

def state(eta):
    root=s.sqrt(s.Integer(1)-eta*eta)/s.sqrt(2)
    return s.Matrix([1/s.sqrt(2),0,
                     eta*s.exp(I*phi)/s.sqrt(2),
                     s.exp(I*phi)*root])

def partial_trace_env(v):
    return s.Matrix(2,2,lambda a,b:
        simp(sum(v[2*a+e]*s.conjugate(v[2*b+e]) for e in range(2))))

def results():
    rows=[]
    for eta in (s.S(0),s.Rational(1,2),s.Rational(3,4),s.S(1)):
        v=state(eta)
        assert simp((v.conjugate().T*v)[0]-1)==0
        rho=partial_trace_env(v)
        expected=s.Matrix([[s.Rational(1,2),eta*s.exp(-I*phi)/2],
                           [eta*s.exp(I*phi)/2,s.Rational(1,2)]])
        assert rho==expected
        assert simp(s.trace(rho)-1)==0
        assert simp(rho.det()-(1-eta**2)/4)==0
        Xplus=s.Matrix([1,1])/s.sqrt(2)
        p=simp((Xplus.conjugate().T*rho*Xplus)[0])
        p=simp(s.expand_complex(p))
        assert simp(p-(1+eta*s.cos(phi))/2)==0
        p0=simp(p.subs(phi,0))
        ppi=simp(p.subs(phi,s.pi))
        pmid=simp(p.subs(phi,s.pi/2))
        # Phase Fisher of a chosen local X comparison at quadrature.
        slope=simp(s.diff(p,phi).subs(phi,s.pi/2))
        FI=simp(slope**2/(pmid*(1-pmid)))
        assert FI==eta*eta
        # The full joint states of relative phase 0 and pi are orthogonal.
        v0=v.subs(phi,0)
        vpi=v.subs(phi,s.pi)
        assert simp((v0.conjugate().T*vpi)[0])==0
        if eta==0:
            assert rho.subs(phi,0)==rho.subs(phi,s.pi)
        else:
            assert rho.subs(phi,0)!=rho.subs(phi,s.pi)
        rows.append({"environment_overlap_eta":str(eta),
                     "reduced_density_determinant":str(simp(rho.det())),
                     "local_X_Pplus_phase0":str(p0),
                     "local_X_Pplus_phase_pi":str(ppi),
                     "local_phase_Fisher_quadrature":str(FI),
                     "global_joint_phase0_vs_pi":"orthogonal"})
    assert rows[0]['local_X_Pplus_phase0']=="1/2"
    assert rows[0]['local_X_Pplus_phase_pi']=="1/2"
    assert rows[2]['local_phase_Fisher_quadrature']=="9/16"
    assert rows[-1]['local_phase_Fisher_quadrature']=="1"
    return {"status":"PASS","model":"2x2 joint pure state, subsystem vs environment",
            "cases":rows,
            "result":"An operative phase distinction can be absent locally but present globally; physical comparison access, not mere label persistence, determines which phase has an available consequence.",
            "not_derived":"the Hilbert construction, physical dephasing mechanism, global accessibility, Born, objective experience or actual world dynamics"}

if __name__=="__main__":
    print(json.dumps(results(),ensure_ascii=False,indent=2))
