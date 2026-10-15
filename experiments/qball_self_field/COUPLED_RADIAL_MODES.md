# Sigrid: couple amplitude, phase and radial geometry in the linear dynamics

2026-10-15. Continues INHOMOGENEOUS_PHASE.md. Uses the same assumed Einstein-complex-scalar action and polar/areal constrained evolution as RADIAL_EVOLUTION.md. All mode results concern spherical linear perturbations on finite reflecting domains. This is not a proof of continuum/nonradial/nonlinear stability or a derivation of the action from GTRCM.

## Why a discrete stationary solve is necessary

The continuum boundary-value profiles have O(dr²) residuals when inserted into the evolution discretisation. Linearising around that nonstationary grid state can contaminate the neutral phase/charge directions. Before assembling the tangent operator, solve the discrete stationary equations and fixed charge again, with unknown real f_i, pi_i and omega:
B pi-omega f=0,
Lap_B f-sigma V_y(f²)f+omega pi=0,
8pi sum_i w_i f_i pi_i=Q.
Here psi=f exp(i omega t), Pi=i pi exp(i omega t), B=sigma F; weights w_i are exact radial cell volumes (no angular4pi factor). V(y)=y-2y²+y³.

Geometry is recomputed from the same integrating-factor radial constraint algorithm used in RADIAL_EVOLUTION.md. The origin is regular and the outer matter boundary is reflecting Dirichlet. The nonlinear root solve reaches maximum stationary residuals below1.3e-13 for all reported cases. This is a discrete consistency check, not a comparable precision claim for the continuum frequencies.

## Analytic tangent including geometric response

In co-rotating variables u=exp(-i omega t)psi, v=exp(-i omega t)Pi, write
delta u=a+i b, delta v=c+i d.
At the background u=f,v=i pi:
delta A=2pi d+2f' a', A=pi²+f'²,
delta U=2f V_y a.
The continuum radial constraints linearise to
delta m'+kappa r A delta m=(kappa/2)r²(F delta A+delta U),
delta log sigma(r)=-kappa integral_r^L s delta A(s) ds,
delta F=-2delta m/r,
delta B=B delta log sigma+sigma delta F.

The code differentiates the actual discrete integrating-factor algorithm, including its midpoint correction, rather than mixing the continuum derivative with a different grid formula.

The matter tangent equations are
delta u_t=B delta v+delta B(i pi)-i omega delta u,
delta v_t=Lap_B delta u+Lap_deltaB f
 -sigma[V_y delta u+2f²V_yy a]-delta sigma V_y f-i omega delta v.

The geometric fields are constrained variables in this gauge. Recomputing them on a slice is not an instantaneous physical communication claim. Spherical symmetry has no independent radiative tensor-gravity degree of freedom. Nonspherical gravitational modes are outside this calculation.

## A smaller eigenproblem that retains the couplings

Arrange x=(a,d), y=(b,c). Time-reversal structure gives
x_t=C y, y_t=D x,
hence x_tt=C D x.
The code assembles the full matrices C,D with all metric-response terms. The eigenvalues of CD are lambda². Negative real values give oscillation frequencies Omega=sqrt(-lambda²); positive values give exponential growth. Complex values would require a separate instability analysis; none were found in these runs.

This is NOT the eigenproblem of L_plus or L_minus alone from INHOMOGENEOUS_PHASE.md. Those omit the amplitude-phase time coupling and/or metric response.

The linearised conserved charge is proportional to
delta Q=sum_i w_i(pi_i a_i+f_i d_i)=ell^T x.
At a discrete stationary state ell^T C=0, checked to about1e-14 in normalised residual. Every nonzero-lambda² eigenvector therefore satisfies delta Q=0 automatically. A near-zero direction remains associated with phase symmetry and the neighbouring charge/frequency family. It must not be read as a small physical growing mode.

## Independent tangent check

For smooth test perturbations adjusted to delta Q=0, compare the analytic tangent with central finite differences of the FULL nonlinear rotating-frame RHS. In the Q500,kappa.1,L60,dr.1 case the relative differences are
4.06e-8 at perturbation step1e-4,
1.02e-8 at5e-5,
5.52e-10 at1e-5.
This supports the derivative implementation independently of the spectral calculation. It does not eliminate spatial discretisation error.

## Results, spatial refinement and outer radius

Two backgrounds were tested: Q100,kappa.03 and Q500,kappa.1. Each uses dr=.15,.1,.075 at L30, plus dr=.1 at L40 and L60. The complete discrete CD spectrum was computed, not only a selected low-frequency search.

No positive lambda² above1e-7 was found. The largest real part over all spectra was about4e-13, in the neutral near-zero sector. The computed lambda² spectra were real. This establishes no detected exponentially growing radial grid mode in these cases; it is not a rigorous continuum spectral bound or a nonlinear stability theorem.

For Q500,kappa.1 the lowest nonzero frequency is:

|dr|L|Omega0|
|---|---|---|
|.15|30|.221695161|
|.1|30|.221737422|
|.075|30|.221752009|
|.1|40|.221737422|
|.1|60|.221737422|

The small spatial-step changes are consistent with second-order convergence; the very weak radius dependence supports a localised mode. A conservative continuum-scale description is Omega0 about.2218, not a claim that all displayed digits are physical.

For Q100,kappa.03, at dr.1 the lowest frequency changes from.354110905 at L30 to.352472657 at L40 and to the value recorded for L60 in the JSON. This sector lies near the exterior radiation threshold1-omega about.3548; finite-domain effects are material. Do not quote the L30 minimum as a converged isolated stellar frequency.

## Hold geometry fixed as an explicit comparison

At the SAME discrete background, set delta B=delta sigma=0 only in the tangent. This preserves amplitude-phase coupling while removing geometric response. At Q500,kappa.1,dr.1,L60:
fixed-geometry lowest frequency=.2784469285,
coupled lowest frequency=.2217374220.
The shift is about-20.37 percent. Both calculations include the background gravitational redshift. Their difference measures the additional response of geometry to the perturbation; it is not merely a change of clock units or a comparison with a nongravitating body.

The coupled mode has Omega0/omega about.6153, expressed against the background's internal phase cycle. A physical phase readout coupling remains unspecified; this is a ratio of model processes.

## Why the previously measured1.44 is not one demonstrated isolated mode

Far outside the body, a scalar disturbance obeys the massive linear wave equation with mass scale1. Relative to carrier omega, frequencies are omega+/-Omega. The upper sideband can propagate when omega+Omega>1, giving continuum threshold Omega>1-omega.

For Q100,kappa.03, Omega about1.44 is well above threshold. A finite reflecting box replaces the open continuum by many discrete standing-wave frequencies. Their density and values change when L changes; the code records many eigenvalues between1.3 and1.6. Thus the decaying central signal in RADIAL_EVOLUTION.md is not established as one isolated normal mode by matching one box eigenvalue near1.44. An outgoing resonance in that band may exist, but finding its complex frequency requires outgoing boundary conditions or a separate scattering/response calculation.

There is no contradiction between a real conservative box spectrum and decay of a local signal before reflected waves return. Local perturbation energy can spread into the outgoing field while global energy remains. Dephasing and radiation need not be an unstable or explicitly dissipative eigenmode of the finite box.

## Use the bound-mode frequency for a further radiation prediction

For Q500,kappa.1, omega about.360363 and Omega0 about.221737:
omega+Omega0=.582101,
omega+2Omega0=.803838,
omega+3Omega0=1.025576.
The fundamental and second upper sideband cannot propagate to infinity as free mass-scale1 waves. The third harmonic is the first kinematically allowed upper channel, with wave number about.227608. This is an allowance, not a computed radiation amplitude, selection-rule proof or nonlinear damping rate. It explains why a low bound mode can behave differently from the earlier high-frequency radiative signal without postulating separate microscopic clocks.

## Research status

This round adds metric response to the linearised radial operator, verifies the derivative against the nonlinear RHS, removes background grid residuals through a discrete stationary solve, checks conserved-charge neutrality, and separates a radius-insensitive low mode from the finite-box radiation spectrum. It is stronger than a frozen-geometry or finite-basis energy check, but remains within the imported Einstein-complex-scalar model.

The GTRCM task is still to explain the local transport and backreaction laws underlying such effective behaviour. This calculation does not turn numerical success in GR into a derivation of GR from relationing. Nonradial modes, a continuum spectral theorem, outgoing resonance widths, nonlinear harmonic coupling, a finite closed-reference regime and an operational phase-clock coupling remain separate tasks.
