# Sigrid: calculate the first allowed outgoing harmonic, including the bound intermediate response

2026-10-15. Continues COUPLED_RADIAL_MODES.md in the SAME assumed Einstein-complex-scalar model. This round is perturbative harmonic balance with an outgoing exterior condition. It is not a direct long-time nonlinear evolution, a measured astrophysical lifetime, or a derivation of the effective action from GTRCM.

## The specified bound mode

Use Q500,kappa=.1, omega about.36036, and the low coupled radial mode Omega about.22174. Its upper sidebands at orders1,2 are below the exterior scalar mass threshold1, while omega+3Omega about1.0256 is above it. The scalar has no exactly compact surface; the matter tail is negligible at the matching radii30 and40.

Normalise the real-amplitude displacement eigenfunction to max|a_mode(r)|=1. Its oscillation amplitude alpha therefore means the maximum initial displacement of the real field amplitude is alpha, in the chosen potential's field units. It is not automatically a fractional density, energy or central-amplitude change. For the dr=.1 mode a_mode(0) about.22649.

The background is solved stationary on the evolution grid and the full real tangent J includes metric constraint response, as in COUPLED_RADIAL_MODES.md. Its nonzero mode is represented by z1(t)=Re[v1 exp(iOmega t)]. In x=(a,d),y=(b,c) coordinates, x=X cos(Omega t), y=(DX/Omega)sin(Omega t), so v1=(X,-iDX/Omega).

## Do not omit the second harmonic merely because it cannot escape

Write the rotating-frame nonlinear evolution as z_t=F(z), with F(0)=0 and derivative J. Expand
z=alpha Re(v1 exp(iOmega t))+alpha² Re(v2 exp(2iOmega t))+... .
There is also a second-order static correction and a third-order fundamental frequency correction. They affect the fundamental at the order considered, but they do not enter the third-frequency forcing at order alpha³: a static second-order term times the fundamental produces frequency1, not3. These omitted sectors would be required to construct the entire nonlinear periodic solution and its frequency shift.

First project the nonlinear remainder F(z)-F(0)-Jz onto frequency2, divide by alpha², and solve
(2iOmega-J)v2=S2.
Both exterior sidebands at this order are closed, so v2 is a bound/evanescent response.

Then insert both z1 and this v2 into F, project onto frequency3, and divide by alpha³. The third source contains the direct cubic term AND the quadratic mixing of the first and second responses. Solve
(3iOmega-J)v3=S3
with an outgoing upper-sideband condition. The lower sideband remains evanescent.

The code projects32 equally spaced phase samples. It repeats small source amplitudes.004,.002,.001 and uses Richardson cancellation of the leading alpha² contamination in the extracted coefficients. The source coefficients are computed from the nonlinear gravitational constraint algorithm as well as the matter nonlinearity; they are not just derivatives of the local scalar potential.

## Match to the curved exterior, not an arbitrary reflecting box

For a scalar Fourier component of total frequency nu_tot on the Schwarzschild exterior, the radial amplitude u obeys
u''+(2/r+F'/F)u'+(nu_tot²/F²-1/F)u=0,
F=1-2m_infinity/r.
With time convention exp(+i nu_tot t), an outgoing positive-frequency wave has spatial phase exp(-ikr). For subthreshold components use the decaying solution. The outgoing logarithmic derivative y=u'/u is integrated inward from a large exterior radius using the Riccati equation, including the asymptotic gravitational phase term. The matched derivative is then imposed at the inner calculation boundary as a Dirichlet-to-Neumann condition.

For the open third channel, the exterior integration starts at2000 and is repeated from4000. For closed channels an exterior start at200 is sufficient in the stated runs. Doubling the open exterior start changes the charge-flux coefficient by at most2.7e-5 relative in the reported cases. Moving the inner matching boundary30->40 at dr.1 changes the outgoing coefficient by about7.0e-5 relative.

The complex amplitude/phase coefficients at temporal harmonic3 must be combined carefully. Because z(t)=Re(v3 exp(3iOmega t)), the physical scalar upper sideband amplitude is (a3+i b3)/2, not a3+i b3. This factor is included in the flux. The boundary-face value also includes the finite-volume Robin interpolation factor.

## Nonzero coefficient and numerical checks

The outgoing charge flux at leading order is
Qdot_out=CQ alpha^6+O(alpha^8)
for the single-mode small-amplitude expansion. The upper-sideband energy flux is
Edot_out=(omega+3Omega) CQ alpha^6+... .

Results:

|dr|inner matching radius|CQ|mode energy coefficient CE|amplitude decay coefficient K|
|---|---|---|---|---|
|.15|30|12.95357|73.77224|.058391|
|.1|30|12.92343|75.57783|.056874|
|.075|30|12.92919|76.24025|.056409|
|.1|40|12.92433|75.57783|.056878|

CE is obtained by evaluating the constraint-satisfying fixed-charge energy along the mode at positive and negative small amplitudes and extrapolating DeltaM/alpha². Normalising by the maximum sampled mode amplitude also introduces small spatial normalisation changes. The rate coefficient is not converged to every displayed digit: the remaining resolution dependence is at the percent scale, dominated by the energy coefficient. The appropriate summary is CQ about12.9 and K about.056, under these conventions.

At dr.1,L30, extracted charge coefficients at source steps.004,.002,.001 are12.92640,12.92417,12.92372. The extrapolated value is12.92343. This tests the small-amplitude source extraction separately from spatial refinement.

The largest relative linear-response equation residual is about3e-13. An independent integration of the resulting outgoing radial wave from the matching radius to100 conserves its charge flux to about3e-9 relative. These are implementation checks, not percent-level accuracy guarantees for the physical coefficient or for nonlinear long-time evolution.

## A large cancellation that changes the answer

If one keeps only the direct cubic source from the fundamental mode and omits v2, the same outgoing calculation gives
CQ_direct about1237.70 at dr.1,L30.
Including the second response gives
CQ_full about12.9234.
The ratio is about.01044; the direct-only truncation would overestimate the leading flux by a factor about95.8. This ratio is stable under the stated spatial and boundary checks.

This is not a comparison between two complete physical models. The direct-only expression is an incomplete perturbative truncation, used to expose the importance of the second-order response. The bound second harmonic interferes destructively with the direct third source. Its inability to propagate to infinity does not make it dynamically irrelevant.

## Use the outgoing flux to derive a slow-amplitude law

The mode excitation energy at fixed total charge is Eexc=CE alpha²+... . Radiation also carries charge. The core family's first law dM0/dQ=omega gives the excitation loss
Edot_exc=-(nu_tot-omega)Qdot_out=-3Omega CQ alpha^6+... .
Thus in a slow, single-mode, small-amplitude approximation,
alpha_dot=-K alpha^5,
K=3Omega CQ/(2CE) about.056,
alpha(t)=alpha0/[1+4K alpha0^4 t]^(1/4).

This is an algebraic leading-order relaxation law, not the fitted exponential envelope of the earlier radiative high-frequency transient. Reducing alpha0 by a factor2 increases the formal relaxation scale by a factor16. Under the stated normalisation the formal half-amplitude time at alpha0=.01 is roughly6.6e9 model time units in the dr.1 calculation. That number has NOT been checked by a simulation over that duration and is not a time prediction for physical matter. Nonlinear frequency shifts, other modes, additional species/couplings, and other radiation channels would need separate analysis.

The reason the formal scale is long is explicit: the bound fundamental and second sideband cannot escape, the first open amplitude is cubic in the small mode amplitude, its flux is sixth order, and the bound intermediate response strongly reduces the coefficient.

## What this adds to GTRCM-oriented work

The previous round established only kinematic permission for third-harmonic radiation. This round computes a nonzero model-specific leading coefficient, includes the internally retained intermediate response, checks curved-exterior outgoing propagation, and derives the associated adiabatic amplitude scaling. It demonstrates a concrete way a persistent organisation can change slowly without being isolated or perfectly unchanging.

The imported action, asymptotic geometry and reference, single-mode approximation, and operational clock readout remain assumptions/open work. Neither the small coefficient nor the algebraic law establishes the full GTRCM theory or a general stability theorem. A direct nonlinear evolution seeded with this bound mode is still needed to test the predicted coefficient in a measurable amplitude regime; the very long formal small-amplitude lifetime should not be presented as an already observed decay.

Reproduction: run third_harmonic.py alongside einstein_qball.py and coupled_radial_modes.py with NumPy and SciPy. All source-step, matching, exterior-flux and energy-coefficient checks are recorded in third_harmonic_results.json.
