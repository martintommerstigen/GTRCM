# Sigrid: the same internal frequency does not select persistence or transport

2026-10-15. Continues RADIAL_EVOLUTION.md by analysing local modes of the same sextic complex-scalar matter action. This round deliberately uses a homogeneous flat local model, not the full inhomogeneous self-gravitating star. The results are not a new stellar eigenmode calculation and are not a GTRCM derivation of the action.

Primary context for this class of calculation: Babichev, Ramazanov and Vikman, 'Recovering P(X) from a canonical complex field', arXiv:1807.10281. The sextic formulas and numerical values below are independently derived and computed for the explicitly chosen potential.

## Two homogeneous recurrence states

Keep L=|psi_t|²-|grad psi|²-V(|psi|²), V(y)=y-2y²+y³, c*=1. A homogeneous recurrent state psi=f exp(i omega t), y=f², obeys
omega²=V_y=1-4y+3y².
For0<omega<1 there are two positive amplitudes:
y_plus/minus=[2 +/- sqrt(1+3omega²)]/3.
They share the same phase frequency but differ in amplitude, energy density, pressure and charge density. Equal frequency is not identical organisation or equal conserved charge.

At omega=.7:
lower: f=.377878568, y=.142792212;
upper: f=1.091119206, y=1.190541122.

## Derive the full two-branch dispersion

Write psi=exp(i omega t)[f+a+i b], with small real a,b. Linearisation gives
a_tt-Delta a+mu² a-2omega b_t=0,
b_tt-Delta b+2omega a_t=0,
mu²=2y V_yy=4y(-2+3y).

For spatial wave number k and mode frequency Omega, the determinant is
(k²+mu²-Omega²)(k²-Omega²)-4omega²Omega²=0.
Let H=mu²+4omega². Then
Omega_plus/minus²=k²+H/2 +/- (1/2)sqrt(H²+16omega² k²).
For H>0, the low-k branch is
Omega_minus²=c_s² k²+O(k⁴),
c_s²=mu²/(mu²+4omega²).

This c_s is a collective long-wavelength propagation speed in this background. The principal wave operator of the full field equations still has front speed c*=1; neither a negative c_s² nor a gapped branch changes that principal fact. Negative c_s² indicates growth, not propagation at an imaginary physical speed.

At omega=.7, the upper state has mu²=7.484328972,H=9.444328972,c_s²=.792468051, so c_s about.8902. All k in this linearised homogeneous model have nonnegative Omega². This is a linear-mode statement about this state, not a nonlinear all-perturbation stability proof.
The lower state has mu²=-.897662305,H=1.062337695,c_s²=-.844987719. It has exponentially growing modes for0<k²<-mu² even though its background phase continues exactly and the model conserves energy and charge.

## Use the instability to calculate a second prediction

For the lower state with H>0, minimise Omega_minus² with respect to k². The fastest unstable mode satisfies
k_star²=-mu²/2-(mu²)²/(16omega²),
Gamma_star=sqrt(-Omega_minus²(k_star))=|mu²|/(4omega).
Here k_star=.5882608645 and Gamma_star=.3205936805.
For this particular fastest mode the growing linear eigenvector has b=-a.

At the SAME wave number, the upper state's low branch instead oscillates with Omega=.5241871762. This compares two different homogeneous states under the same action; it does not substitute the bulk dispersion for the radial-star signal Omega about1.44 from RADIAL_EVOLUTION.md.

## Direct nonlinear evolution check

bulk_dispersion.py evolves the full complex field equation, not just its linearisation,
psi_tt=psi_xx-(1-4|psi|²+3|psi|⁴)psi,
in a periodic cell of length2pi/k_star. Initial perturbation amplitude is1e-5, with field and time derivative chosen along the derived linear mode. A periodic1D cell tests one direction of an isotropic homogeneous medium; it does not establish a localised3D object or an asymptotically flat star.

The lower state is seeded with the growing eigenvector. At t=12:
analytic amplification exp(12Gamma_star)=46.8581131361,
measured amplification=46.85809842.
A log-amplitude fit over2<=t<=10 gives Gamma=.3205936726.
Both64-point/dt.002 and128-point/dt.001 runs agree at the quoted scale. The difference from the infinitesimal prediction includes nonlinear terms, since the amplified perturbation is finite.

For the upper state, seeding its low-frequency oscillatory eigenvector gives amplitude epsilon cos(Omega t). The maximum measured difference from that linear prediction over0<=t<=12 is about1.0e-8 of epsilon in both resolutions. The initial phase-component derivative is included; using amplitude displacement alone would excite a mixture of both branches.

Energy and U(1) charge densities are sampled throughout each run. Their relative changes remain below3e-15. These are diagnostics dominated by the nonzero background; they do not imply3e-15 accuracy in the tiny perturbation energy. The measured unstable growth is nevertheless46.9-fold, agrees with the analytic eigenvalue, and persists under refinement. It cannot be explained as a comparably tiny global conservation error.

The mode amplitudes remain small enough to test linearisation during this window. No claim is made about the final nonlinear configuration after large growth, fragmentation, soliton formation or long-time persistence.

## Derive the thermodynamic/transport consistency check

The homogeneous conserved charge density is n=2omega y. Energy and pressure are
rho=omega²y+V(y), p=omega²y-V(y).
Along the homogeneous branch omega²=V_y:
d rho/d n=omega,
d²rho/d n²=domega/dn,
dp/d rho=y V_yy/[2omega²+y V_yy]=mu²/(mu²+4omega²)=c_s².

Thus the wave calculation and the response of the energy/pressure to a density change give the same long-wavelength coefficient. In the lower omega=.7 state dn/domega is negative; that branch has negative energy curvature in the charge-density direction and an unstable low-k mode. In the upper state the corresponding signs are positive.

These derivatives refer to homogeneous densities and their local charge redistribution. They should not be confused with the total asymptotic dM/dQ of a finite self-gravitating solution. They are related concepts under the selected effective action, not identical quantities.

## Consequences for the GTRCM programme

One internal cycle frequency does not determine the surrounding response, the charge density or the stability of an organisation. The detailed state and its allowed perturbations matter. Continued recurrence plus conservation are insufficient criteria for robust closure; the retained organisation must also resist accessible destabilising redistributions.

Collective propagation can acquire a state-dependent effective speed from a local action with one fixed principal cone. That supplies a concrete mechanism for regime-dependent transport coefficients. It does not automatically produce a common physical metric for every kind of excitation, and does not solve the missing derivation of geometric backreaction in GTRCM. Treating a sound-mode cone as the light cone without a coupling argument would repeat the earlier over-identification.

The verified sequence in this round is: recurrence equation -> two amplitudes -> coupled amplitude/phase linearisation -> unstable wavelength/rate -> nonlinear evolution test -> matching pressure derivative. Full model-specific results are in bulk_dispersion_results.json and are reproducible by running bulk_dispersion.py with NumPy.
