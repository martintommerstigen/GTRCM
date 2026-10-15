"""Generate the report table from measured results, without rerunning evolution."""
import json
from pathlib import Path
import numpy as np
p=Path(__file__).parent
rows=json.loads((p/'harmonic_time_results.json').read_text())
base=[z for z in rows if z['dr']==.1 and abs(z['dt']-.02)<1e-9]
b={z['alpha']:z for z in base}
ratios=[]
for a in [.01,.02]:
 small=np.array([complex(*q) for q in b[a]['harmonic_fits'][-1]['upper_third_coefficient']])*a**3
 big=np.array([complex(*q) for q in b[2*a]['harmonic_fits'][-1]['upper_third_coefficient']])*(2*a)**3
 ratios.append((a,(abs(big)/abs(small)).tolist()))
table=[]
for z in rows:
 f=z['harmonic_fits'][-1];r=f['measured_to_expected_magnitude']
 table.append(f"| {z['alpha']:.3f} | {z['dr']:.3f} | {z['dt']:.6f} | {r[0]:.6f} | {r[1]:.6f} | {r[2]:.6f} |")
shifts=[]
for z in sorted(base,key=lambda z:z['alpha']):
 f=z['harmonic_fits'][-1];ref=z['perturbative_preparation'];a=z['alpha']
 shifts.append(f"| {a:.3f} | {(f['omega_fit']-ref['omega'])/a**2:.6f} | {(f['Omega_fit']-ref['Omega'])/a**2:.6f} |")
short=[z for z in rows if z['dr']==.1 and abs(z['dt']-.01)<1e-9][0]
normal=b[.02]
c1=np.array([complex(*q) for q in normal['harmonic_fits'][-1]['upper_third_coefficient']])
c2=np.array([complex(*q) for q in short['harmonic_fits'][-1]['upper_third_coefficient']])
time_change=max(abs(c1-c2)/abs(c1))
text=r'''# Direct time check of the outgoing third harmonic

Sigrid, 2026-10-15. Continuation of THIRD_HARMONIC.md. This is the same
conditional Einstein-complex-scalar comparison model, at Q=500, kappa=0.1.
It does not derive this action or its field content from GTRCM.

## Result

An independently time-integrated perturbation produces the predicted third
harmonic without an outgoing third-harmonic wave supplied in the initial data.
Its amplitude scales approximately as alpha^3. The measured complex wave agrees
with the harmonic-balance prediction within a few percent and small phase errors.
The earlier amplitude-decay law remains a perturbative prediction, not a
measured lifetime.

## Second-order preparation and nonlinear frequencies

Write x=(a,d), y=(b,c), where delta psi=a+i b and delta Pi=c+i d.
The rotating-frame linear operator is J=[[0,C],[D,0]]. Choose the mode v1
with J v1=i Omega v1 and max absolute real field displacement equal to one.
The perturbation expansion is

z(t)=alpha Re(v1 exp(i theta))
     +alpha^2[z0+Re(v2 exp(2i theta))]+O(alpha^3),

theta=(Omega+alpha^2 Omega2)t,
carrier frequency=omega+alpha^2 omega2.

v2 solves (2i Omega-J)v2=S2 with an evanescent exterior, as before.
The new static correction z0=(x0,0) and carrier shift are obtained together:

[D  g_omega] [x0    ] = [-S0_y       ]
[ell    0  ] [omega2]   [-mean(Q2)   ],

g_omega=(-f,pi),
ell=8 pi (weights*pi, weights*f),
mean(Q2)=4 pi sum weights*(X_a X_d-Y_b Y_c),
v1=(X,-iY).

This fixes the mean charge through second order. At third order, the
fundamental forcing S1 includes z0 and v2. If l J=i Omega l, solvability gives

Omega2 = l(S1+omega2 L_omega v1)/(i l v1),
L_omega(a,d,b,c)=(b,-c,-a,d).

For dr=0.1:
omega2=-0.104223398,
Omega2=-0.220388169.
The computed imaginary part of Omega2 is 6.8e-8 and the augmented static
system residual is 3.3e-13. These are numerical diagnostics, not exact identities.

The open upper sideband therefore has frequency

nu3(alpha)=1.025575632-0.765387904 alpha^2+O(alpha^4).

It remains above the exterior mass threshold 1 for the tested amplitudes.
A larger finite-amplitude extrapolation to channel closure is not justified by
this truncated series.

## Independent evolution and extraction

harmonic_time_check.py directly integrates the full nonlinear constrained
radial equations with RK4, recomputing geometry at every stage. No harmonic
forcing is applied during the evolution. The initial data contain v1, z0,
and v2; v3 is deliberately omitted. Momentum is rescaled to Q=500 exactly.
The inner prepared domain ends at r=30; its small tails are padded with zero
on an evolution domain ending at r=240. With T=400, the outer reflecting wall
cannot send a body-generated wave back to the probes during the test.
This causal statement concerns propagating matter waves; the constraints
remain solved across the domain at each stage.

Samples are taken near r=15,20,25 and at the central cell. A joint complex
Fourier fit to the central signal determines omega and Omega, allowing
harmonics -4 through +4. Using those frequencies, separate complex fits at
the probes extract the coefficient of exp(i(omega+3 Omega)t). Reported
ratios divide that coefficient by alpha^3 and compare with v3 from harmonic
balance at the same cell centres, including the physical factor 1/2 in
(a+i b)/2. No predicted third-harmonic coefficient is imposed on the fit.

The table uses t=200..400. At dr=0.075, actual cell centres differ slightly
from the nominal radii; the prediction uses those actual positions.

| alpha | dr | dt | magnitude ratio near r15 | near r20 | near r25 |
|---|---|---|---|---|---|
'''+ '\n'.join(table)+r'''

For the base grid, doubling alpha gives the following measured wave-amplitude
ratios (8 is the leading cubic prediction):

'''+ '\n'.join(f'- {a:.2f} to {2*a:.2f}: '+', '.join(f'{q:.5f}' for q in rr)+' at the three probes.' for a,rr in ratios)+f'''

Halving dt changes the extracted complex coefficient by at most {time_change:.3g}
relative across the probes. Refining dr from 0.1 to 0.075 leaves the
measured/predicted magnitude ratios within 0.0004 of their coarse-grid values.
This checks the consistency of two computations on each grid; it is not an
independent continuum extrapolation of the radiation coefficient. That
coefficient's spatial resolution study is in THIRD_HARMONIC.md.

The individual 100-unit windows fluctuate by several percent. Residual
turn-on transients are therefore still resolved; the agreement is not claimed
at subpercent accuracy. At alpha=0.02 on the base grid, the three long-window
phase differences are -0.02036, 0.00439, and 0.01374 radians.

Independent frequency-shift estimates from time evolution:

| alpha | (omega_fit-omega)/alpha^2 | (Omega_fit-Omega)/alpha^2 |
|---|---|---|
'''+ '\n'.join(shifts)+r'''

These agree with -0.104223 and -0.220388, respectively, to about 0.2 percent
or better across the tested amplitudes. Higher-order preparation and finite
amplitude corrections have not been separated from fitting and numerical errors.

## What remains unmeasured

The leading perturbative charge flux is approximately 12.9 alpha^6, and
E_exc approximately 75.6 alpha^2. Together with the radiated frequency this
gave alpha_dot approximately -0.0569 alpha^5. At alpha=0.02 and T=400 this
predicts only about 3.6e-6 relative amplitude decay and about 2.2e-7 loss of
excitation energy. The base run's maximum relative total-mass drift is
7.51e-6, about 0.0019 in absolute mass units: far larger than this loss.
Charge drift is about 2e-10 relative. Charge conservation and harmonic-wave
agreement therefore do not validate a measured damping rate.

The new evidence is narrower and useful: a linear bound mode can generate an
open nonlinear harmonic under the full evolution. An exactly localized,
strictly periodic nonlinear continuation would have to eliminate this
outgoing coefficient. It is nonzero in the calculated small-amplitude
continuation with no incoming radiation. This does not rule out every other
branch or prove global nonlinear stability.

For GTRCM work, the distinction is between continuing internal phase motion,
a slowly changing organized profile, and outgoing transport. A nearly fixed
profile does not mean an absence of change. The remaining foundational task
is still to derive the field content, action, geometry and operational
comparison couplings rather than assume this particular completion.

## Reproduction

Run OPENBLAS_NUM_THREADS=1 python harmonic_time_check.py with NumPy and SciPy.
It resumes completed parameter cases from harmonic_time_results.json; remove
that file to rerun all cases. The JSON preserves fitted windows, residuals,
frequency shifts, conserved-quantity drifts and preparation diagnostics.
Compressed time traces are generated locally by the script. This report's
tables are generated by write_harmonic_note.py from the JSON results.
'''
(p/'HARMONIC_TIME_CHECK.md').write_text(text)
print('max_relative_time_step_change',time_change)
