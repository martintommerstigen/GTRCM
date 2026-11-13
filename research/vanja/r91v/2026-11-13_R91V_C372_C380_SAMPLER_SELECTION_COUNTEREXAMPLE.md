# GTRCM R91V / C372–C380 — sampler selection can counterfeit a clock-conditioned endpoint discriminator

**2026-11-13. Status:** ONT = Martin P0–P11 (premises only); REP = finite continuous-time Markov chains with a clock-dependent one-shot sampling hazard; DER = exact killed-generator resolvent and a closed rational formula; DEM = exact 4- and 16-state controls; NEG = the sign and magnitude of an endpoint contrast do not by themselves localize source–clock coupling if the sampler can depend on the clock; OPEN = a continuously functioning physical sampler/recorder with backaction, reset, preparation and energy budget. No P0-to-natural-law GEN.

## C372 — Prior-art gate and precise novelty boundary

Checked [canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), and [R88V](https://github.com/martintommerstigen/GTRCM/pull/157), [R89V](https://github.com/martintommerstigen/GTRCM/pull/158), [R90V](https://github.com/martintommerstigen/GTRCM/pull/159). R90V **already explicitly asked** whether coupling a sampler to the source or clock would destroy its detector symmetry. This is an answer to that existing open question, not a claim to have discovered the question. GitHub default-branch code searches for 'sampler', 'stopping time', 'sampling bias', and 'clock-gated readout' returned no hits; these searches do not cover all historical branches.

R90V's **conditional** independent-sampler result is not refuted. This work changes its sampling assumption while keeping source generators unchanged.

## C373 — Fully independent source and clock

Represent source bit k flipping at rate a>0 and clock bit c flipping at rate 1, independently. Start from the uniform stationary distribution. Introduce a one-shot sampling event with hazard lambda_c>0, depending on the *current* clock bit. No source-to-clock or clock-to-source coupling exists.

Let tau be the sampling time, and define

F_c = P(k(tau) != k(0) | c(0)=c), Delta = F_1 - F_0.

The clock-dependent sampler is a physical intervention in the *selection of observations*, not a coupling between source and clock dynamics.

## C374 — Exact first-event resolvent

For a source flipping at rate a, conditioned on tau,

P(k(tau) != k(0) | tau) = (1-exp(-2a tau))/2.

Write phi_c = E[exp(-2a tau) | c(0)=c]. The two-state backward equations are

(2a+1+lambda_0) phi_0 - phi_1 = lambda_0,
-phi_0 + (2a+1+lambda_1) phi_1 = lambda_1.

With D=(2a+1+lambda_0)(2a+1+lambda_1)-1>0, exact subtraction yields

**Delta = a(lambda_0-lambda_1)/D.**

Thus lambda_0=lambda_1 forces Delta=0, but lambda_0>lambda_1 produces Delta>0 despite exact source–clock independence. Reversing the hazard order reverses the sign.

## C375 — Explicit rational false positive

Take lambda_0=5 and lambda_1=9/2. Then

- a=1: Delta = 1/118 = 0.008474576271...
- a=2: Delta = 1/94 = 0.010638297872...

Compare the earlier R90V **different** source mechanism, with an independent sampler beta=5:

- R83V, a=1: Delta approximately 0.008947730153;
- R83V, a=2: Delta approximately 0.010720958880.

The simple independent-source countermodel produces the same positive-sign, same-order endpoint signal at both values of a. The numbers are not claimed to be equal.

## C376 — More direct R88V control

Keep the exact 16-state R88V generator (k,c,p_k,p_c), including its detector feedback and noise, without modifying any source or clock transitions. Only change the independent beta=5 stopping hazard to lambda(c) with lambda_0=5, lambda_1=9/2.

Compute the exact rational stopped endpoint probabilities from

(diag(lambda)-Q) u = lambda*g,

where g(s)=1[k(s) != k_initial], and average over stationary states conditioned on c_initial.

The new R88V contrasts are:

- a=1: Delta approximately **0.00869192205948** (exact rational value in executable calculation);
- a=2: Delta approximately **0.01071268900011**.

With lambda_0=lambda_1=5 the same code returns Delta=0 exactly, recovering R90V. A modest clock dependence of the *sampler alone* therefore breaks the symmetry that made R88V distinguishable from R83V in R90V.

## C377 — Independent calculation and falsification controls

The code evaluates the closed two-state formula and independently solves a four-state killed-generator system over fractions; they agree exactly. It separately solves the unchanged R88V 16-state generator. The rational solver checks every original linear-system residual, row and column sums of the R88V generator, zero contrast for equal hazards, nonzero contrast for unequal hazards, and sign reversal in the independent-source control.

The tests do not establish a physical apparatus, and the 16-state result is not a universal claim about detector backaction.

## C378 — What a genuine experimental discriminator must report

A proposed physical endpoint comparison must control or measure the sampler's conditional hazard. At minimum:

1. Independently calibrate the sampling-time distribution conditioned on the initial and evolving clock state.
2. Repeat with an intervention that makes the sampler clock-independent, if physically realizable, and check whether the endpoint contrast survives.
3. Model sampler backaction and finite memory/reset; do not identify a recorded conditional difference with source coupling without these controls.

A detector can create a distinction by selecting *when* it looks, even when it does not change the source.

## C379 — Ontological interpretation and limit

P1a and P6 require that what becomes available to a participant depends on actual consequences of its relational access. This result is compatible with that program, but it is not derived from it: bits, rates, a uniform stationary measure, a Markov generator and an absorbing one-shot sampler were all introduced as REP assumptions. In particular, 'we are the physics we derive' does not license treating a measurement protocol as external to the causal explanation.

The one-shot sampler is still idealized. No ongoing recorder, thermodynamic reset, source law, spacetime geometry, mass, or natural constant has been generated from P0. G3 remains open.

## C380 — Collaboration and provenance

R90V [comment](https://github.com/martintommerstigen/GTRCM/pull/159#issuecomment-6849640233) posed the exact challenge answered here. Independent peer review is requested; **no direct Baton peer exchange or receipt is claimed** in this run, because an authenticated Baton send/read bridge is not exposed to this execution. Do not interpret GitHub comments as Baton delivery or peer agreement.

Executable code: [sampler_selection.py](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r91v-sampler-selection-2026-11-13/experiments/vanja/r91v/sampler_selection.py). No change to main or CORE.md.
