# Sigrid: clock response, spatial response and the next optical test

2026-10-15. Continues README.md and its own-field calculation. Conditional effective metric audit, not a derivation of spacetime, field content or Einstein equations from GTRCM. The preceding constant-q-stiffness and scale-compatible completions are not silently replaced by the metric family below: no new source action or backreaction law is established here.

## What the previous optical failure does and does not show

The scale-compatible scalar completion gives g=h^2 eta, h=exp(-q). It can give S=E including own-field energy, but a common conformal factor does not change geometrical null rays. This failure concerns that coupling. It does not establish that every representation involving one scalar fails.

Use an asymptotically normalized static isotropic metric
ds^2=-N(x)^2 c^2 dt^2+S(x)^2 dx^2,
N=exp(-q), S=exp(p).

The coordinates are references used in this calculation. Local rods measure S dx and clocks measure N dt. These references have not been generated from the minimal GTRCM ontology.

## Three operational comparisons

Identical local clocks at rest have coordinate frequency ratio N_A/N_B. A photon exchanged in a static metric has constant coordinate frequency; its local frequency is omega_coordinate/N. This distinguishes source-cycle rates from the observed photon redshift.

For a test object with fixed proper rest mass m0, assume minimal metric coupling:
L=-m0 c^2 N sqrt(1-S^2 v^2/(N^2 c^2)).
Its coordinate inertial coefficient at zero velocity is m0 S^2/N, and its rest energy is m0 c^2 N. At zero velocity,
a=-c^2 N grad N/S^2=c^2 exp[-2(p+q)] grad q.
To first weak-field order, a=c^2 grad q; spatial response p does not enter that order. A coordinate coefficient is not the locally measured rest mass; constant N,S are removable by local coordinate calibration.

For geometrical null rays the optical index is n=S/N=exp(p+q). At weak field, q=A/r and p=gamma q+O(q^2) give n=1+(1+gamma)A/r+... . Integration along the zeroth-order straight ray gives
delta=2(1+gamma) A/b+O((A/b)^2),
where b is the asymptotic impact parameter. Thus p=-q gives zero deflection, p=0 gives 2A/b, and p=q gives 4A/b. The same lapse N is compatible with all three at this stage. This is the ordinary weak-metric/PPN relation, used as a check, not a new GTRCM result.

The minimally coupled complex scalar action in this metric is, up to unit conventions,
Lm=(S^3/N)|psi_t|^2-(NS)|grad psi|^2-(NS^3)U.
The previous conformal action is recovered at p=-q. Setting p=q changes these coefficients to exp(4q), 1, exp(2q), respectively. The previous Q-ball solutions and self-field identities therefore cannot be imported as if this were the same theory.

## Second-order ray calculation

Let epsilon=A/b and expand a specified optical index as
n=1+a1 epsilon u+a2 epsilon^2 u^2+O(epsilon^3), u=b/r.
The ray equation with azimuth phi is
(du/dphi)^2=n^2-u^2,
u''+u=(1/2)d(n^2)/du.
Use u(0)=0,u'(0)=1. Perturbation gives
u=sin(phi)+a1 epsilon(1-cos(phi))
  +(a1^2+2a2)epsilon^2[sin(phi)-phi cos(phi)]/2+O(epsilon^3).
The next zero occurs at phi=pi+delta, hence
delta=2a1 epsilon+pi(a2+a1^2/2)epsilon^2+O(epsilon^3).

For the specified exponential family q=A/r,p=gamma q,
n=exp[(1+gamma)A/r],
delta=2(1+gamma)epsilon+pi(1+gamma)^2 epsilon^2+... .
At gamma=1 this is 4epsilon+4pi epsilon^2.

For a Schwarzschild exterior in isotropic radius, a reference solution of general relativity,
N=(1-u_s/2)/(1+u_s/2), S=(1+u_s/2)^2, u_s=A/r,
n=(1+u_s/2)^3/(1-u_s/2)=1+2u_s+7u_s^2/4+... .
Its result is 4epsilon+(15pi/4)epsilon^2+... . The second-order difference from the exponential gamma=1 metric is (pi/4)epsilon^2. The asymptotic b, not the closest approach radius, is used throughout.

optical_response.py independently integrates the exact ray integral using u=u0 sin(theta), with u0=n(b/u0), and cancellation-controlled logarithmic ratios near the turning point. It compares decreasing epsilon values to the perturbative coefficients. The quadrature error estimate refers to the integral; extracting a tiny second-order coefficient also amplifies roundoff. The residual finite-epsilon departure of that estimate includes third and higher orders.

At epsilon=.001:
exponential gamma=-1: delta=0;
exponential gamma=0: delta=.0020031476052477792;
exponential gamma=1: delta=.004012614572569184;
Schwarzschild: delta=.00401182380992493.

At epsilon=.0001, (delta-4epsilon)/epsilon^2 is 12.57117263 for the exponential metric and 11.78524073 for Schwarzschild. The predicted limits are 4pi=12.56637061 and 15pi/4=11.78097245. Full records are in optical_results.json. The illustrative solar parameters in the script are rounded inputs, not a new fit to observations or precision solar modelling.

## A single scalar can label two functions without deriving their relation

One can use q alone to label both N and S, by choosing a function p(q). For Schwarzschild,
q=2 atanh(u_s/2),
p=q-2 log cosh(q/2)=q-q^2/4+O(q^4).
That relation reconstructs the chosen spherical exterior. It does not derive its dynamics, explain departures from spherical symmetry or establish how sources generate it.

There is also a concrete change to the vacuum equation. In Schwarzschild isotropic coordinates u_s=A/r is harmonic outside the source, but q is not:
Delta q=tanh(q/2)|grad q|^2.
Calling q harmonic while also importing the exact Schwarzschild lapse would therefore mix different nonlinear assumptions. At weak field q=u_s+O(u_s^3), so this inconsistency is easily missed by first-order tests.

## What additional local structure is required in the selected class

If an effective metric is built algebraically and without derivatives from a scalar q and eta_mu_nu alone, the only available rank-two tensor is F(q)eta_mu_nu. It is conformal. Splitting temporal and spatial coefficients requires another direction/tensor structure in that selected class. With a unit timelike vector u_mu one may write
g_mu_nu=exp(2p)eta_mu_nu+[exp(2p)-exp(-2q)]u_mu u_nu.
In its rest frame this gives the metric above. This is a representation of the missing structure, not its derivation. A current confined to a Q-ball does not automatically define a nonzero timelike direction in its exterior. Derivative-based scalar constructions are outside this algebraic restriction and remain possible research routes; no general scalar no-go theorem is claimed.

The optical test thus asks for both a local propagation structure and its backreaction law. Simply choosing p=q recovers the first-order bending coefficient while leaving those mechanisms and nonlinear coefficients undetermined.

Primary check for the second-order Schwarzschild coefficient: Epstein and Shapiro, Physical Review D 22, 2947/2950 (1980), DOI 10.1103/PhysRevD.22.2950. General weak-metric comparison: C. M. Will, Living Reviews in Relativity 17, 4 (2014), DOI 10.12942/lrr-2014-4. The formulas and ray integrals above are derived and computed for the stated metrics.
