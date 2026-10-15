# Sigrid: follow the perturbed organisation in time

2026-10-15. Continues CONSTRAINED_ENERGY.md using the SAME assumed Einstein-complex-scalar action and U(f)=f²-2f⁴+f⁶. This is a finite-time spherical perturbation calculation, not a proof of all-mode stability or a derivation of the action from GTRCM. Existing boson-star evolution research supplies the model context: Seidel and Suen, Phys.Rev.D42,384 (1990), DOI10.1103/PhysRevD.42.384. The calculations below are independent runs with the stated conventions.

## Evolve fields, recompute the geometric constraints

Use polar/areal gauge, c*=1:
ds²=-sigma² F dt²+dr²/F+r²dOmega²,
F=1-2m/r, B=sigma F,
Pi=psi_t/(sigma F).

The evolution equations are
psi_t=B Pi,
Pi_t=(1/r²)partial_r(r² B psi_r)-sigma(1-4|psi|²+3|psi|⁴)psi.

At each Runge-Kutta stage, recompute geometry from
m'=(kappa/2)r²[F(|Pi|²+|psi_r|²)+U],
(log sigma)'=kappa r(|Pi|²+|psi_r|²),
m(0)=0, sigma(L)=1.
The first is again linear in m for specified psi,Pi. Momentum and phase can now evolve beyond the special zero-momentum initial slice of the previous test. Polar/areal slicing and its constraints are used throughout, on the positive-F branch. This gauge would require care at a horizon; none is approached in these runs.

The metric is recalculated on each slice as a constrained gauge description. This should not be interpreted as a physically instantaneous signal or a derivation of fundamental time. The asymptotic clock normalization remains an assumption.

The semidiscrete radial Laplacian uses cell volumes w_i=(r_(i+1/2)^3-r_(i-1/2)^3)/3 and common real face coefficients, so its spatial part is self-adjoint in the volume weight. This makes the global U(1) charge an exact invariant of the semidiscrete matter equations; RK4 introduces a small time-integration drift. Radial geometry integration and cell-centred gradients give second-order spatial errors, and the reconstructed continuum mass is not an exactly preserved discrete Hamiltonian. Its convergence is checked, not assumed.

## Perturbation and domain

Start from the Q100,kappa=.03 solution of EINSTEIN_QBALL.md. Its phase frequency is about.645307235 and central lapse about.933462934.
Create a small expansion s=1+epsilon:
psi_initial(r)=f0(r/s),
Pi_initial(r)=i Pi_amplitude,0(r/s)/s³.
This preserves charge under radial scaling in the continuum; one final volume-weighted normalization makes initial discrete Q=100 exactly. Geometry is then recomputed, rather than kept equal to the background metric. Epsilon=.002; extra checks also use.001.

Run both epsilon=0 and epsilon=.002 at dr=.1,.05,.025, dt=.2dr, T=100, L=120. The chosen outer domain places the boundary beyond a light-speed wavefront emitted by the core during this window. The pre-existing exponentially small matter tail is not exactly compact, so no strict zero-tail assertion is made. Measured outer amplitudes remain around1e-20. A reflecting outer numerical boundary is not a model of eternal outgoing behaviour; no conclusion after a future reflected return is claimed.

Unperturbed runs reveal the numerical relaxation of a continuum boundary-value profile on the evolution grid. The primary signal is the perturbed central amplitude minus the unperturbed central amplitude at the SAME resolution. Reporting the perturbed run alone would mix this baseline error with the physical perturbation.

## Oscillation and decay

The central difference signal shows oscillations with typical peak separation about4.36 and angular frequency about1.44 in the asymptotic time coordinate. Its main FFT bin is1.44369 (finite-window resolution about.06277); peak timing gives1.44204. The many digits in peak-time records are sampling details, not a high-precision complex eigenfrequency.

Fit the positive-peak envelope over20<=t<=90 to C exp(-Gamma t). Results:

|dr|fitted Gamma|relative RMS error of envelope fit|
|---|---|---|
|.1|.0337339|.0438|
|.05|.0342508|.0453|
|.025|.0343826|.0456|

The fit is an approximate description of a mixed transient/radiative signal. It is not a solution of a full eigenvalue problem, nor evidence that there is only one mode or that the late-time tail is exactly exponential.

Maximum differences between central difference signals were1.81233e-5 (dr.1 versus.05) and4.46626e-6 (dr.05 versus.025), a ratio4.05782 consistent with second-order spatial convergence for this observable. This does not establish convergence of every derived observable at the same relative accuracy.

Halving the perturbation at dr=.05 changes the central signal approximately linearly: doubling the half-amplitude signal differs from the full-amplitude signal by at most.004705 of the full signal's maximum. Halving dt at fixed dr=.05 changes the central amplitude by at most1.87e-9 and mass by6.43e-10. Thus the measured decay in this window is not explained by the tested time-step error.

## Where energy and charge go

The polar/areal equations give outward geometric-energy flux through radius r:
P_E=-8pi r² sigma F² Re(Pi* psi_r).
Outward charge flux is
P_Q=-8pi r² B Im(psi* psi_r).

The code measures these at r approximately20 and compares with the growth of exterior geometric mass M_total-m(20)/G and exterior charge. Quantities quoted below subtract the unperturbed baseline.

At dr=.025, t=100:
initial excess mass DeltaM=.001031773638,
excess exterior energy=.001850693417,
excess exterior charge=.001298313548,
integrated excess energy flux=.001850804469,
integrated excess charge flux=.001298288799.
The independent flux and exterior differences agree well. There is no explicit friction term.

The radiated energy can exceed the initial excitation energy without violating conservation, because radiation also carries charge away from the core. From the previously checked first law dM0/dQ=omega,
M0(Q-Qout)=M0(Q)-omega Qout+O(Qout²).
Thus the approximate excitation budget for separated outgoing material is
DeltaM_initial=[Eout-omega Qout]+E_remaining + interaction/higher-order terms.
At the finest grid,
Eout-omega Qout=.001012882291,
leaving a difference1.88913e-5 from the initial excess. It would be incorrect to call that difference a precise measurement of remaining mode energy: mass discretisation error and finite-distance interaction terms are of comparable size.

The total mass drift is about4.23e-7 RELATIVE TO THE TOTAL MASS at the finest perturbed resolution, i.e. about3.55e-5 in absolute energy. That is about3.4 percent of the small initial excitation. Global charge drift is about3.1e-13 relative. Accurate charge conservation does not imply equally precise excitation-energy accounting. We therefore report a convergent radiative relaxation and an energy budget consistent at the few-percent excitation scale, not an exact percentage radiated.

At dr=.1,.05,.025, total mass drift in perturbed runs is8.66e-6,1.79e-6,4.23e-7 relative. It improves with spatial refinement. The near-exact unchanged answer under dt-halving confirms that this remaining error is mainly spatial in this test.

Spherical symmetry has no outgoing gravitational tensor-wave degree of freedom; the outgoing matter waves carry the measured energy and charge. These results do not compute gravitational waves from nonspherical motion.

## Express the change by an internal comparison

Using the unperturbed phase as an internal reference theta0=omega0 t, the measured amplitude oscillation has Omega/omega0 about2.23 cycles per phase cycle. The fitted amplitude loses a factor exp(-2pi Gamma/omega0) about.716 per phase cycle, or one factor e after about2.99 phase cycles. These are ratios of model processes rather than an assignment of laboratory seconds. The U(1) phase still needs an actual comparison/readout coupling before it is an operational physical clock. During perturbation the true local phase also changes; these quoted ratios use the specified unperturbed reference.

## What has changed in the evidence

The previous finite Hessian test found positive local energy curvature in selected initial-data directions. The new time calculation follows one particular radial perturbation, finds bounded damped oscillation over100 time units, and observes outward energy and charge transport with consistent refinement. Together these support persistence against the tested small perturbations over this window.

They do not establish stability for arbitrary amplitudes, all radial modes, nonradial modes, other branches, arbitrary future times, or a closed cosmological regime. Nor do they derive the Einstein action, field potential, asymptotic reference or operational clock mechanism from GTRCM. The new positive result is a concrete link between constrained energetic resistance, subsequent dynamics, and a trace in the surroundings.

Run radial_evolution.py first (requires einstein_qball.py, NumPy, SciPy); then analyse_radial_evolution.py and radial_extra_checks.py. The evolution script writes complete sampled series locally. Summary records and selected snapshots are committed in radial_evolution_results.json, radial_evolution_analysis.json and radial_extra_results.json. The full series is reproducible from the committed code and is not separately committed.
