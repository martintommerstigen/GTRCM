#!/usr/bin/env python3
"""Egil R36 — quantum geometric tensor: information and phase in one conditional representation.

GTRCM premise (Martin): 'noe for noe', density and changing relative phases,
no fundamental particles/persistence/external observer. This program does NOT
deduce Hilbert space, Born, clocks or amplitudes from GTRCM ontology.

Established theorem within normalized pure-state Hilbert geometry:
  Q_ab = <d_a psi|(I-|psi><psi|)|d_b psi>
  g_ab=Re Q_ab; Omega_ab=-2 Im Q_ab (our sign convention).
  det(g) >= (Omega_12/2)^2.

Exact qubit example SATURATES and qutrit example is STRICT. The quantum
Fisher information is 4g, not g. A particular classical measurement
generally sees <= that; Z-path readout is blind to relative phase.

Checks are symbolic SymPy, rational controls and reparameterization
invariance. References:
 - PRL 136 116602 (2026), DOI 10.1103/8312-ntt5
 - National Science Review 7 254 (2020), DOI 10.1093/nsr/nwz193
 - Nature Reviews Physics 8 192 (2026), DOI 10.1038/s42254-026-00930-z
"""
import json
import sympy as s

th, ph, t = s.symbols("theta phi t", real=True)
I=s.I
def simp(z):
    return s.simplify(s.trigsimp(s.expand_complex(z)))

def inner(a,b):
    return (a.conjugate().T*b)[0]

def qgt(psi):
    psi=s.Matrix(psi)
    assert simp(inner(psi,psi)-1)==0
    proj=s.eye(len(psi))-psi*psi.conjugate().T
    deriv=[psi.diff(th),psi.diff(ph)]
    return s.Matrix([[simp(inner(da,proj*db)) for db in deriv] for da in deriv])

def metric_and_curvature(Q):
    g=s.Matrix([[simp(s.re(Q[i,j])) for j in range(2)] for i in range(2)])
    Omega=simp(-2*s.im(Q[0,1]))
    gap=simp(g.det()-(Omega/2)**2)
    return g,Omega,gap

def audit_qubit():
    psi=s.Matrix([s.cos(th/2), s.exp(I*ph)*s.sin(th/2)])
    Q=qgt(psi)
    g,O,gap=metric_and_curvature(Q)
    assert g==s.diag(s.Rational(1,4),s.sin(th)**2/4)
    assert simp(O+s.sin(th)/2)==0
    assert gap==0
    # Probe-specific statistics for the *same* actual normalized state:
    # Z-basis path readout reveals theta but no phase phi.
    p0=s.cos(th/2)**2
    p1=s.sin(th/2)**2
    assert simp(p0+p1-1)==0 and simp(s.diff(p0,ph))==0
    # In X basis the phase becomes detectable when the comparator exists.
    X_plus=s.Matrix([1,1])/s.sqrt(2)
    px=simp(inner(X_plus,psi)*s.conjugate(inner(X_plus,psi)))
    assert simp(px-(1+s.sin(th)*s.cos(ph))/2)==0
    val={th:s.pi/2,ph:s.pi/3}
    p=simp(px.subs(val))
    dp=simp(s.diff(px,ph).subs(val))
    FI=simp(dp**2/(p*(1-p)))
    QFI=simp(4*g[1,1].subs(val))
    assert (p,FI,QFI)==(s.Rational(3,4),1,1)
    # The same state family supports an exact topological curvature flux.
    flux=s.integrate(s.integrate(O,(ph,0,2*s.pi)),(th,0,s.pi))
    assert simp(flux+2*s.pi)==0
    # Gauge rephasing is not an observable phase difference.
    gauge=s.exp(I*(th+2*ph))*psi
    Qgauged=qgt(gauge)
    assert Qgauged.applyfunc(simp)==Q
    return {"Q":str(Q),"g":str(g),"Berry_curvature":str(O),
        "det_gap":str(gap),"Z_readout_dphase":"0",
        "X_readout_at_theta_pi_over2_phi_pi_over3":str(p),
        "classical_Fisher_X_phase":str(FI),
        "pure_state_quantum_Fisher_phase":str(QFI),
        "Berry_flux_over_sphere":str(flux),
        "Chern_number":str(s.simplify(flux/(2*s.pi))),
        "gauge_rephase_Q_identical":True}

def audit_qutrit():
    psi=s.Matrix([s.cos(th)/s.sqrt(2),
                  s.sin(th),
                  s.exp(I*ph)*s.cos(th)/s.sqrt(2)])
    Q=qgt(psi)
    g,O,gap=metric_and_curvature(Q)
    expected_g=s.diag(1,(1+s.sin(th)**2)*s.cos(th)**2/4)
    assert g==expected_g
    assert simp(O-s.sin(2*th)/2)==0
    assert simp(gap-s.cos(th)**2/4)==0
    assert simp(gap.subs(th,s.pi/4)-s.Rational(1,8))==0
    # A rank-two local contact tangent can have strict quantum inequality.
    assert s.simplify(Q.det()-s.cos(th)**2/4)==0
    return {"Q":str(Q),"g":str(g),"Berry_curvature":str(O),
       "det_gap":str(gap),"example_theta_pi_over4_gap":"1/8",
       "saturation":"NO, except special singular parameter choices"}

def audit_geometric_clock_no_go():
    # The normalized qubit equator theta=pi/2 has g_phiphi=1/4.
    # Berry connection A_phi=i <psi|d_phi psi>=-1/2 (our convention).
    # Different schedules of the same physically accessible path yield
    # identical length and Berry phase but different clock rates.
    linear=2*s.pi*t
    smoothstep=2*s.pi*(3*t*t-2*t*t*t)
    assert simp(linear.subs(t,0))==0
    assert simp(linear.subs(t,1)-2*s.pi)==0
    assert simp(smoothstep.subs(t,0))==0
    assert simp(smoothstep.subs(t,1)-2*s.pi)==0
    rows=[]
    for label,phase in (("linear",linear),("smoothstep",smoothstep)):
        speed=s.diff(phase,t)
        assert simp(s.integrate(speed,(t,0,1))-2*s.pi)==0
        assert simp(speed.subs(t,s.Rational(1,2)) -
              (2*s.pi if label=="linear" else 3*s.pi))==0
        L=s.simplify(s.integrate(speed/2,(t,0,1))) # speed>=0
        gamma=s.simplify(-s.integrate(speed/2,(t,0,1)))
        assert L==s.pi and gamma==-s.pi
        rows.append({"parameterization":label,
                     "geometric_length":str(L),
                     "Berry_phase":str(gamma),
                     "phase_speed_at_midpoint":str(simp(speed.subs(t,s.Rational(1,2))))})
    return {"two_inequivalent_external_clock_schedules":rows,
        "no_go":"QGT geometry determines neither a laboratory time schedule nor a unique actual Hamiltonian/phase rate."}

def main():
    print(json.dumps({"status":"PASS","qubit":audit_qubit(),
         "qutrit":audit_qutrit(),
         "temporal_parameter_no_go":audit_geometric_clock_no_go(),
         "claims":"Known quantum geometric tensor mathematics, conditional on Hilbert/positive inner product. GTRCM has not generated this structure or physical quantum rates."},
         ensure_ascii=False,indent=2))

if __name__=="__main__":main()
