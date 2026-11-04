#!/usr/bin/env python3
"""Egil R40 — measured comparison speed requires physical energy spread.

Well-established pure-state unitary quantum mechanics gives
   ds_FS/dt = sqrt(<H^2>-<H>^2) / hbar
and the Mandelstam–Tamm orthogonalization bound
   t_orth >= pi*hbar/(2*Delta H).

The representative superposition under H=diag(0,E) *saturates* this bound;
an energy eigenstate only acquires a global phase and does not move in
projective quantum geometry. Varying E changes the measured phase rate
while leaving the same projective path as a geometric set.

All Hamiltonians, energy units, Hilbert normalization, Born and the time
parameter are preselected; there is NO GTRCM generation of energy, hbar,
actual physical interaction or clocks.

Sources:
 Nature Communications 16, 1255 (2025), doi:10.1038/s41467-025-56451-3
 Phys. Rev. Research 7, 033222 (2025), doi:10.1103/h6lj-d6yt
 Phys. Rev. E 114, 014120 (2026), doi:10.1103/x95d-fhpq.
"""
import json
import sympy as s

t,E,h=s.symbols('t E hbar',positive=True,real=True)
I=s.I

def simp(z):
    return s.simplify(s.trigsimp(z))

def expect(psi,A):
    return simp((psi.conjugate().T*A*psi)[0])

def Qtt(psi):
    d=psi.diff(t)
    return simp((d.conjugate().T*d)[0]- (d.conjugate().T*psi)[0]*(psi.conjugate().T*d)[0])

def audit():
    H=s.diag(0,E)
    psi=s.Matrix([1,s.exp(-I*E*t/h)])/s.sqrt(2)
    assert simp(expect(psi,s.eye(2))-1)==0
    assert simp(I*h*psi.diff(t)-H*psi)==s.zeros(2,1)
    var=simp(expect(psi,H**2)-expect(psi,H)**2)
    metric=simp(Qtt(psi))
    assert simp(var-E**2/4)==0
    assert simp(metric-E**2/(4*h**2))==0
    assert simp(metric-var/h**2)==0
    initial=psi.subs(t,0)
    fidelity=simp(expect(initial,psi*psi.conjugate().T))
    assert simp(fidelity-(1+s.cos(E*t/h))/2)==0
    orth_time=s.pi*h/E
    mt_bound=simp(s.pi*h/(2*s.sqrt(var)))
    assert simp(orth_time-mt_bound)==0
    assert simp(fidelity.subs(t,orth_time))==0
    # Pure eigenstate of the same Hamiltonian only acquires a global
    # phase, with no physically distinguishable projective change.
    eigen=s.Matrix([0,s.exp(-I*E*t/h)])
    assert simp(Qtt(eigen))==0
    assert simp(expect(eigen,H**2)-expect(eigen,H)**2)==0
    assert simp((eigen.subs(t,0).conjugate().T*eigen)[0]*s.exp(I*E*t/h)-1)==0
    cases=[]
    for value in (s.Rational(1,2),s.S(1),s.S(2),s.S(4)):
        v=simp(s.sqrt(metric.subs({E:value,h:1})))
        T=simp(orth_time.subs({E:value,h:1}))
        assert simp(v*T-s.pi/2)==0
        cases.append({"physical_E_over_hbar":str(value),
                      "Fubini_Study_speed_per_lab_time":str(v),
                      "first_orthogonal_contact_time":str(T),
                      "geometric_path_length":str(s.pi/2)})
    return {
      "status":"PASS",
      "two_level_energy_variance":str(var),
      "quantum_geometry_time_metric":str(metric),
      "quantum_speed_identity":"g_tt = (Delta H)^2 / hbar^2",
      "orthogonalization_bound_saturated":"pi*hbar/E",
      "pure_energy_eigenstate_projective_speed":"0",
      "different_physical_energy_gaps_same_geometric_path":cases,
      "source_papers":"2025 Nature Communications experimental speed bounds; 2026 PRE temporal Fisher speed limits",
      "limitation":"Purely conditional on chosen Hamiltonian and clock; metric alone cannot determine E/hbar."}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
