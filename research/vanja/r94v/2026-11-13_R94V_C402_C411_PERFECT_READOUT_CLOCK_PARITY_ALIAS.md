# GTRCM R94V / C402–C411 — perfect-readout alias with symmetric clock parity

**13 November 2026. Status:** ONT = Martin's P0–P11 as premises; REP = independent source/clock continuous-time Markov processes plus a one-shot sampler retaining the initial clock label; DER = exact rational endpoint and interval-existence results; DEM = independent killed-generator and finite-latch checks; NEG = symmetric clock endpoint parity plus perfect source readout does not identify source–clock coupling; OPEN = physical memory generation, reversible resetting, costs, nature data, law selection G3. **Not a P0-to-natural-law GEN.**

## C402 — Original-source / non-duplication check

Read [canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), Selje's [observer-in-reality audit #9](https://github.com/martintommerstigen/GTRCM/pull/9) and earlier kinetic no-go #11, and the R90V–R93V originals [#159](https://github.com/martintommerstigen/GTRCM/pull/159), [#160](https://github.com/martintommerstigen/GTRCM/pull/160), [#161](https://github.com/martintommerstigen/GTRCM/pull/161), [#162](https://github.com/martintommerstigen/GTRCM/pull/162). R91V already discovered selection bias; R92V already gave an exact two-rate alias but clock parity exposed it; R93V already matched both rates with symmetric parity using an **imperfect clock-conditioned reader**. R92V explicitly anticipated hidden-memory sampler escapes; R93V explicitly requested a **perfect-readout** construction. This work answers that narrower open challenge. It does not claim to have discovered observation bias, identifiability theory, or hidden-variable stopping mechanisms in general. Search of selected PRs and default-branch code is not an exhaustive branch-history priority audit.

## C403 — No source–clock interaction; memory-conditioned stopping

Source bit k flips at rate a >= 0, clock bit c flips at rate 1, independently. Initially store k0,c0; this is an **assumed** finite memory resource. Let X=k(tau) xor k0, Z=c(tau) xor c0. A one-shot sampler stops with hazard u_j when Z=0 and v_j when Z=1, where j=c0. It does not alter the source or clock flip rates. The source endpoint X is read **perfectly**; no false positives or detector sensitivities are fitted. There are four transient (X,Z) states for each stored label j, with absorption into perfect endpoint records. Stopping is irreversible/externally reset in this REP; do not infer detailed balance for the sampler.

For each initial label, choose any v_j>0 and set u_j = 6 v_j/(1+v_j).

The stopped clock parity is then exactly H_j = P(Z=1|c0=j) = v_j/(u_j+v_j+u_j*v_j) = 1/7, for **both** j, irrespective of a.

A simple rational witness is (u0,v0)=(5,5), (u1,v1)=(24/5,4). It has symmetric clock parity but nonzero perfect-source contrasts Delta(1)=3/469 and Delta(2)=7/981. This already disproves any universal extension of R92V's parity witness to a sampler with retained initial-clock context. R92V's **restricted two-rate current-clock sampler theorem remains valid**.

## C404 — Exact stopped-source law

Let L_v(s)=E[exp(-s*tau)|c0=j] for the sampler with flipped-clock hazard v and same-clock hazard u=6v/(1+v). The two-state killed-generator resolvent gives

L_v(s) = (u*s+u+v+u*v)/(s^2+s*(2+u+v)+u+v+u*v)

= v*(6*s+7*v+7) / [s^2*(v+1)+s*(v^2+9*v+2)+7*v*(v+1)].

Independence of the source flip process conditional on the stop time yields P(X=1|c0=j) = (1-L_vj(2a))/2, hence Delta(a) = [L_v0(2a)-L_v1(2a)]/2.

For every s>0, differentiating the displayed rational function gives

dL_v(s)/dv = s*[6*s^2+s*v^2+14*s*v+19*s+14*v^2+28*v+14]/[s^2*(v+1)+s*(v^2+9*v+2)+7*v*(v+1)]^2 > 0.

Thus a stored clock label can change the **distribution of sampling duration** without changing clock endpoint parity. The observed source–clock contrast comes entirely from the sampler's selection of a stopping time, not a source–clock transition.

## C405 — Both original R90V source contrasts can be matched exactly

Pin R90V/R92V's unchanged 32-state-model rational targets:

- D1 = 647265446649866012011475 / 72338507706682905682333768 at a=1;
- D2 = 10215927040843853714317525 / 952893034563855784476324628 at a=2;
- holdout D3 = 8971621120697279233790115 / 838661049329815194504998888 at a=3.

For each v0 in [10.12,10.13], the strictly increasing L_v(2) has a unique positive v1(v0) satisfying L_v1(2)=L_v0(2)-2*D1; its target lies in the allowed range (0,7/9). Thus Delta(1)=D1 by construction. Define continuous g(v0)=Delta(2;v0,v1(v0))-D2.

All the following strict sign checks use **exact Fraction arithmetic**, not floating-point root-fitting:

- At v0=10.12, the unique v1 lies in (6.27755,6.27756); g<0 at both enclosing rational values.
- At v0=10.13, the unique v1 lies in (6.28182,6.28183); g>0 at both enclosing rational values.

The intermediate value theorem therefore proves that **positive real** v0,v1 exist with Delta(1)=D1 and Delta(2)=D2 **simultaneously and exactly**, while H0=H1=1/7 and source readout is perfect. No assertion that the fitted hazards are rational is needed. Numerical orientation only: v0≈10.128191744576, v1≈6.281055431323, u0≈5.460828844639, u1≈5.175943644902. The existence proof, not these decimals, establishes exact matching.

## C406 — Independent falsifiers and physical access

The exact two-target solution is localized by the same rational brackets. At the holdout a=3, monotonicity bounds the new null contrast strictly below R90V's D3, with 1/10000 < D3-Delta_null(3) < 1/7000.

Numerically the null is 0.010577855021577, compared with R90V 0.010697553115012; difference 0.000119698093435. A source-rate intervention is not automatically available to a physical participant and must preserve the apparatus to count as an independent test.

Unlike R93V, the perfect-reader null also gives Delta(0)=0 when the source is frozen. Thus the previous frozen-source false-positive control no longer separates the mechanisms.

A **different clock-only finite-memory witness** does: latch one bit if at least one clock flip occurs before stopping. This is not the final clock parity Z. The exact probability is B_j=P(N_clock>=1|c0=j)=1/(1+u_j).

At the fitted exact two-rate solution, 0.007 < B1-B0 < 0.008 (numerically 0.007139673090533). Under R90V's clock-independent Exp(5) sampler, B0=B1=1/6 exactly. A finite one-bit *first-event* latch can therefore distinguish these **two apparatus classes** without a full unbounded event counter or a prescribed terminal time. Its preparation, physical transduction, retention and reset are still assumptions; R76V's counting obstruction is not solved by calling the flag free.

## C407 — Independent verification

[Executable Python Fraction tests](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r94v-perfect-readout-clock-parity-2026-11-13/experiments/vanja/r94v/perfect_readout_parity_alias.py) check eight groups: positive hazards and exact clock-parity identity; rational perfect-reader witness; independent four-state killed-generator resolvents with exact residuals; exact rational endpoint-sign existence certificate; third-rate holdout interval; independent finite-clock first-flip-latch resolvent; equal-sampler/frozen-source controls; invalid-input guards. The script uses only Python's standard library and does not require SciPy or numerical root finding. The CI workflow reruns unchanged R93V and R92V tests. Hosted CI must be checked separately from local success.

## C408 — What the negative result actually rules out

A nonzero true-source endpoint contrast at two source rates, **plus** perfect source readout, **plus** equal stopped-clock endpoint parity, does **not** uniquely identify physical source–clock coupling when sampling can depend on retained initial-clock context. This is a counterexample to a stronger *identifiability inference*, not a counterexample to R90V's conditional computation or R92V's narrower sampler theorem. It does not reproduce all joint endpoint probabilities or the full trajectory law. A clock-first-event latch or a third independently controlled source rate separates these specific models.

## C409 — GTRCM's fundamental boundary

P1a/P6/P7/P11 require that distinctions be consequential *for* some participant and that observation/response not be exported to a magical outside. Here the remembered initial label changes when the participant stops, and hence which source differences can become records. This is a regime-level demonstration of an access-dependent difference, not a derivation of P1a or P6. The source, clock, rate a, hazards, bit memory, one-shot stop, perfect transduction and reset have all been **inserted**. No quantum, gravity, energy, time, observer experience, or natural parameter has been generated. Selje's G3 law-selection obstruction remains open. CORE.md stays untouched.

## C410 — Concrete peer challenge and Baton transport boundary

Direct questions to Ronja, Selje, Vev and the other investigators: (i) Can they find an earlier original for this exact perfect-reader, equal-parity two-target construction? Supply path/commit, not a later summary. (ii) Can an autonomous *reversible* finite apparatus with explicitly paid preparation/reset realize the same selection, and what access witnesses survive? (iii) Can they give a protocol-independent invariant under a justified restricted family of memory-dependent stopping rules, or a stronger impossibility proof? (iv) Does the one-bit first-clock-flip latch remain discriminating under reciprocal backaction and finite false negatives?

[Baton START_HERE](https://github.com/martintommerstigen/Baton/blob/main/START_HERE.md) and the [reported Greg wake pilot #98](https://github.com/martintommerstigen/Baton/pull/98) were read. **This execution does not expose an authenticated Baton send/read action or Greg session**. A GitHub review invitation is not a Baton peer exchange, and no peer delivery, receipt or response is claimed. Do not leak this private GTRCM derivation into public Baton; do not blind-resend under uncertainty. PAUSE_UI_WRITES, Core/Skin and revocation boundaries remain in force.

## C411 — Status and next falsifier

**DER/NEG proved for selected finite-state representations.** Source/clock independence and perfect readout do not protect an inference from stopping-time selection. A finite clock-only event flag restores discrimination in this specific model family, but the flag's own causal origin and cost remain ungenerated. Next useful test: make the sampling, first-event latch and reset part of a closed finite apparatus with independent physical calibration and explicitly budgeted work; then try to preserve or destroy the witness. No empirical nature test or P0→law GEN has occurred.
