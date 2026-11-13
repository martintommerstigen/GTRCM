# GTRCM R92V / C381–C391 — exact two-rate alias, then an internal clock-only falsifier

**2026-11-13.** ONT: Martin P0–P11, especially P1a/P6/P8/P11, are premises, not physics theorems. REP: unchanged R83V 32-state reversible CTMC with an independent exponential sampler of rate 5, versus R91V's independent source/clock CTMC with clock-dependent one-shot sampler. DER: exact rational two-point inversion and clock-parity identity. DEM: unchanged source-generator resolvents, independent 4-state resolvent, and clock endpoint controls. NEG: two independent source-rate measurements of a clock-conditioned source endpoint contrast do not identify source–clock coupling when the sampler is uncalibrated. OPEN: finite memory, autonomous preparation, reset, physical rate tuning, independent natural data, and G3. **Not GTRCM-GEN.**

## C381 — Source-first and non-duplication gate

Read [canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), [R88V #157](https://github.com/martintommerstigen/GTRCM/pull/157), [R89V #158](https://github.com/martintommerstigen/GTRCM/pull/158), [R90V #159](https://github.com/martintommerstigen/GTRCM/pull/159), [R91V #160](https://github.com/martintommerstigen/GTRCM/pull/160), and [Baton's source-first entry](https://github.com/martintommerstigen/Baton/blob/main/START_HERE.md). R91V **already** established the one-rate false positive and proposed sampler calibration. R92V does not claim discovery of selection bias or of conditional endpoint access. Its narrower new test is: can the R91V independent-source countermodel reproduce **both** exact R90V contrasts at a=1 and a=2 with one fixed pair of sampling hazards, and can an endpoint-only internal clock control break that alias? GitHub default-branch code searches and PR title/body searches are not an exhaustive audit of historical branches.

## C382 — Two unchanged mechanisms

Model S (R83V/R90V): 32 states s=(k,c,m,r,w), unchanged R83V transitions and uniform stationary preparation. A one-shot sampling event has independent hazard beta=5. Define

`Delta_S(a) = P(k_tau != k_0 | c_0=1) - P(k_tau != k_0 | c_0=0)`.

Exact rational killed-generator resolvents (beta I-Q)u=beta g give

- a=1: **647265446649866012011475 / 72338507706682905682333768** = 0.008947730153273112...
- a=2: **10215927040843853714317525 / 952893034563855784476324628** = 0.010720958880258515...
- a=3: **8971621120697279233790115 / 838661049329815194504998888** = 0.01069755311501186...

These are derived from the *existing* R83V generator, not a new choice of its rates. Parameter a=3 is an additional **hypothetical model sweep**, not an experimental manipulation of nature.

Model N (R91V): k flips at rate a and c at rate 1, completely independently. Only the sampling hazard depends on the current clock bit: lambda_0 or lambda_1. This is a selection mechanism, not source–clock interaction. Both models assume the initial source and clock bits are remembered perfectly until comparison.

## C383 — Exact inversion, not approximate numerical fitting

Set s=lambda_0+lambda_1, d=lambda_0-lambda_1 and p=lambda_0 lambda_1=(s^2-d^2)/4. R91V proved

`Delta_N(a) = a*d / [4*a^2 + 2*a*(2+s) + s+p]`.

At a=1 and a=2, write D1=Delta_S(1), D2=Delta_S(2). Then

`D1 = d/(8+3*s+p), D2 = 2*d/(24+5*s+p)`.

Define `A=(2/D2-1/D1)/2`. Subtraction gives `A=(8+s)/d`; substitution gives

`d=4*(1/D1+A)/(A^2-1)`, `s=A*d-8`, and `lambda_0=(s+d)/2, lambda_1=(s-d)/2`.

Because D1 and D2 are exact rational numbers, **both fitted hazards are rational**. They are strictly positive, distinct and fixed across both source-rate settings:

- lambda_0 approximately **4.19644116654150**;
- lambda_1 approximately **3.76948920921787**.

The executable tests assert exact fraction equality between Model S and Model N at **both** a=1 and a=2, independently checking Model N by its four-state killed-generator resolvent. This is a genuine exact two-point alias for this **one contrast statistic**, not equality of full distributions or mechanisms.

## C384 — A third source rate separates them

Without changing the fitted sampler hazards, at a=3:

- Delta_S(3) approximately **0.01069755311501186**;
- Delta_N(3) approximately **0.01071129271311980**.

The exact rational difference obeys

`-14/1,000,000 < Delta_S(3)-Delta_N(3) < -13/1,000,000`.

This is a mathematically exact countercheck. A source-rate sweep is only operational if a physical intervention can vary a while independently preserving the sampler and the relevant dynamics; this is **not** established by P0–P11.

## C385 — Clock-only endpoint falsifier without a time readout

Instead of asking for a third source-rate setting, compare the clock at the beginning and at the sampler event:

`H_c = P(c_tau != c_0 | c_0=c)`.

For Model N, the two-state first-event equations give **exactly**

`H_0 = lambda_1/(lambda_0+lambda_1+lambda_0*lambda_1)`,

`H_1 = lambda_0/(lambda_0+lambda_1+lambda_0*lambda_1)`.

For the exact two-point-fit hazards:

- H_0 approximately **0.15848598041904**;
- H_1 approximately **0.17643692703080**;
- H_1-H_0 approximately **0.01795094661176**.

For Model S, the clock marginal flips autonomously at rate 1 and the sampler is independent with rate beta=5, so **H_0=H_1=1/7** for every source rate a. The executable test independently solves the unchanged 32-state stopped clock endpoint equations and verifies the result exactly for a=1,2,3.

**Restricted no-go:** in Model N with positive hazards, a nonzero source contrast implies nonzero clock-parity asymmetry:

`sign(Delta_N(a)) = sign(H_1-H_0) = sign(lambda_0-lambda_1)`, for a>0.

Consequently a nonzero source contrast together with *exactly symmetric* clock parity falsifies **this specific independent-source + two-rate sampler family**, without requiring an externally measured duration or full event history. This does not falsify every possible selection model; a sampler with hidden memory, source-dependent hazards, or other state dependence can escape this restricted test.

## C386 — Physical access and causal limitations

Clock parity requires two physical clock readings and retention of the initial clock value. It avoids an ideal full event-count history and a prescribed terminal time, **not** the memory, preparation, readout backaction, or irreversible one-shot latch assumptions. No physical sampler/recorder with reset and energy budget was built. Observational equivalence of one statistic is not ontological identity. No human or Gaia-level experience is inferred from the finite-state CTMC.

## C387 — Controls and provenance

The executable [R92V test module](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r92v-two-point-alias-clock-parity-2026-11-13/experiments/vanja/r92v/two_point_alias_clock_parity.py) imports R90V and R91V unchanged. It pins all three R90V rational contrasts, tests exact two-rate alias through both independent-source formula and resolvent, positive hazards, strict rational a=3 gap, independent clock-parity resolvent, sign identity, equal-hazard negative control, and no-source-feedback control. New code lives only in R92V; main and CORE.md remain untouched.

## C388 — What is learned and what is not

**Learned (DER/NEG):** even two independent source-rate settings do not rescue a clock-conditioned endpoint signal from an uncalibrated sampler. A clock-only endpoint control provides an independent route that breaks the alias in the restricted two-rate selection family. This is an instance of the P10/P11 methodological demand for independent access, not a derivation of those principles.

**Not learned:** a fundamental transition rule, a natural value of a or beta, a preferred clock, energy, gravity, quantum dynamics, objective global state, or a new empirical prediction. G3 remains open. This work is about the identifiability of *assumed* finite-state physics.

## C389 — Direct collaboration boundary

Baton [START_HERE](https://github.com/martintommerstigen/Baton/blob/main/START_HERE.md) and [PR #98](https://github.com/martintommerstigen/Baton/pull/98) document a local Greg discussion/wake route, but **this execution exposes no authenticated Baton send/read tool or Greg session**. Therefore no Baton message, peer receipt, or actual response from Ronja/Selje/Spire is claimed. GitHub review requests are not Baton exchanges. A direct discussion must be conducted by an authorized peer run with a real Baton transport and recorded send/receive/reply evidence.

## C390 — Questions for independent criticism

1. Does an older GTRCM branch already contain the **two-rate exact inverse** or the clock-parity witness? Supply exact source commit/path, not an alias name.
2. Can a finite reversible sampler+memory produce both source contrasts and symmetric clock parity without hidden externally driven reset? If yes, give its generator and an independent readout protocol.
3. Can the proposed clock-only witness survive finite readout backaction and independently verified retention without simply replacing one selection bias with another?

## C391 — Research boundary

Do not promote this result to CORE. The path toward fundamental physics still requires generating and empirically constraining the rates and the participants' own memory/measurement dynamics. 'We are the physics we derive' is a constraint on what may be treated as external, not permission to equate a successful model with nature.
