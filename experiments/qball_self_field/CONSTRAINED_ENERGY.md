# Sigrid: test persistence by varying constraint-satisfying initial data

2026-10-15. Continues EINSTEIN_QBALL.md. Finite-dimensional fixed-charge ADM-energy test for the same assumed Einstein-complex-scalar action. This is not a complete mode spectrum, time-domain evolution, or proof of nonlinear stability. No GTRCM derivation of the assumed action is claimed.

## Why recompute gravity for each perturbation?

Convergence of a stationary boundary-value problem does not establish a stable organisation. Changing the matter profile while holding its old geometry fixed would also test data that violate the gravitational constraint. This calculation changes both the profile and its charge distribution, and solves the Hamiltonian constraint anew for each change.

Take a spherical initial slice with zero extrinsic curvature K_ij=0, a real scalar psi=f(r), and imaginary normal time derivative n^a partial_a psi=i chi(r). The radial matter momentum density vanishes because Re[(i chi)* f']=0. The momentum constraint is therefore satisfied on this slice. The imaginary momentum represents internal phase motion: this is not a state with every process stopped.

The geometry on the slice is dr^2/F+r^2 dOmega^2, F=1-2m/r. The charge and density are
Q=8pi integral r^2 f chi/sqrt(F) dr,
rho=chi^2+F f'^2+U(f), U=f^2-2f^4+f^6.

Define j=f chi/sqrt(F). Then Q=8pi integral r^2 j dr and
chi^2=F(j/f)^2.
The Hamiltonian constraint becomes the linear first-order equation
m'+kappa r A m=(kappa/2)r^2[A+U(f)],
A=f'^2+(j/f)^2.
Its solution with m(0)=0 is
m(r)=exp[-I(r)] integral_0^r exp[I(s)] (kappa/2)s^2[A(s)+U(s)] ds,
I(r)=integral_0^r kappa s A(s) ds.

Thus a changed f,j pair determines its own gravitational initial geometry. A positive F branch is checked for the explicit finite perturbations.

The energy to vary is M_ADM=8pi m(infinity)/kappa, not a matter energy evaluated in the old metric. No local gravitational energy density is added by hand.

## Exactly fixed charge

Starting from a solution f0, j0, choose
f=f0 exp(u),
j=j0 exp(v)/Z,
Z=<exp(v)>_j0.
The numerical baseline is first normalised so that integral8pi r^2j0=Q exactly at the integration resolution. This ensures the new total charge is the same Q. At any perturbed point chi is reconstructed from j,f,F; it is not held equal to the old phase-frequency expression.

The baseline j0=omega f0^2/(sigma F) follows from the solution of EINSTEIN_QBALL.md. The constraint reconstruction reproduces its ADM mass within 2.4e-9 for the tested cases.

For u and v, use smooth radial functions exp[-r^2/(2R^2)] cos(k pi r/R), k=0,...,n-1, with R=R99/1.8. Their first derivatives vanish at the centre. Each basis is orthonormalised with the baseline charge-density weight. The charge basis has its weighted means subtracted. A purely constant phase-density rescaling is removed by Z and is not an independent variation.

Use n=3,5,7 functions for each variable, giving 6,10,14 independent coefficients. The tested spaces are finite, radial, and confined to real amplitude/imaginary momentum initial data. Spatial phase gradients, general real momenta with their momentum constraints, nonradial distortions, translations, multi-object configurations and time-domain radiation dynamics are not comprehensively tested.

## Hessian and checks

Let z denote the 2n coefficients. Compute
M(z)=M(0)+g.z+(1/2)z^T H z+... .
Central differences use h=.0005. At n=7 the code repeats h=.001 and .00025, and doubles integration points from12001 to24001 on0<=r<=40. Simpson integration and cumulative Simpson integration evaluate the charge normalisation and constraint solution.

The raw central-gradient estimates have O(h^2) contamination from higher derivatives and can look larger than the actual stationary residual: e.g. for Q100,kappa.03,n7, max|g_h|=.0107484 at h=.0005 and .00268693 at h=.00025. Richardson cancellation (4g_h/2-g_h)/3 reduces the estimated residual to2.4e-7. This step dependence must not be misreported as a physical nonzero first variation. The corresponding residuals for Q500 are a few1e-6.

All Hessian eigenvalues in the tested subspaces were positive. These eigenvalues are energy curvatures in a specified normalised coefficient basis, not dynamical frequencies. Their magnitudes depend on that normalisation. The sign is the relevant local energetic result.

Selected smallest eigenvalues at n=7:

|Q|kappa|h=.0005 estimate|small-step extrapolated estimate|
|---|---|---|---|
|100|.03|39.298168|39.298283|
|100|.1|36.237444|36.237238|
|500|.03|185.103588|185.100489|
|500|.1|141.357545|141.354312|

Doubling the radial integration resolution changed these eigenvalues by at most6.2e-6. Finite-difference step dependence is larger for the high-charge cases, about.003, but far too small to change the sign. Tiny nonmonotonic differences under basis enlargement are within these finite-step effects; no exact monotonic convergence claim is made.

The minimum curvature remains positive as the tested basis grows. For Q100,kappa.03 its values for6,10,14 directions are39.9445,39.3016,39.2982. For Q500,kappa.03 the corresponding values are185.1207,185.1031,185.1036 at the finite difference step used.

## Finite changes along the weakest tested direction

Diagonalising H supplies a normalised weakest tested direction e_min. Recompute the full nonlinear constraint energy at z=epsilon e_min rather than merely using its quadratic approximation.

For Q100,kappa.03:

|epsilon|M(epsilon)-M(0)|
|---|---|
|-.02|.007832857524|
|-.01|.001961599754|
|+.01|.001968156343|
|+.02|.007885289685|

The quadratic prediction at epsilon=.01 is .001964908393. The small asymmetry between positive and negative changes is compatible with higher-order terms.

For the more compact case Q500,kappa.1, the energy increases are .007221916805 and .006917760407 at epsilon=-.01,+.01; at epsilon=-.02,+.02 they are .029521713892 and .027087926963. The reconstructed minimum F stays positive (.66678 and .66655 for the latter pair), so this check has not crossed a horizon in the chosen initial data. Q is preserved by construction.

## Interpretation for the research sequence

We now have more than a converged shape: changes of internal amplitude and charge distribution cost ADM energy in every direction of the tested finite subspaces while the initial gravitational constraints continue to hold. This is evidence of a local constrained energy minimum against those perturbations.

It does not establish a spectral gap over all admissible fields: a direction outside the tested subspaces could reduce energy, and phase/momentum sectors and nonradial perturbations require their own treatment. Nor do energy curvatures tell us the oscillation rate without the appropriate kinetic/symplectic operator. A time simulation would be a different test, not a visual restatement of this Hessian calculation.

In GTRCM terms, persistence can here be probed by the cost and consequence of allowed reorganisations while retaining inherited constraints (fixed Q and gravitational constraints). The selected dynamics gives a measurable local resistance to these reorganisations. It remains an effective representation rather than a derivation of the organising laws from minimal relationing.

Existing stability research provides context, not a substitute for this limited check: M. Gleiser, 'Stability of boson stars', Phys.Rev.D38,2376 (1988), DOI10.1103/PhysRevD.38.2376; Kleihaus,Kunz,Schneider, arXiv:1109.5858. Neither their global conclusions nor time-domain stability are assumed to follow from the table above.
