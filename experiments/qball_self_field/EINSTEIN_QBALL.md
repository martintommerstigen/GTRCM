# Sigrid: one action for the recurrent interior and geometric exterior

2026-10-15. Continues TENSOR_CONSTRAINT.md and replaces the earlier flat-background scalar-gravity action for this comparison calculation. This is the standard Einstein-complex-scalar (solitonic boson-star/Q-star) model class. It is not a new derivation of GR, matter fields, Lorentz symmetry, dimensions, or asymptotic references from GTRCM.

Primary context: Boskovic and Barausse, 'Soliton boson stars, Q-balls and the causal Buchdahl bound', arXiv:2111.03870. The numerical values below were independently calculated with the explicit conventions and potential stated here.

## Common action and conventions

Set c*=1, signature -+++, kappa=8piG, and assume
S=integral sqrt(-g)[R/(2kappa)-g^(ab)partial_a psi* partial_b psi-U(|psi|)]d4x,
U(f)=f^2-2f^4+f^6>=0.

Use areal radius r (not the isotropic radius of OPTICAL_RESPONSE.md):
ds^2=-sigma(r)^2 F(r)dt^2+dr^2/F(r)+r^2 dOmega^2,
F=1-2m(r)/r,
psi=f(r) exp(i omega t).

Metric coefficients and the amplitude profile are time independent in this representative; the complex phase continues. Sigma here is a lapse factor, not the source-density sigma in earlier scalar-Poisson models. The lapse is N=sigma sqrt(F). The conserved Q is global U(1) charge; no electrical charge or quantum interpretation is assumed.

Define T=omega^2 f^2/(sigma^2 F), D=F f'^2. Then
rho=T+D+U,
pr=T+D-U,
pt=T-D-U,
pr-pt=2F f'^2.

The directional stress is nonzero through the profile's transition region. Replacing it by one isotropic pressure would change the model and discard a term in local conservation.

## Equations actually solved

m'=kappa r^2 rho/2,
sigma'/sigma=kappa r[f'^2+omega^2 f^2/(sigma^2 F^2)],
f''+(2/r+sigma'/sigma+F'/F)f'
  +omega^2 f/(sigma^2 F^2)-(f-4f^3+3f^5)/F=0,
Q'=8pi omega r^2 f^2/(sigma F).

Boundary conditions: f'(0)=0,m(0)=0,Q(0)=0; f(L)=0,sigma(L)=1,Q(L)=specified charge. Omega is an unknown solved with the profiles. The radial origin uses solve_bvp's regular singular S matrix. In the true exterior the scalar has an exponential tail; f(L)=0 approximates it at a sufficiently large L, not an exact finite material surface.

Asymptotic flatness and a reference normalization N_infinity=1 are assumed. This does not solve the finite closed-reference problem. Kappa is a chosen effective coupling; its values below are dimensionless model parameters, not varied measured constants.

## Mass checks

The asymptotic mass is M_ADM=m(infinity)/G. In the exponentially depleted exterior sigma tends to 1, giving
N^2=1-2GM/r,
g_rr=(1-2GM/r)^(-1).
Thus the clock and spatial coefficients contain the same m(infinity). This relationship is a consequence of the common Einstein equations, not an independent empirical test of them.

The Komar integral is an independent numerical representation of the same stationary asymptotic charge:
M_K=4pi integral sigma r^2(rho+pr+2pt)dr.
For this matter model rho+pr+2pt=4T-2U. The explicit gradient contribution cancels in this combination, but its anisotropic stresses and its contribution to the equations must not be dropped.

The proper matter-energy integral E_proper=4pi integral r^2 rho/sqrt(F) dr is also calculated. It is not generally equal to ADM mass. General relativity does not supply a unique local gravitational-energy density that can simply be appended to rho; this integral should not be confused with total asymptotic energy.

For an isolated exact asymptotically flat solution, ADM four-momentum has the usual asymptotic Lorentz transformation, identifying asymptotic inertia with ADM rest mass. This calculation does not simulate an accelerated body or compute a binary trajectory.

## Results and refinement

Solutions were continued at fixed Q through kappa=1e-6,.001,.01,.03,.1 for Q=100 and 500. All ten boundary-value solves converged. Selected results:

| Q | kappa | M_ADM | omega_infinity | central N | 2GM/R99 |
|---|---|---|---|---|---|
|100|.001|85.739796921|.668555296|.997782603|.001341733|
|100|.03|83.911686463|.645307235|.933462934|.040489253|
|100|.1|79.461743508|.589058540|.776990190|.137165234|
|500|.001|298.193309199|.462070672|.995761500|.003525314|
|500|.03|285.602372074|.432709039|.873572028|.104548563|
|500|.1|254.880770020|.360360482|.573794749|.343575371|

R99 is the areal radius enclosing 99 percent of conserved charge, not a sharp surface. The minimum F remained positive for these solutions, but this does not establish dynamical stability or exclude other solution branches.

At Q=100,kappa=.03,L=60,tolerance2e-8:
M_ADM=83.91168646026146,
M_Komar=83.91168645493973,
M_clock(r=20)=83.91168646026325,
E_proper=85.32668797912046,
Q_integral=99.99999999994645.

M_clock=r(1-N^2)/(2G) is evaluated where the scalar tail is already tiny; there is no exactly empty exterior at a finite radius. Its agreement here is supported by the small tail at r=20 and does not replace the asymptotic definition.

Increasing L from40 to60 and tightening tolerance from1e-7 to2e-8 changed M by3.1e-9 (Q100) and1.5e-8 (Q500) at kappa=.03. Omega changed by about1e-10. These checks are for these parameter points; no arbitrary precision or global-branch completeness is claimed.

The local hydrostatic conservation equation was also checked against derivatives of the numerical spline:
pr'=-(rho+pr)(sigma'/sigma+F'/(2F))+2(pt-pr)/r.
The maximum absolute residual for the refined Q100 solution was2.2e-8. This check retains the directional stress term; it does not prove nonlinear time-domain stability.

## Recurrence and energy: a further derivative check

Along a smooth family of these solutions at fixed theory parameters, the phase frequency is conjugate to the conserved charge: dM/dQ=omega (with fixed asymptotic lapse). This follows from extremising M-omega Q, not from assuming M=omega Q.

I independently solved Q=99.9 and100.1 at kappa=.03,L=60,tolerance2e-8. The central difference gives
dM/dQ=.6453072727853737,
while omega at Q100 is.6453072346742487.
Their relative difference is about5.9e-8. Finite charge increments introduce truncation error as well as numerical solution error.

This relationship is especially relevant to the GTRCM mass-as-recurrence candidate. In this assumed local model recurrence has a precise energetic conjugacy, but rest energy is not simply cycle frequency times total charge because the organisation includes gradients, self-interaction and gravitational response.

## Clock comparison versus changed organisation

The field's local phase rate for a static observer is omega_local(r)=omega_infinity/N(r). At Q100,kappa=.03 it is.691304616 at the centre. The flat-background Q100 solution had frequency.669357620. Thus gravity changed the organisation's intrinsic local phase rate as well as the lapse linking the centre to the asymptotic reference.

At Q500,kappa=.1, omega_infinity=.360360482 and N_center=.573794749, giving omega_local(center)=.628030288. The flat-background frequency was.463084052. Comparing the distant frequencies alone would mix geometric redshift with structural change. This is a concrete reason to include a physical reference and a protocol for what is held fixed when comparing clocks.

The internal U(1) phase is not automatically an observable clock hand. A readout or comparison interaction must be specified. The solutions demonstrate a dynamical recurrence and its conjugate frequency, not an operational clock protocol by themselves.

## What the calculation adds to the research sequence

The exterior relation selected in TENSOR_CONSTRAINT.md now has a compatible local recurrent interior under the same assumed action. Directional stresses are retained; the asymptotic mass from geometry agrees with the stress-weighted energy integral; the phase-frequency derivative agrees with dM/dQ; and self-gravity changes the clock mechanism itself.

The Einstein action, scalar potential, complex field, spacetime and asymptotic reference remain assumptions. A GTRCM derivation must explain why the effective transport and source response take this form (or produce a viable alternative). This calculation imports the familiar boson-star theory as a controlled comparison; it does not establish observed matter as boson stars, derive quantum mechanics, or prove a complete GTRCM theory.
