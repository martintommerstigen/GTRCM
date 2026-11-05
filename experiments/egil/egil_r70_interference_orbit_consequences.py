#!/usr/bin/env python3
"""Egil R70 — nonrealized outcomes can be constrained by actual consequences.

Lineage: Martin's 2026-11-05 correction (losing thoughts are not actions;
electron interference changes possible detections; bound planet loses free
straight-line continuation) -> GTRCM P1a/P6/P7/P9/P10 ->
Andreas AB6 -> Eik R99/R103 -> Kime R73 -> Egil R68/R69 -> R70.

Physical formulae are established conditional quantum/Kepler mechanics.
This is a cross-regime comparative audit, NOT a GTRCM derivation of QM/GR.
Only standard Python. Run: python3 egil_r70_interference_orbit.py.
"""
from cmath import exp as cexp
from math import pi,cos,sin,sqrt,isclose

def dot(u,v):
    return sum(x.conjugate()*y for x,y in zip(u,v))

def interferometer(phi, gamma):
    """50:50 Mach-Zehnder, path marker inner-product gamma in [0,1].

    Two quantum alternatives have assumed complex amplitudes.
    A path marker is part of the full system, not an external observer.
    Before final beamsplitter: |A>|mA> + e^{i phi}|B>|mB>, normalized.
    At output port 0/1, the unnormalized marker amplitudes are
    (|mA> +/- e^{i phi}|mB>)/2.
    """
    assert 0 <= gamma <= 1
    mA=(1+0j,0+0j)
    mB=(gamma+0j,sqrt(1-gamma*gamma)+0j)
    assert abs(dot(mA,mA)-1)<1e-12
    assert abs(dot(mB,mB)-1)<1e-12
    assert abs(dot(mA,mB)-gamma)<1e-12
    phase=cexp(1j*phi)
    oplus=tuple((a+phase*b)/2 for a,b in zip(mA,mB))
    ominus=tuple((a-phase*b)/2 for a,b in zip(mA,mB))
    pplus=float(dot(oplus,oplus).real)
    pminus=float(dot(ominus,ominus).real)
    assert abs(pplus+pminus-1)<1e-12
    assert abs(pplus-(1+gamma*cos(phi))/2)<1e-12
    return pplus,pminus

def verify_interference():
    for gamma in (0,.2,.5,1):
        for phi in (0,pi/6,pi/2,pi,3*pi/2,2*pi):
            pa,pb=interferometer(phi,gamma)
            assert pa>=-1e-12 and pb>=-1e-12
    # Each contribution to port + has probability 1/4 when acting alone,
    # conditional on the original path amplitudes. The coherent TOTAL
    # plus cross term can have exactly zero probability.
    two_separate_contributions=(.25,.25)
    assert interferometer(pi,1)[0]<1e-30
    assert abs(sum(two_separate_contributions)-.5)<1e-12
    # Which-way marker overlap 0 makes cross-term disappear:
    assert abs(interferometer(pi,0)[0]-.5)<1e-12
    assert abs(interferometer(0,0)[0]-.5)<1e-12
    # Partial distinguishability retains partial interference, no goal.
    assert abs(interferometer(pi,.4)[0]-.3)<1e-12
    print("QUANTUM: assumed coherent path amplitudes, phi=pi, gamma=1")
    print("  port+ P=0; individual path contributions 1/4 + 1/4")
    print("  both valid mathematical contributions, no port+ event (NEI)")
    print("  with fully distinguishing physical marker gamma=0: P+=1/2")
    print("  with gamma=0.4: P+=0.3")
    print("  phase and measurement-context change the operative alternatives")
    print("  this does NOT justify literal path-by-path classical actualization")

def orbit(theta,ecc=.4,a=1.,mu=1.):
    """Exact Newtonian two-body relative Kepler ellipse (assumed law)."""
    p=a*(1-ecc**2)
    h=sqrt(mu*p)
    r=p/(1+ecc*cos(theta))
    vr=mu/h*ecc*sin(theta)
    vt=mu/h*(1+ecc*cos(theta))
    E=.5*(vr*vr+vt*vt)-mu/r
    return r,vr,vt,E,h

def verify_orbit():
    a,ecc,mu=1.,.4,1.
    predicted_energy=-mu/(2*a)
    rmin=a*(1-ecc)
    rmax=a*(1+ecc)
    energy_deviation=0.
    for k in range(2001):
        r,vr,vt,E,h=orbit(2*pi*k/2000,ecc,a,mu)
        assert rmin-1e-12<=r<=rmax+1e-12
        assert abs(E-predicted_energy)<1e-12
        assert abs(r*vt-h)<1e-12
        energy_deviation=max(energy_deviation,abs(E-predicted_energy))
    # If gravity acts, the actual acceleration is a=-mu*r_vec/r**3
    # and is nonzero at every point of this ellipse.
    peri=orbit(0,ecc,a,mu)
    apo=orbit(pi,ecc,a,mu)
    assert abs(peri[0]-rmin)<1e-12
    assert abs(apo[0]-rmax)<1e-12
    tangential=apo[2]
    escape_speed=sqrt(2*mu/rmax)
    assert tangential<escape_speed
    # Escape possibility is not metaphysically forbidden; an actual
    # sufficiently large external impulse can change the energy.
    print("ORBIT: preselected Newtonian bound Kepler regime")
    print(f"  specific energy E={predicted_energy:.12f} < 0")
    print(f"  radial turning points r={rmin:.12f}, {rmax:.12f}")
    print(f"  max absolute numerical energy residual={energy_deviation:.3g}")
    print(f"  at apoapsis tangential v={tangential:.12f}, "
          f"escape v={escape_speed:.12f}")
    print("  escaping to infinity is excluded GIVEN the conserved "
          "energy and no additional intervention.")
    print("  an external impulse can CHANGE the conditional constraints.")

def main():
    verify_interference()
    verify_orbit()
    print("DISTINCTIONS:")
    print("  NEI: probability-zero outcome in a specified preparation "
          "and measurement, or incompatible orbit under conserved E.")
    print("  not-NEI: physically permitted outcome, not guaranteed actual.")
    print("  JA: actual detected event / actually followed orbital trajectory.")
    print("  A nonactual alternative may affect probabilities through "
          "quantum amplitude interference without being a classical path.")
    print("  An unrealized thought-as-action was still a physical thought; "
          "do not erase its internal consequences.")
    print("NEG: neither quantum coherence nor gravity follows from P0.")
    print("ALL R70 CHECKS PASS")

if __name__=="__main__":
    main()
