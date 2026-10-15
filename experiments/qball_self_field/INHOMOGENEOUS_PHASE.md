# Sigrid: why a locally negative term does not diagnose the whole organisation

2026-10-15. Continues BULK_DISPERSION.md by returning to the inhomogeneous self-gravitating background solutions of EINSTEIN_QBALL.md. The perturbation operators in this round HOLD THAT GEOMETRY FIXED. This is not the full coupled Einstein-scalar perturbation spectrum or an extension of the previous time-evolution window.

## A potential contradiction to check

The homogeneous calculation found instability for its low-amplitude recurrence branch. A finite nodeless star necessarily passes through low amplitudes in its transition region and tail. Does that invalidate the previous finite-energy and time-window checks? Only if the assumptions of the homogeneous calculation remain valid there. They do not.

Let the background be psi=f(r)exp(i omega t), N²=sigma²F, V(y)=y-2y²+y³. The homogeneous relation omega_local²=V_y(y) holds only when background gradients vanish. Define
delta(r)=V_y(f²)-omega²/N².
For a true radial solution this generally is nonzero. The background equation is
L_minus f=0,
L_minus=-(1/w)partial_r(P partial_r)+delta,
w=sigma r², P=wF.

Applying the homogeneous c_s² formula to every radius drops delta and the derivative operator that balances it. It is therefore not a controlled stability criterion for the wall or tail.

The numerical audit quantifies how misleading that shortcut would be. The fraction of charge in the region where the homogeneous formula WOULD label mu²<0,H=mu²+4omega_local²>0 is about.569 for Q100,kappa.03 and.120 for Q500,kappa.1. This is only a diagnostic of an invalid local substitution, not an actual measured unstable fraction.

## An exact phase identity on a nodeless background

For a small phase-component perturbation b=eta(r), define
Qminus[eta]=integral[P eta'²+w delta eta²]dr.
Since L_minus f=0 and f>0 in the interior, set eta=f h and integrate by parts:
Qminus[eta]=integral P f² h'² dr + [P f' eta²/f]_boundary.
With regular origin and decaying perturbations, or Dirichlet perturbations at the outer boundary, the boundary term vanishes. Hence
Qminus[eta]=integral P f²[(eta/f)']²dr >=0.

The global phase direction eta=f has zero quadratic form in the full asymptotic domain. This is expected from U(1) symmetry. It is a neutral direction, not an exponentially growing mode. The identity assumes a nodeless f; it cannot simply be extended through nodes of an excited background.

This is a statement about the phase spatial quadratic form in the specified static background, not by itself the complete coupled spectrum. Amplitude and phase time derivatives are coupled, and dynamical metric/momentum constraints are not included in this frozen-geometry operator test.

## Numerical checks of the identity

The code uses the previously derived nodeless solutions, not an imposed analytical shape. Four cases: Q100,500 and kappa.03,.1. Integration extends to r40, where the background tail is negligible. Smooth test functions h are 1 or Gaussian-windowed cosines with vanishing central derivative.

For Q100,kappa.03, one nonconstant test gives
direct gradient-plus-potential quadratic form=16.998057688201506,
factorised expression=16.99805768842841.
For the global phase direction, the separate positive gradient and negative potential integrals cancel to about1.5e-9. Thus the cancellation is a property of the background equation, not a decision to drop negative terms.

For Q500,kappa.1, the zero-mode gradient contribution is67.14520992683055 and the potential contribution is-67.14520992778291. Their sum is about-9.5e-10, consistent with zero at the numerical solution accuracy.

The direct phase operator is also discretised as a weighted symmetric tridiagonal matrix in cell-centred finite volume. The temporal weight is M=w/N², and the outer radius for the spectral comparison is25, with zero radial flux at the origin and Dirichlet perturbation at the outer face. The background itself was solved to radius60, so the exact symmetry mode f has a tiny nonzero tail at the spectral cutoff. A small finite-domain positive lifting is possible; it is negligible compared to the observed spatial discretisation error.

For Q500,kappa.1 the lowest direct phase eigenvalues at dr=.1,.05,.025 are
-5.51696e-5, -1.37749e-5, -3.44263e-6.
They approach zero with second-order convergence. The exact quadratic-form identity excludes interpreting these small negative finite-grid values as a physical phase instability. The next eigenvalue approaches about.3107 in the selected temporal normalisation. These spatial eigenvalues are not the coupled amplitude-phase frequencies.

## Why an amplitude negative direction also needs its constraint

With frozen metric, define L_plus=L_minus+mu², mu²=2f²V_yy. Direct amplitude operator eigenvalues include a robust negative direction for each tested case. That is a different variational problem from fixed total charge.

Let I=integral(w/N²) f² dr, with common angular factors absorbed. For fixed charge, minimising the phase kinetic energy over its distribution gives the reduced matter Hamiltonian
E[f;Q]=integral w[F f'²+V(f²)]dr+Q²/(4I).
The background has omega=Q/(2I) with consistently absorbed angular factors. For a real amplitude variation eta,
(1/2)delta² E_Q
=integral w eta L_plus eta dr
 + (4omega²/I)[integral(w/N²)f eta dr]².

The second term is positive. It is an exact consequence of holding the charge fixed in this reduced variational calculation. It is not an added spatially nonlocal interaction or instantaneous communication mechanism; it comes from eliminating the charge-distribution variable under a global conservation constraint.

In temporal-weight-normalised matrix coordinates v=M^(1/2)f, the correction is rank one:
K_Q=K_plus+4omega² vv^T/(v^T v).
The code evaluates its lowest eigenvalues using a sparse LinearOperator, independently of the earlier14-direction full-constraint ADM-energy Hessian.

At dr=.025,L=25:

|Q|kappa|lowest unconstrained amplitude curvature|lowest fixed-charge amplitude curvature|
|---|---|---|---|
|100|.03|-.245747|+.587137|
|100|.1|-.178202|+.608094|
|500|.03|-.059282|+.249952|
|500|.1|-.030157|+.164386|

For Q500,kappa.1 the fixed-charge minimum is .1636265,.1642344,.1643859 at dr=.1,.05,.025. The sign is resolved. The finite outer radius and the temporal-weight normalisation matter; these values must not be called the previous ADM-Hessian curvatures or dynamical mode frequencies.

This round uses a denser radial perturbation discretisation but freezes metric response. CONSTRAINED_ENERGY.md used fewer basis functions and recomputed the gravitational initial constraint. Neither test subsumes the other. The full coupled linearised Einstein equations, including momentum constraints for arbitrary phase gradients, remain a separate calculation.

## Coupled modes and limits of the result

In frozen geometry, amplitude and phase satisfy
(1/N²)a_tt+L_plus a-(2omega/N²)b_t=0,
(1/N²)b_tt+L_minus b+(2omega/N²)a_t=0.
Therefore eigenvalues of L_plus or L_minus alone are not normal-mode Omega². This note establishes the nonnegative phase quadratic form and numerically positive reduced fixed-charge amplitude form at the sampled backgrounds; it does not present a complete mode or gravity stability theorem.

## What changed in the interpretation

1. The homogeneous unstable branch remains genuinely unstable under its assumptions, as directly verified in BULK_DISPERSION.md.
2. Substituting an inhomogeneous wall amplitude into that homogeneous formula violates the background recurrence equation.
3. The full derivative operator balances local negative terms; the nodeless phase identity makes this exact.
4. A negative unconstrained amplitude direction need not survive the physically relevant conserved-charge restriction.

For GTRCM this is an explicit example of why operative context must be retained in the mathematics. The state, its gradients, the variable held fixed, and the allowed continuation all enter the result. A scalar local label such as frequency, density or potential curvature does not determine persistence by itself. The effective action and spacetime remain assumed in this controlled model; no claim is made that these identities generate the action from minimal relationing.
