#!/usr/bin/env python3
"""Egil R72 — exclusion is relative to consequences and the next physical probe.

SOURCE ARROWS: Martin (2026-11-05: exclusion/electron/meteorite/vacuum/
macro individuation; no desire, no static) -> GTRCM P1a/P6/P7/P9/P10 ->
Eik R89/R91/R103, Kime R37/R73, Andreas AB6, Egil R59-R71 -> R72.

THREE DIFFERENT PRE-SELECTED PHYSICS REGIMES, NOT A PHYSICS GENERATOR:
(A) exactly elastic Newtonian scattering, (B) two-path QM amplitudes
    with source-marker overlap, (C) a free Gaussian quantum packet.
None of the ontic particle, physical source or dynamics is derived here.

Mathematical aim: exhibit a pair of histories with identical macro
records but distinct physically accessible future responses. Contrasting
path amplitudes can cancel an outcome without erasing two classical
actualized histories. And zero collisions does not mean zero free change.

Python >=3.10 standard library only.
"""
from fractions import Fraction as Q
from itertools import product
from cmath import exp as cexp
from math import pi, cos, sqrt

def collision(M, m, V, u):
    """Perfectly elastic 1D collision of a mass M and projectile m."""
    assert M>0 and m>0
    Vnext=((M-m)*V + 2*m*u)/(M+m)
    unext=((m-M)*u + 2*M*V)/(M+m)
    assert M*V + m*u == M*Vnext + m*unext
    assert (M*V*V + m*u*u)/2 == (M*Vnext*Vnext + m*unext*unext)/2
    return Vnext, unext

def macro_coarse(V,tolerance):
    """An explicitly chosen instrument, not an ontic state boundary."""
    return 0 if abs(V)<tolerance else (-1 if V<0 else 1)

def two_collision_histories(M,m):
    # Physically prepared distinct named source channels A and B.
    V0=Q(0)
    uA=Q(1)
    a=(M-m)/(M+m)
    uB=-a*uA
    # H0: no encounter. H1: distinct projectile A then B encounter.
    V1,uA1=collision(M,m,V0,uA)
    V2,uB1=collision(M,m,V1,uB)
    assert V2==V0
    assert uA1==uB and uB1==uA
    assert (uA1,uB1)!=(uA,uB)
    initial_energy=(M*V0**2 + m*uA**2 + m*uB**2)/2
    final_energy=(M*V2**2 + m*uA1**2 + m*uB1**2)/2
    assert initial_energy==final_energy
    before_momentum=M*V0 + m*uA + m*uB
    after_momentum=M*V2 + m*uA1 + m*uB1
    assert before_momentum==after_momentum
    # A deliberately insensitive macro sensor sees no difference at
    # pre-, intermediate, or post-contact times.
    threshold=Q(3)*m/(M+m)
    assert abs(V1)<threshold
    assert tuple(macro_coarse(v,threshold) for v in (V0,V1,V2))==(0,0,0)
    # Without source provenance the UNORDERED multiset of projectile
    # velocities is identical: different labels alone don't help.
    assert sorted((uA,uB))==sorted((uA1,uB1))
    # With physical source-linked channel A, a NEW identical probe can
    # reveal the previously macro-silent physical history:
    # Let A next encounter an equally prepared stationary M.
    M_after_noevent,_=collision(M,m,Q(0),uA)
    M_after_history,_=collision(M,m,Q(0),uA1)
    assert M_after_noevent!=M_after_history
    return {
        "M":M, "m":m, "V0":V0, "V1":V1, "V2":V2,
        "source_A_before":uA, "source_A_after":uA1,
        "source_B_before":uB, "source_B_after":uB1,
        "macro":(0,0,0), "extra_probe_noevent":M_after_noevent,
        "extra_probe_history":M_after_history,
        "initial_energy":initial_energy, "final_energy":final_energy
    }

def interferometer(phi,overlap):
    """Unitary two-path math with explicit normalized path marker.

    + port marker amplitude is (|mA> + exp(i phi)|mB>)/2,
    - port marker amplitude is (|mA> - exp(i phi)|mB>)/2.
    overlap=<mA|mB> real 0..1. These are amplitudes, not literal
    paths actualized and then erased after interaction.
    """
    assert 0<=overlap<=1
    mA=(1+0j,0+0j)
    mB=(overlap+0j,sqrt(1-overlap*overlap)+0j)
    phase=cexp(1j*phi)
    amp_plus=tuple((a+phase*b)/2 for a,b in zip(mA,mB))
    amp_minus=tuple((a-phase*b)/2 for a,b in zip(mA,mB))
    norm=lambda amps:sum(abs(z)**2 for z in amps)
    P=norm(amp_plus),norm(amp_minus)
    assert abs(sum(P)-1)<1e-13
    assert abs(P[0]-(1+overlap*cos(phi))/2)<1e-13
    return P

def free_gaussian_width(t,hbar=1,mass=1,sigma0=1):
    """Standard free minimum-uncertainty Gaussian spatial spread."""
    return sigma0*sqrt(1+(hbar*t/(2*mass*sigma0*sigma0))**2)

def main():
    for M in (Q(2),Q(10),Q(100),Q(1000)):
        h=two_collision_histories(M,Q(1))
        print(f"M={M}: 2 elastic events; V_begin=V_end=0, "
              f"intermediate V={h['V1']}, "
              f"A {h['source_A_before']} -> {h['source_A_after']}, "
              f"future A-probe {h['extra_probe_noevent']} vs "
              f"{h['extra_probe_history']}")
        assert h["initial_energy"]==h["final_energy"]
    print("EXACT DER: coarse same present center velocity+body energy "
          "and unlabelled environment, but source-linked future differs.")
    print("Source identity needs independent physical provenance, "
          "not a file name, a channel label or a duplicate record.")
    assert abs(interferometer(pi,1)[0])<1e-28
    assert abs(interferometer(pi,0)[0]-.5)<1e-12
    assert abs(interferometer(pi,.5)[0]-.25)<1e-12
    assert abs(interferometer(0,1)[0]-1)<1e-12
    for phi,overlap in product((0,pi/5,pi/2,pi), (0,.25,.5,1)):
        p=interferometer(phi,overlap)
        assert all(-1e-13<=v<=1+1e-13 for v in p)
    print("QUANTUM: minus-phase amplitude cancellation makes port+ "
          "probability ZERO only given coherent path markers; "
          "which-way record can lift the exclusion PASS.")
    widths=[free_gaussian_width(t) for t in (0,1,2,4)]
    assert widths[0]==1.
    assert widths[0]<widths[1]<widths[2]<widths[3]
    assert abs(widths[2]-sqrt(2))<1e-13
    print("FREE QUANTUM: no scattering required for width evolution: "
          +str([round(v,10) for v in widths]))
    print("NEG: 'no local exclusion event' does NOT universally imply "
          "one unique unchanged straight physical trajectory.")
    print("NEG: electron exclusion rate 'always faster than meteorite' "
          "requires defined probes, exposure, clocks, preparation.")
    print("OPEN: natural event/rate/amplitude law and emergence from "
          "pre-individuation are not derived from GTRCM P0.")
    print("ALL R72 CHECKS PASS")

if __name__=="__main__":
    main()
