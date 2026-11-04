#!/usr/bin/env python3
"""Kime R99: crucial correction to R92's physical-current language:
time-dependent co-rotation of an ENTIRE source-plus-reference setup is
a redescription, not an observed drive or entropy-production source.

R92: model A theta0=W, model B theta1=Omega t+W (mod 2π).
Coordinate transformation theta'=theta-Omega t makes B's
observable-coordinate drift vanish. Physical probe/reference angle
must be transformed TOO.

Relative record phi=theta-psi_reference:
  Model A with fixed reference psi0=0 -> W.
  Model B with co-moving reference psi1=Omega t -> W: identical
      full continuous pathwise relative records, NOT just integer
      samples.
  Model B with the SAME physically fixed reference psi=0 -> W+Omega t,
      differing at half-period (pi) and aliasing at whole-period (2pi).

For overdamped diffusion with a physically specified bath/rest process
rotating at Omega_bath, a relevant *relative* driving term is
  Omega_rel = Omega_source-Omega_bath.
If thermodynamic EPR=v_rel²/D is JUSTIFIED in that physical regime,
the coordinate transformation shift Omega_frame cancels in v_rel,
and EPR is invariant under common frame rotation.
R92's v²/D asserted a bath/reference held fixed in its chart.
If the whole apparatus/bath co-rotates, its physical EPR needn't be
v²/D. A nonzero coordinate drift alone is not enough.

This is a mandatory provenance correction, not a refutation of R92's
FIXED-PROBE Fourier law. It reinstates GTRCM P1a/P8 source-relative
comparisons and distinguishes gauge/redescription vs physical change.
"""
import numpy as np
from math import pi,sqrt,exp,isclose

D=.5
T=1.
N=1<<15
OMEGA=2*pi

def phase(theta):
    return np.exp(1j*theta)

def main():
    rng=np.random.default_rng(20261104)
    t=np.linspace(0,T,N+1)
    W=np.r_[0.,np.cumsum(rng.normal(scale=sqrt(2*D/N),size=N))]
    theta_A=W
    theta_B=OMEGA*t+W
    ref_A=np.zeros_like(t)
    ref_B=OMEGA*t
    rel_A=phase(theta_A-ref_A)
    rel_B_moving=phase(theta_B-ref_B)
    rel_B_fixed=phase(theta_B)
    assert np.max(abs(rel_A-rel_B_moving))<2e-13
    half=N//2
    assert abs(rel_A[half]+rel_B_fixed[half])<3e-13
    assert abs(rel_A[-1]-rel_B_fixed[-1])<3e-13
    # Under an arbitrary frame rotation, both source and reference
    # coordinates change but their physical relative record does not.
    for omegaframe in (-10.,-3.,0.,1.,OMEGA,30.):
        transformed_source=theta_B-omegaframe*t
        transformed_reference=ref_B-omegaframe*t
        transformed_rel=phase(transformed_source-transformed_reference)
        assert np.max(abs(transformed_rel-rel_B_moving))<2e-13
        # Only RELATIVE stochastic drive can enter a covariant
        # thermodynamic interpretation with a designated physical bath.
        original_relative=OMEGA-0.
        transformed_relative=(OMEGA-omegaframe)-(0.-omegaframe)
        assert isclose(original_relative,transformed_relative,abs_tol=1e-12)
        assert isclose(original_relative**2/D,
                       transformed_relative**2/D,abs_tol=1e-12)
    # Physically different scenarios depend on whether bath/reference
    # is kept fixed or co-moves with source (not purely coordinates).
    fixed_bath_epr=(OMEGA-0.)**2/D
    co_rotating_bath_epr=(OMEGA-OMEGA)**2/D
    assert fixed_bath_epr>0 and co_rotating_bath_epr==0.
    print('PASS',len(t),'same underlying Brownian-path samples')
    print('relative physical source+co-moving-reference record max error',
          np.max(abs(rel_A-rel_B_moving)))
    print('fixed physical reference at t=.5 gives opposite phase',
          round(abs(rel_A[half]-rel_B_fixed[half]),12))
    print('fixed physical reference at t=1 gives identical phase',
          round(abs(rel_A[-1]-rel_B_fixed[-1]),12))
    print('conditionally dissipative EPR sourceOmega/bath0:',
          round(fixed_bath_epr,12))
    print('conditionally dissipative EPR sourceOmega/bathOmega:',
          round(co_rotating_bath_epr,12))
    print('PASS global co-rotation gauge: no physical difference under'
          ' simultaneous source and probe frame change')
    print('R92 CORRECTION: angular current and entropy production require'
          ' a physically anchored reference/bath, not merely a coordinate speed.')
if __name__=='__main__':main()
