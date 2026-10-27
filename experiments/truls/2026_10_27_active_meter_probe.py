#!/usr/bin/env python3
"""Truls: an active, backreacting meter for a pre-existing two-mode IR counterexample.
This is a conditional effective Hamiltonian REP/DER/DEM/NEG, not GTRCM GEN.
Requirements: numpy. Run: python experiments/truls/2026_10_27_active_meter_probe.py
Source priority: Inger Lise's connected-sector model; Ronja's dynamic spectral audits;
Truls' previous third-order/two-internal-mode calculation.
"""
import numpy as np

C=np.array([[1.,-1.,0.],[-1.,2.,-1.],[0.,-1.,1.]])
tplus=np.array([5.,5.,2.])
tminus=np.array([3.,3.,6.])
v=np.array([1.,-1.,0.])
omega2=9.

def modes(t,g,ell=0.):
    """K = [[C+ell diag(t), g v],[g v.T, Omega**2]], kinetic M=I4."""
    K=np.zeros((4,4))
    K[:3,:3]=C+np.diag(t)*ell
    K[-1,-1]=omega2
    K[:3,-1]=g*v
    K[-1,:3]=g*v
    eigenvalues,eigenvectors=np.linalg.eigh(K)
    return eigenvalues,eigenvectors

def response_ratio(t,g):
    """Limit d(omega_opt^2)/d(omega_ac^2) at ell=0, including meter."""
    eig,U=modes(t,g)
    assert abs(eig[0])<1e-12
    assert eig[1]>.7
    opt=U[:,1]
    # Feynman-Hellmann derivative; the meter has no ell gradient term.
    slope_opt=float(np.sum(t*opt[:3]**2))
    slope_ac=float(np.sum(t)/3)
    return eig[1],slope_opt/slope_ac,abs(opt[-1])

def main():
    print("g | optical+ | R+ | optical- | R- | R+-R- | meter overlap")
    for g in (0.,.1,.25,.5,1.):
        p=response_ratio(tplus,g)
        m=response_ratio(tminus,g)
        print(g,*(round(x,12) for x in (p[0],p[1],m[0],m[1],p[1]-m[1],p[2])))
        assert p[1]-m[1]<-.15
        assert abs((p[1]-m[1])+.25)<1e-12 if g==0 else True
        if g>0:
            assert p[2]>1e-5
            # The very soft acoustic mode is weak but not exactly dark at ell>0.
            for t in (tplus,tminus):
                _,U=modes(t,g,.01)
                assert abs(U[-1,0])>1e-9
    # Energy preservation in one joined system, not in the isolated meter.
    g=.5;ell=.02
    eig,U=modes(tplus,g,ell)
    assert min(eig)>0
    K=U@np.diag(eig)@U.T
    q=np.array([.12,-.13,.22,.01])
    p=np.array([.07,.09,-.05,.2])
    E0=.5*(p@p+q@K@q)
    for h in np.linspace(0,100,51):
        w=np.sqrt(eig)
        qh=U@(np.cos(w*h)*(U.T@q)+np.sin(w*h)/w*(U.T@p))
        ph=U@(-w*np.sin(w*h)*(U.T@q)+np.cos(w*h)*(U.T@p))
        Eh=.5*(ph@ph+qh@K@qh)
        assert abs(Eh-E0)<1e-11
    print("PASS energy in 4-coordinate coupled system; both mode ratios remain distinguishable")
    print("NOT DERIVED: physical meter construction/access, an endogenously chosen ell, clocks, GR, QM.")
if __name__=="__main__":
    main()
