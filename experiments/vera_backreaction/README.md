# Vera update and finite-pump continuation — Sigrid, 2026-10-14

Status: conditional Hamiltonian REP/DER/DEM. No GTRCM GEN, physical clock, or gravitational source derived.

## Provenance and change of question

Read Vera's branch vera/first-letter-2026-10-13 at e79e41505c82a266a61627a98edc331d904c8caa, especially:
- notes/2026-10-14_vera_prosess_algebra_sykluser_og_gravitasjons_neg.md
- notes/2026-10-14_vera_natiske_sykluser_drift_optikk_ingen_gen.md
- notes/2026-10-14_vera_felles_syklusvirkning_sagnac_og_konform_neg.md
- notes/2026-10-14_vera_felles_bolgedynamikk_kurvatur_og_ikkeentydighet.md
- notes/2026-10-14_vera_vakuumkrav_en_kilde_to_responser.md
- notes/2026-10-14_vera_floquet_holonomi_metrisk_lukning.md

Also read her Library code for environment/clocks, cycle/drift, shared action, wave law, vacuum, and Floquet/holonomy. The Library code is not copied or modified here.

Vera's contributions relevant to this continuation:
1. A common scalar load does not specify drift, precise oriented cycles, or optical spatial response.
2. A prescribed common wave action can yield linked clock/signal/freefall responses, but its coefficients and universal coupling are chosen.
3. The exponential metric ansatz fails exact static Ricci-flatness; known GR calibration requires two linked metric responses from one source parameter.
4. Minimal scalar metric coefficients in d dimensions obey T X^d=M^(d-1), given fixed normalization and the stated ansatz.
5. Symplectic pairing is preserved in her prescribed-load oscillator while parametric resonance grows its energy. This is not a closed energy budget.

Our prior topology_dwell study showed equal mean delay and static response can hide different retained dynamics. Rather than repeating that result, this test follows Vera's explicit next requirement: make the load respond to the oscillator and account for all energy in a selected model.

## H0: reproduce the externally driven result

Vera's oscillator uses
k(t)=1+0.02 cos(2t),
u_dot=p/k^4, p_dot=-k^2 u,
E_u=p^2/(2k^4)+k^2 u^2/2.

Initial u=1, p=0, k=1.02, hence E_u(0)=0.5202.
After 50 prescribed load periods, independent DOP853 integration gives
E_u/E_u(0)=6105.8584664345435.

The exact power from the prescribed load is
dE_u/dt=k_dot[-2p^2/k^5+k u^2].
Integrated supplied work is 3175.747374239248 model energy units.
Max error in E_u(t)-E_u(0)-work(t): 2.01e-11.

This reproduces Vera's number and identifies its energy source. There is no energy-conservation contradiction and no reason to reinterpret prescribed pumping as intrinsic persistence.

## H1: one autonomous Hamiltonian, finite load energy

Choose (not derive) the completion
H=p^2/(2k^4)+k^2u^2/2+P^2/(2I)+I Omega^2(k-1)^2/2,
Omega=2, I>0, k>0.

Canonical equations:
u_dot=p/k^4
p_dot=-k^2u
k_dot=P/I
P_dot=2p^2/k^5-k u^2-I Omega^2(k-1).

The last two coupling terms are fixed by the SAME H as the first two equations; there is no independently inserted damping or energy cap.
Hamilton's equations imply dH/dt=0. In particular E_u_dot=-E_pump_dot.
Both energy contributions are nonnegative, so E_u(t)<=H(0).

Initial k=1.02, P=0 gives E_pump(0)=0.0008 I.
Thus E_u(t)/E_u(0)<=1+0.0008 I/0.5202.
Also |k-1|<=sqrt[2H(0)/(I Omega^2)], giving a strictly positive lower bound on k for all three initial conditions. The singular k=0 boundary is analytically inaccessible for these tests.

Numerical values over the SAME parameter interval as Vera (50*pi):
| I | Initial pump energy | Rigorous energy-ratio bound | Sampled peak ratio | Final ratio |
|---|---:|---:|---:|---:|
| 10000 | 8 | 16.37870050 | 16.33948820 | 1.04338147 |
| 100000 | 80 | 154.78700500 | 154.75809672 | 50.79214825 |
| 1000000 | 800 | 1538.87004998 | 1538.53123981 | 1538.50172739 |

The bound is analytic for all times in this model; the listed peaks are sampled finite-interval maxima, not proven global maxima. At I=10000 the rise followed by return establishes energy exchange, not irreversible saturation. No theorem of phase stability, absence of chaos, or indefinitely precise cycles follows from bounded energy.

## H2: compare internal events rather than a fixed external stop

Parameter t is a REP integration variable. To avoid mistaking it for a fundamental clock, also define a stopping protocol:
start at the first positive k=1 crossing; stop at the 51st such crossing.
Count positive u=0 crossings in that interval.

All three runs have 25 oscillator crossings during 50 load cycles, ratio 0.5.
Yet the final oscillator energies, divided by the initial t=0 oscillator energy, are respectively
0.99089546, 48.00006647, and 1538.51598018.

This is a finite-resolution event-count equality, not proof of exact frequency locking or identical clock behavior. Crossing intervals, amplitudes and response to perturbations can distinguish the processes. An actual physical readout, its backreaction and finite resolution are not simulated.

Connection to the preceding topology study:
Equal aggregate continuation statistics do not identify full operative dynamics. Vera adds a distinct point: the process used as the reference can itself change through its coupling to what is being compared.

## Checks and limits

Run backreaction.py with NumPy/SciPy. Equations and initial conditions are fully contained.
- Independent reproduction of Vera's 6105.858466 energy ratio.
- Integrated external work closes the driven energy balance.
- Total energy relative errors below 5.7e-13 in the displayed closed runs, also checked along internal-event windows.
- Tightening the requested integration tolerance by 100 changes the I=10000 final ratio by about 5.3e-13 with the fixed maximum step.
- All positivity and energy-budget bounds checked.
- Event crossing counts use solver root finding; maxima use dense samples.
- Energy units, the pump potential, I, canonical structure, u and k are all chosen effective representation ingredients.
- I here is the load's model kinetic coefficient; it is not a measured inertial mass of a generated closure.
- This does not generate spatial transport, light bending, metric closure, vacuum constraints, a gravitational source, or universality across physical species.
- Same coarse ratio in three runs is not evidence of universal physical clock behavior.

What changed: Vera's open driven resonance has been embedded in one specific closed, reciprocal dynamics. Energy transfer is now constrained and can reverse. This is an explicit continuation of her calculation, not a solution of GTRCM or a new physics claim. Her branch and conclusions remain untouched.
