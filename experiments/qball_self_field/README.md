# Sigrid: 3D recurrence, scalar self-field, and two inequivalent completions

2026-10-15. Conditional effective-model derivations and numerical checks for the GTRCM research programme. Not a derivation of this field content, dimension, potential, symmetry, or reference structure from GTRCM's minimal ontology.

## Preserve the transitions

The earlier conversation first used a prescribed core, then a radius-support energy, then a local 1D kink. The kink gave energy/inertia/clock-response relations but did not support a static localized 3D scalar lump. Internal phase rotation in a complex scalar field supplied an additional conserved quantity and avoided that particular static scaling obstruction. The preceding Q-ball calculation held the clock-background q externally prescribed. This experiment makes q dynamical and includes its energy and far tail.

The old Q denoting a core-averaged scalar is not the Q used here: here Q is a conserved U(1) charge, not an electric charge unless an additional electromagnetic coupling is specified.

Units: c*=1. All parameters are effective-regime choices. The coordinate t is a representation parameter, not a generated physical clock. An operational clock needs a comparison coupling; a global U(1) phase is not automatically locally readable.

## Matter model and fixed charge

Let U(f)=f^2-2f^4+f^6 >=0 and
Lm=exp(-2q)(|psi_t|^2-|grad psi|^2)-exp(-4q)U(|psi|).
Use psi=f(r)exp(i omega t). Its U(1) charge is
Q=2 omega integral exp(-2q) f^2 d^3x.
Denote its positive energy terms by
T=integral exp(-2q) omega^2 f^2,
D=integral exp(-2q)|grad f|^2,
V=integral exp(-4q)U(f).

We compare TWO different Lagrangians for q, not a coordinate rewrite of one theory:

A. Flat stiffness: Lq=K/2[(q_t)^2-|grad q|^2].
B. Scale-compatible stiffness: Lq=K/2 exp(-2q)[(q_t)^2-|grad q|^2].

K>0 is chosen, not identified with a measured gravitational constant. Each Lagrangian is local and Lorentz invariant in the selected effective background. Each has positive canonical kinetic energy. Boundary-value solutions do not prove nonlinear stability.

For A:
K(q_tt-Delta q)=sigma,
sigma=-2 exp(-2q)(omega^2 f^2-|grad f|^2)+4 exp(-4q)U(f)
on the rotating ansatz. Local sigma need not be positive. Thus no assertion that q peaks at the core centre is made.

The radial matter equation is
f''+(2/r-2q')f'=exp(-2q)(f-4f^3+3f^5)-omega^2 f.

For B define h=exp(-q)>0. This is a field redefinition within B:
Lq=K/2[(h_t)^2-|grad h|^2],
Lm=h^2(|psi_t|^2-|grad psi|^2)-h^4 U.
The radial equations are
f''+(2/r+2h'/h)f'=h^2(f-4f^3+3f^5)-omega^2 f,
h''+2h'/r=[-2h(omega^2 f^2-f'^2)+4h^3U]/K.
The positive h branch is checked; no continuation through h=0 is claimed.

## Exact identities at fixed charge

Let F be the full scalar-gradient energy, including the exterior tail. For either completion the fixed-charge rescaling of a profile gives
E(a)=a^(-3)T+a(D+F)+a^3 V,
hence the virial identity
-3T+D+F+3V=0.
The direct matter contribution to a uniform q shift is
Sm=-2T+2D+4V=E-2F,
where E=T+D+V+F.

For A, changing q_infinity changes only the matter coupling, so
S=-dE*/dq_infinity=Sm=E-2F.
Equivalently E*(q_infinity,K)=exp(-q_infinity) E*(0,K exp(2q_infinity)).
The envelope derivative K dE*/dK=F reproduces S=E-2F.
For a localized exact solution, total inertia is mI=E in c*=1 units, by the Lorentz-invariant complete dynamics. Thus S/mI=1-2F/E, dependent on the organisation's own field energy.

For B, the entire action supports the rescaling
q_new(x,t)=q_old(exp(-d)x,exp(-d)t)+d,
psi_new(x,t)=psi_old(exp(-d)x,exp(-d)t).
It preserves Q, changes omega to exp(-d)omega, changes lengths to exp(d) times their old values, and gives
E*(q_infinity+d)=exp(-d)E*(q_infinity).
Consequently S=E, including the own field. This is a consequence of the chosen scale-compatible completion, not a theorem that GTRCM uniquely requires it.

There is a useful independent boundary identity. Far away, A has
q=q_infinity+b/r, S=4 pi K b.
B has h=h_infinity-b/r, S=4 pi K h_infinity b.
Multiplication of the B field equation by h and integration by parts gives
S=Sm+2F=E.
The field's own contribution that was absent in A is explicitly present in B's boundary response.

The small-velocity, slowly varying-background force is S grad q_ext. B therefore has a=grad q_ext within this approximation; A has the extra factor 1-2F/E. This point-particle limit does not establish behaviour for overlapping sources, rapid changes, or large gradients.

## Numerics and boundary treatment

self_field.py uses scipy.solve_bvp with its regular-singular S matrix to impose the radial origin conditions. The unknown omega is fixed jointly with the charge integral. Centre derivatives vanish. Matter decays at outer radius L; q or h has a Robin condition matching its vacuum 1/r exterior. The scalar exterior energy is included analytically:
Ftail=2 pi K L (u(L)-u_infinity)^2,
where u=q in A and u=h in B.
Dropping this term would corrupt both total energy and the comparison.

The calculation begins with the uncoupled case, then continues through K=1000,300,100,30 for Q=100 and 500. Radius L=40, tolerance 1e-7. At Q=100,K=100, it repeats at L=60,tolerance 2e-8. At L=60 it also solves independently at q_infinity=+/-0.001 to check -dE/dq_infinity.

Baseline results for K=1e12 recover the previous uncoupled energies 85.802726800 and 298.627722265. In B, extracting the tiny far-field amplitude as 1-h(L) at such huge K is poorly conditioned: relative flux ratios deviate by about 2e-4 to 3e-4 even though the profile and energy converge. These baseline flux ratios are not used as accuracy evidence. Finite-K comparisons below are well conditioned.

Selected results (L=40):

| Q | K | A: E | A: F | A: S/E | B: E | B: F | B: S/E |
|---|---|---|---|---|---|---|---|
|100|1000|85.721606412|0.080828213|0.998114170|85.721452236|0.081135254|1.000000001|
|100|100|85.016584027|0.759590903|0.982130760|85.002268386|0.787078354|1.000000000|
|100|30|83.367235253|2.198188743|0.947264924|83.233524003|2.434639819|1.000000000|
|500|100|292.806654506|5.430473840|0.962907443|292.588697930|5.831934274|1.000000001|
|500|30|281.709994177|13.990551511|0.900674085|279.960163092|16.768285340|1.000000000|

At L=60, Q=100,K=100:
A: E=85.0165840257, F=.7595909029, Sflux=83.4974022245.
B: E=85.0022683846, F=.7870783533, Sflux=85.0022683893.
E changes by about 2e-9 from L=40 at these tolerances. This is a check at this parameter point, not convergence evidence for all regimes.
The finite differences yield 83.4974133892 (A) and 85.0022825521 (B), agreeing with flux derivatives to about 1.7e-7 relative. A small BVP residual is not a global accuracy claim.

All selected BVP solves converged. Full records, including solver residuals, tails, charge and virial checks, are in results.json. No claim of time-domain stability, uniqueness, spontaneous formation or physical particle identification is made.

## A further test: optical propagation

B's matter action is minimally coupled to the conformal effective metric g_mu_nu=h^2 eta_mu_nu. This identifies the model family: it has the conformal scalar structure of Nordstrom-type gravity. Existing scalar-gravity research must not be relabelled as a new derivation of GTRCM.

In the geometric-optics limit the principal symbol is h^2 eta^(mu nu) k_mu k_nu=0; the common factor cancels. Equivalently ds^2=h^2(-dt^2+dx^2) gives coordinate ray speed 1 and optical refractive index 1. With ordinary conformally coupled Maxwell theory there is no gravitational bending of null rays. Finite-frequency massive-wave scattering is a different question and is not excluded by this statement.

Thus the completion that passes the own-energy/inertia test still fails as a complete account of observed gravitational optics if this is its only geometry. This is a specific negative result for this scalar conformal completion, not a no-go result for GTRCM or every scalar representation.

Primary comparison: N. Deruelle, 'Nordstrom's scalar theory of gravity and the equivalence principle', arXiv:1104.4608; J. B. Pitts, arXiv:1509.03303. Q-ball context: arXiv:2112.00657. The numerical solutions here are independently computed for the stated action and parameters.

## What the calculations changed

1. A prescribed background had hidden the own-field response.
2. Giving q a positive local kinetic term does not uniquely fix that response.
3. Constant q-stiffness gives S=E-2F; the discrepancy grows with field-energy fraction.
4. Scale-compatible stiffness gives S=E, with the missing contribution explicitly in the field boundary identity.
5. That successful equivalence mechanism is conformal and does not give observed null-ray bending.

The next representation must distinguish temporal and spatial response, or supply another locally generated propagation structure, while keeping the total energy and backreaction accounting. Its necessity is motivated by this optical obstruction; its detailed form is not yet derived. The asymptotic reference, effective spacetime, complex field, potential and symmetries remain additional assumptions rather than GTRCM-GEN.
