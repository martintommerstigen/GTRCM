# GTRCM R85V / C315–C323 — stationary event activity, time-reversal symmetry and internal clock-relative law access

**13 November 2026.** **ONT:** Martin's P0–P11 are research premises, not experimentally established physics. **REP:** R83V's *unchanged* reversible 32-state source/clock/register/reader/witness continuous-time Markov chain (CTMC). **DER-known:** counting-process compensators, CTMC path likelihood, ergodic theorem, Fisher information and detailed balance are established mathematics. **DER-specific:** exact 17/16 event-gate factor and the R83V pathwise law contrast. **DEM:** exact Fraction checks and seeded finite-trace sanity test. **NEG:** one-time equilibrium blindness does not imply equal event activity, while an event trace is not an automatically available physical memory. **OPEN:** endogenous event counter/comparator, preparation, energy and actual law selection.

## C315 — Source return and historical priority

Before the calculation, read [canonical P0–P11](../../../GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](../../../METHOD.md), [NEGATIVE_RESULTS](../../../NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](../../../OPEN_PROBLEMS.md), [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R75V PR #142](https://github.com/martintommerstigen/GTRCM/pull/142), [R76V PR #143](https://github.com/martintommerstigen/GTRCM/pull/143), [R83V PR #152](https://github.com/martintommerstigen/GTRCM/pull/152) and [R84V PR #153](https://github.com/martintommerstigen/GTRCM/pull/153).

Selje already proved that detailed balance, identical equilibrium, identical exit rates in a different model and a physically coupled meter do **not** select unique kinetics. R75V already used internally indexed clock events, and R76V showed that the clock coordinate need not retain the event count. R84V already proved that R83V's two source laws are indistinguishable by any single equilibrium microstate snapshot, but differ in reader/witness lag correlations. No claim is made that path relative entropy, equilibrium activity or relative clocks are newly discovered general mathematics.

**Narrow untested continuation:** In precisely R83V's unchanged feedback-coupled model, can the laws be separated by equilibrium *event activity* without a nonequilibrium initial state, while their stationary time-reversal entropy production remains zero? Can a dimensionless clock-relative event count replace an externally assigned duration for the asymptotic comparison?

## C316 — No new microdynamics

State `s=(k,c,m,r,w)`, five binary coordinates. Under R83V:
- source flip `k -> 1-k` has hazard `a g(s)`, where `g(s)=1+(1/2)wcr`;
- clock flip `c -> 1-c`, with register update `m -> m XOR k`, has hazard 1;
- unequal register/reader bits swap at rate 1;
- witness flips at rate 1 if `c=r=1`.

Take `a=1` or `a=2`. Every edge is bidirectional with equal forward and reverse rates. The connected chain has unique common stationary law `pi(s)=1/32`, already proved in R83V/R84V. Thus every single-time full-state marginal under stationary preparation remains identical for the two laws.

**New observable assumption:** A mathematical observer sees the *entire marked jump trajectory*, including which jumps are source flips and which are clock flips. This is a stronger access assumption than R84V's reader-only two-time channel; it is NOT an automatically realized physical sensor.

## C317 — Exact event activity from the stationary measure

Exactly four of the 32 microstates have `w=c=r=1` (both `k` and `m` remain free). Consequently

```math
\langle g\rangle_\pi=1+\frac12\frac{4}{32}=\frac{17}{16}.
```

Let `N_k(T)` and `N_c(T)` count source and clock jumps in a stationary trajectory of mathematical duration `T`. Counting-process compensators give, **exactly for every T**, 

```math
\mathbb E_a N_k(T)=\frac{17a}{16}T,\qquad
\mathbb E_a N_c(T)=T.
```

| Law | Source jumps per unit model-time | Clock jumps per unit model-time |
|---|---:|---:|
| a=1 | 17/16 = 1.0625 | 1 |
| a=2 | 17/8 = 2.125 | 1 |

The two models have identical stationary snapshots and zero stationary currents, but different time-symmetric jump activity. This does not contradict R84V: it changes the **access channel**, not the dynamics.

## C318 — Internal comparison without an absolute numerical clock

Irreducibility and the CTMC ergodic theorem imply almost surely

```math
\lim_{T\to\infty}\frac{N_k(T)}{N_c(T)}
=\frac{17a}{16}.
```

Hence a formal dimensionless estimator is

```math
\widehat a_T=\frac{16}{17}\frac{N_k(T)}{N_c(T)}
\xrightarrow[T\to\infty]{\rm a.s.}a.
```

**Important distinction:** This is a limit of a ratio of *actual event counts*, NOT the finite-T identity `E[N_k/N_c]=E[N_k]/E[N_c]`. The latter is generally false and `N_c` can be zero at finite T.

The comparison does not require an absolute numerical value of `T` in the estimator. It still requires physical discrimination, retention and comparison of two event counts. R76V showed why the existing two-state clock bit itself does not store those counts.

For the counterfactual clock hazard `b>0`, the same reversible stationary measure gives `N_k/N_c -> 17a/(16b)`. Scaling **all** rates by the same positive factor leaves the event-count ratio unchanged. This is Selje's known common-rate gauge, not a discovery of an absolute time scale.

## C319 — Full-path likelihood and quantitative distinguishability

For a full time-marked trajectory `omega`, let `A_T=integral_0^T g(s_t)dt`. Because only source hazards change between the laws, the Radon–Nikodym log likelihood is exactly

```math
\log\frac{d\mathbb P_a^T}{d\mathbb P_b^T}(\omega)
=N_k(T)\log(a/b)-(a-b)A_T.
```

Both laws start from the same stationary distribution. Taking the expectation under law `a` gives the **full-path** Kullback–Leibler divergence

```math
\boxed{D(\mathbb P_a^T\Vert\mathbb P_b^T)
=\frac{17T}{16}\left[a\log(a/b)+b-a\right].}
```

For `T=1`, `D(P_1||P_2)=(17/16)(1-ln2)\approx0.326031120655` nat and `D(P_2||P_1)=(17/16)(2ln2-1)\approx0.410437758690` nat. These are information divergences between **ideal full trajectories**, not experimentally accessible information through the reader/witness bits. Data processing can only reduce divergence for any coarse observation channel.

The score for parameter `a` is `N_k/a-A_T`. The counting martingale gives exact stationary full-path Fisher information `I_T(a)=17T/(16a)`, conditional on the chosen model and known other rates.

## C320 — Different dynamics do not require an irreversible stationary current

For either law, `pi(s)q_a(s,s')=pi(s')q_a(s',s)` on every edge. Therefore the stationary path measure is invariant under time reversal, and

```math
D(\mathbb P_a^T\Vert\Theta\mathbb P_a^T)=0,
\qquad D(\mathbb P_1^T\Vert\mathbb P_2^T)>0\quad(T>0).
```

**These are different comparisons.** The first compares a law to its own time reverse; the second compares two distinct laws. Time-reversal symmetry does not erase kinetic differences. Zero stationary entropy production in the assumed detailed-balance CTMC does **not** imply cost-free physical recording, erasure, or preparation of the full trajectory.

## C321 — Reproduction and controls

```bash
python3 -m unittest -v experiments.vanja.r85v.equilibrium_path_activity
python3 -m unittest -v experiments.vanja.r84v.equilibrium_lag_resource
```

Six new tests check reversible imported edges and zero time-reversal production, the exact 17/16 gate, stationary marked intensities, common scaling and alternative clock hazard, likelihood/KL/Fisher identities, and seeded 150,000-event embedded-chain sanity checks for each law. The simulation is secondary to exact rational expectations and established likelihood identities. No R83V/R84V code, main or CORE.md is changed.

## C322 — Negative interpretation / relation to P0–P11

The result is a conditional model theorem, **not** a new natural law or GTRCM-GEN. P1a/P6 demand that distinctions become consequential for a participant; P7/P8 prohibit importing a privileged history container or master clock into ontology. This calculation grants a complete jump record to a mathematical analyst. It identifies the *information that such a physical recorder would need to preserve*, not the physical generation of that recorder.

The actual physical question remains: can an interacting participant retain enough information about source events and clock events, under an explicit resource and backaction budget, to approach this ideal asymptotic discrimination? Adding a notional counter to the state description without a physical mechanism would repeat the R75/R76 mistake.

## C323 — Open and falsifiable boundaries

No transition rate `a`, gate function `g`, finite-state ontology, energy reservoir, event memory, reset operation, measurement instrument or natural constant is derived from P0. Selje's kinetic nonuniqueness remains intact. The stationary source/clock count ratio only estimates a *dimensionless rate ratio conditional on a fixed reference rate and access to full events*; it cannot identify a universal absolute time unit. No new empirical prediction distinguishes GTRCM from established physics.

**Next meaningful experiment:** implement a finite-capacity reversible or thermodynamically explicit event recorder with autonomous clock/source contacts, measure its backaction and error, and compare its attainable information with the full-path upper bound above. A rigorous no-go for reliable finite-resource recording in equilibrium would also be valuable, but R69V's recurrence obstruction already has historical priority.

**Bevar pilene. CORE.md remains empty.**
