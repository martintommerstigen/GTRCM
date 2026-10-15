"""Generate the charge-transport report from completed evolution results."""
import json
from pathlib import Path
import numpy as np
p=Path(__file__).parent
rows=json.loads((p/'harmonic_flux_results.json').read_text())
base=[z for z in rows if z['T']==400]
long=[z for z in rows if z['T']==800][0]
table=[]
for z in rows:
 f=z['flux_fits'][-1]
 table.append('| '+f"{z['alpha']:.3f} | {z['dr']:.3f} | {f['window'][0]}..{f['window'][1]} | "+' | '.join(f'{q:.6f}' for q in f['charge_flux_coefficient'])+' |')
by={z['alpha']:z for z in base if z['dr']==.1}
scales=[]
for a in [.01,.02]:
 q1=np.array(by[a]['flux_fits'][-1]['charge_flux_coefficient'])*a**6
 q2=np.array(by[2*a]['flux_fits'][-1]['charge_flux_coefficient'])*(2*a)**6
 scales.append(f'- {a:.2f} to {2*a:.2f}: '+', '.join(f'{q:.4f}' for q in q2/q1)+'.')
lf=long['flux_fits'][-1]
text=r'''# Direct third-harmonic charge transport and the moving background

Sigrid, 2026-10-15. Continuation of HARMONIC_TIME_CHECK.md and
THIRD_HARMONIC.md. Q=500, kappa=0.1 in the same assumed Einstein-scalar
comparison model. Q is a conserved U(1) quantity, not an identified electric
charge. The action, geometry, potential and field content remain assumptions
in this GTRCM research track.

## Current measured from the time evolution

The preceding time check measured a complex wave amplitude. This calculation
also records the spatial derivative and geometry and measures its current.
For the rotating-field representation,

Q_R = 8 pi integral_0^R r^2 Im(psi* Pi) dr,
Phi_Q(R) = -8 pi R^2 B Im(psi* partial_r psi),
B=sigma F.

The nonlinear evolution equations imply dQ_R/dt=-Phi_Q(R), with zero flux
at the regular origin. This is transport through a surface, not destruction
of the globally conserved quantity. The sign is positive for an outgoing
exp(i nu t-i k r) wave with nu>1 and k>0.

On the finite-volume grid, at face j+1/2 use

psi_face=(psi_j+psi_(j+1))/2,
grad_face=(psi_(j+1)-psi_j)/dr,
B_face=(B_j+B_(j+1))/2.

These give the exact semidiscrete charge current. Summing the cell equations
telescopes to this face expression. A smooth complex-field numerical check
of dQ_inside/dt+Phi_Q gave a maximum absolute residual 1.25e-14 at three
surfaces. RK4 time integration itself does not preserve charge exactly.

harmonic_flux_check.py evolves second-order prepared data with no third
harmonic initially supplied. It uses the same independent time integrator
as the preceding check, extended to record face fields, gradients and B.
It fits the central carrier and mode frequencies, then fits face fields and
gradients at those frequencies. If u3 and g3 are the fitted physical complex
coefficients of exp(i(omega+3 Omega)t), it measures

C_Q,time(R)=-8 pi R^2 mean(B_face) Im(u3* g3)/alpha^6.

This is a frequency-resolved coherent current, not the unfiltered total
current. Averaging B before multiplying is a leading exterior-channel
approximation. It omits correlations with oscillatory geometry and other
harmonics at higher order; it is not an exact decomposition of the full
nonlinear current. The matched exterior is nearly vacuum at these probes.

## Measured coefficients

The leading perturbative prediction at dr=0.1 is C_Q=12.9234251, or about
12.921862 when evaluated using the identical discrete face current at these
interior probe positions. At dr=0.075 the asymptotic prediction is 12.92919.
The columns below are near R=15,20,25; exact radii are in the JSON.

| alpha | dr | fitted time window | C_Q near R15 | near R20 | near R25 |
|---|---|---|---|---|---|
'''+ '\n'.join(table)+r'''

For the T=400 cases, doubling alpha gives these current ratios; the leading
alpha^6 prediction is 64 at each probe:

'''+ '\n'.join(scales)+r'''

The T=800 check uses L=460 rather than 240 so that matter waves emitted
from the body cannot return from the reflecting outer wall before the end.
The nonlinear metric constraints continue to be solved across the domain.
Only this one longer case was run; this is not a full late-time convergence
study.

'''+f'''In its last combined window, the relative spread across the three current
measurements is {lf['relative_flux_spread']:.6g}. Individual 200-unit windows
still differ by several percent. The better combined-window agreement is
not evidence for monotonic transient decay or subpercent overall accuracy.
All fitted coefficients are preserved in harmonic_flux_results.json.

'''+r'''## Exterior direction diagnostic

For the fitted nu3 and background Schwarzschild mass, let y_out(R) be the
outgoing vacuum solution's logarithmic derivative and y_in=y_out*.
The fitted pair (u3,g3) can be resolved locally into

A_out=(g3-y_in u3)/(y_out-y_in),
A_in=(y_out u3-g3)/(y_out-y_in).

Then the net current is exactly the outgoing contribution minus the incoming
contribution within this two-solution fit. The algebraic current identity
is checked in the JSON; it is not an independent physical validation.

'''+f'''For the T=800 combined window, |A_in/A_out| is
{', '.join(f'{q:.6g}' for q in lf['incoming_to_outgoing_amplitude_ratio'])}
at the three probes. These small residual components include finite-window
transients, the vacuum-matching approximation and finite differences. They
must not be interpreted as evidence for a wave sent in from infinity.

'''+r'''## Why radiated energy is not simply the lost oscillation energy

Let Q_c be charge remaining in the body and M_*(Q_c) the organized background
branch. At leading adiabatic order write

M_c=M_*(Q_c)+C_E alpha^2,
dM_*/dQ_c=omega,
Phi_Q=C_Q alpha^6,
Phi_E=nu3 Phi_Q,
nu3=omega+3 Omega.

Local conservation gives

Q_c_dot=-C_Q alpha^6,
M_c_dot=-nu3 C_Q alpha^6.

Differentiating the body energy therefore gives

omega Q_c_dot+2 C_E alpha alpha_dot=-nu3 C_Q alpha^6,
2 C_E alpha alpha_dot=-(nu3-omega) C_Q alpha^6,
alpha_dot=-[3 Omega C_Q/(2 C_E)] alpha^5.

This recovers the earlier coefficient about 0.0569 and explains why using
nu3 in place of nu3-omega for the excitation loss would be wrong. C_E, omega,
Omega and C_Q change as the background changes; their derivatives enter
beyond this leading small-amplitude approximation.

Using Q_c_dot/alpha_dot and holding the leading coefficients fixed,

Q_c(alpha)-Q_c(alpha0)=C_E/(3 Omega) (alpha^2-alpha0^2),
C_E/(3 Omega)=113.614611.

For alpha0=0.02, the formal leading-order complete-relaxation budget is:

- Initial excitation energy: 0.03023113.
- Charge transferred from body to exterior: 0.04544584.
- Background mass change: -0.01637702.
- Total outgoing energy: 0.04660815.

The outgoing energy exceeds the initial excitation energy because the body
also changes its background branch. The identity is
0.04660815=0.03023113+0.01637702.
At half the initial amplitude, the corresponding leading transferred charge
would be 0.03408438. These integrated values are extrapolations of the
adiabatic law; the simulations have not run through full relaxation or
measured these long-time transfers.

## Meaning and limits for the GTRCM programme

This is a concrete instance of persistence balance: what the reduced body
loses is transported to the rest of the system. A dissipative-looking
amplitude equation follows from open transport in the chosen reversible
field model, rather than an inserted friction term. A continuing profile,
internal phase motion and redistribution are distinct aspects of the same
solution and must be retained together.

The new numerical evidence concerns the current of the third harmonic.
Mass drift is still much larger than the predicted finite-duration
excitation-energy loss, so the slow alpha^5 damping rate remains unmeasured.
No conclusion about all perturbations, nonspherical stability, quantum
measurement, or the derivation of this model from GTRCM follows from these
radial tests.

Run OPENBLAS_NUM_THREADS=1 python harmonic_flux_check.py to reproduce. The
script resumes completed parameter cases from harmonic_flux_results.json;
remove that file to rerun them all. Local compressed traces are generated
by the script. write_harmonic_flux_note.py generates this report's tables.
'''
(p/'HARMONIC_FLUX_CHECK.md').write_text(text)
print('Wrote report; long-window current coefficients:',lf['charge_flux_coefficient'])
