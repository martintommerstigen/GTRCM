# GTRCM R80V / C270–C278 — unlabelled preparation can erase a law contrast

**13 November 2026.** **ONT:** Martin's P0–P11 are premises, not physical laws. **REP:** exactly R79V's selected 16-state source/clock/register/SWAP-reader CTMC, its chosen rates and externally indexed readout; add *only an initial preparation ensemble* with an unobserved label. **DER:** a common preparation mixture can exactly cancel the complete one-time Bernoulli contrast between two different source rates. **DEM:** independent full-generator numerical evaluation and rational interval sign certificate. **NEG:** labelled-protocol discriminability does not imply unlabelled-protocol discriminability. **OPEN:** physical preparation/randomizer/label witness, calibrated multi-time readout, reset, energy and kinetic law generation. No GTRCM-derived natural law or nature data.

## C270. Historical priority and the question not previously answered in this branch chain

Read [canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [negative results](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [Selje's older physical-meter law-selection no-go, PR #11](https://github.com/martintommerstigen/GTRCM/pull/11), [finite-lag witness warning, PR #146](https://github.com/martintommerstigen/GTRCM/pull/146), and [R79V, PR #148](https://github.com/martintommerstigen/GTRCM/pull/148). Selje has priority for general kinetic nonidentifiability, coupled meters, and finite trial resources. R79V already proves a **labelled preparation-specific blind time** near t=4.7583 and computes labelled Chernoff information. This work does not claim any of those as new.

**Different, narrower question:** At a *single fixed time where both separately labelled preparations distinguish the laws*, can the physical ensemble lose that distinction if the preparation label is not available to the reader? This is not a claim of global novelty beyond the searched corpus; the general mechanism is elementary statistical mixture cancellation.

## C271. The unchanged physical-model dynamics and the new ensemble assumption

Use the 16 states (k,c,m,r) in {0,1}^4, with source flip rate a, clock flip rate b and m toggle iff k=1, and reversible SWAP between m and r at rate d when unequal. Prepare k,c uniformly and r=0, as in R79V. The *only new REP* is that m starts at 1 with a **common** probability q, at 0 with probability 1-q, independently of k,c, and the label m0 is unavailable in the final data. q is the same for the two competing laws.

Let p_m^(a)(t) = P_a(r_t=1 | m0=m,r0=0), and define

P_a(q,t) = (1-q)p_0^(a)(t) + q p_1^(a)(t).

This is an ordinary Bernoulli marginal. A physical process producing exactly q, and the loss or nonrecording of its label, are assumed, not generated.

## C272. Exact cancellation theorem for a common unlabelled preparation

For two laws a1,a2 define Delta_m(t)=p_m^(a2)(t)-p_m^(a1)(t). Then

Delta(q,t)=(1-q)Delta_0(t)+q Delta_1(t).

If Delta_0(t)>0>Delta_1(t), the unique common q in (0,1) that cancels the *entire* one-time reader distribution is

q_*(t)=Delta_0(t)/(Delta_0(t)-Delta_1(t)).

Indeed Delta(q_*,t)=0, and because the readout is Bernoulli, equality of P(r=1) means equality of both possible outcome probabilities. **All IID repetitions of this exact unlabelled, one-time protocol then have zero Chernoff information for distinguishing these two laws.** This says nothing about other preparations, readout times, trajectories or observers.

## C273. Verified finite-time instance in R79V's unmodified model

Choose a1=1, a2=2, b=d=1 and t=1. Full 16-state uniformization yields:

| Labelled initial m | p^(1) | p^(2) | Delta |
|---|---:|---:|---:|
| 0 | 0.091372365584 | 0.095429926242 | +0.004057560658 |
| 1 | 0.387632232066 | 0.385207257979 | -0.002424974087 |

**Both labelled preparations are individually informative at this same time.** Yet

q_*(1) = 0.6259219298579449...,

P_1(q_*,1)=P_2(q_*,1)=0.2768079129519721... .

The exact existence of q_* in (0,1) does not rely on float root-finding. The new code independently bounds p_m^(a)(1) with **rational** uniformization: nonnegative terms, exact Fraction stochastic matrices, Taylor upper/lower bounds for exp(-4), and a geometric bound on the omitted Poisson tail. It certifies Delta_0(1)>0 and Delta_1(1)<0, and encloses q_* using rational inequalities. Decimal values are explanatory approximations.

## C274. A local cancellation hierarchy

The R79V exact generator derivatives, now extended to fifth order, give for the same selected rates:

Delta_0(t)=t^4/24 - 7t^5/60 + O(t^6),
Delta_1(t)=-t^4/24 + 2t^5/15 + O(t^6).

Consequently

q_*(t)=1/2+t/10+O(t^2).

A simple 50:50 unlabelled mixture already cancels the entire fourth-order source-rate contrast, but leaves a fifth-order contrast

Delta(1/2,t)=t^5/120+O(t^6).

This is a **conditional property of this graph**, not a universal hierarchy of physical measurement.

## C275. A negative control that recovers discrimination

Keep the *same* mixture q_*(1), but compare at t=3 instead of t=1. The model gives

P_2(q_*(1),3)-P_1(q_*(1),3) = 0.004929201390767... > 0.

Meanwhile q_*(3) is approximately 0.8803237367, not q_*(1). Thus the one-time alias is not equality of the kinetic laws. A two-time protocol could regain discrimination **if** the mixture remains fixed, the time separation is physically witnessed and the readouts can be compared without uncontrolled disturbance. Those conditions are not built here; this is a numerical control, not a physical two-time instrument.

## C276. Independent falsifiers and failure conditions

- A rational certificate with Delta_0(1)<=0 or Delta_1(1)>=0 would invalidate the claimed interior common mixture.
- If a second time with fixed q_* also produced equality in the tested control, the stated recovery would fail.
- q=0, q=1 and q=1/2 at t=1 are not exactly blind; the cancellation is not generic.
- d=0 removes reader transfer altogether.
- The result requires an unobserved preparation label. If m0 is physically retained and paired with each reader outcome, R79V's two positive labelled Chernoff informations apply instead.
- If the preparation distribution changes between laws or trials, identifiability requires a larger nuisance-parameter model; the present exact common-q result is stronger because q is held identical across laws.

## C277. Reproducibility and scope

Run `python -m unittest discover -s experiments/vanja/r80v -p 'unlabelled_preparation_alias.py' -v`. The test imports the unchanged R79V generator and checks the new exact-rational enclosure, cancellation, fifth-order derivatives, two-time recovery, and controls. The dedicated workflow also runs inherited R79V regression and blind-time certification. CI result must be verified separately after committing; a passing code test is not a nature experiment.

## C278. Interpretation against the foundational task

For P1a/P6/P11, an available difference is not merely an abstract difference between generator matrices. A participant needs a physically effective preparation and readout route. In this concrete REP, removing access to the preparation label changes what can be discriminated, even while the source, clock, register and reader generator remain fixed.

This does **not** make observers create reality. It also does not generate the chosen a,b,d, q, external time, physical randomizer, reset or conservation laws from P0. The general source-law underdetermination already belongs to Selje's earlier work. This is a bounded exact addition to the source-to-evidence chain, not a fundamental new law.

**G3 remains OPEN. CORE.md remains empty.** The highest-priority next step is still an independently falsifiable quantitative GTRCM-specific prediction with physically generated contact-law constraints and external natural data, not simply another bit or another modelled observer.
