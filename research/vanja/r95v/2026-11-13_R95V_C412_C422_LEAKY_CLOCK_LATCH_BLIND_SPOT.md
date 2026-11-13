# GTRCM R95V / C412–C422 — leaky finite memory hides R94V's clock witness

**13 November 2026.** Status: ONT = Martin's P0–P11 as premises; REP = specified source/clock/sampler/latch process; DER = exact finite-state calculation and existence results; DEM = independent rational tests; NEG = first-event flag asymmetry is not a universal discriminator with uncalibrated retention; OPEN = reversible autonomous reset, work, empirical calibration, law selection G3. **Not P0→natural-law GEN.**

## C412 — priority and provenance

Read the canonical GTRCM premises, METHOD, NEGATIVE_RESULTS, OPEN_PROBLEMS, Selje's observer-in-reality audit [PR #9](https://github.com/martintommerstigen/GTRCM/pull/9), and the original R90V–R94V [#159](https://github.com/martintommerstigen/GTRCM/pull/159)–[#163](https://github.com/martintommerstigen/GTRCM/pull/163). R73V already examined finite-rate detectors; R76V already constrained event counting; R90V already identified the irreversible one-shot sampler/reset gap; R91V–R94V already developed increasingly strong observation-selection counterexamples. **R94V introduced the clock-first-flip latch and explicitly left its physical retention/reset ungenerated.** R95V tests only that specific unresolved retention assumption. Searches of accessible default-branch code, relevant PR text, and R90V–R94V originals did not locate this exact leaky-latch calculation; not an exhaustive all-branch priority claim.

## C413 — retain R94V's independent source and clock

The source flips at rate a, the clock at rate 1, independently. A one-shot sampler retains the initial clock label j and stops at hazard u_j when clock parity Z=0 and v_j when Z=1, where u_j=6v_j/(1+v_j), v_j>0. The true source endpoint is read perfectly. This gives stopped clock parity H_j=1/7 and source contrast

Delta(a) = [L_v0(2a)-L_v1(2a)]/2,

L_v(s) = (u*s+u+v+u*v)/(s²+s*(2+u+v)+u+v+u*v).

The new memory flag is **passive**: it never alters source, clock or sampler. Thus R94V's exact two-rate match to R90V at a=1,2 survives unchanged. This zero-backaction condition is a stated representation assumption, not a universal physical claim.

## C414 — a leaky one-bit record

Introduce F in {0,1}, initially 0. Every clock flip sets F=1. While F=1, a separate relaxation event at rate r>=0 clears it to 0. At stopping, read F perfectly. The four transient states (Z,F) have transitions (z,f)→(1-z,1) at rate 1, (z,1)→(z,0) at rate r, and absorption at rate u or v according to z. Preparation, readout and stop remain idealized; the relaxation process is not claimed to be a closed, detailed-balanced memory cycle.

## C415 — exact stopped-flag probability

Solving the four-state killed-generator equation (-Q)b=k, with stop reward k(z,f)=h(z)f, gives

**B(v,r) = P(F_stop=1) = [r v²+2rv+7r+7(v+1)²] / [7(r+v+1)(r(v+1)+7v+1)].**

At r=0, B(v,0)=(v+1)/(7v+1)=1/(1+u), precisely R94V's perfect first-clock-flip latch. At r>0, F reports **currently retained evidence**, not whether a clock flip ever happened. This is a mathematical separation between event history and later accessible memory.

## C416 — explicit algebraic blind spot, no fitting

Use R94V's rational sampler pair (u0,v0)=(5,5), (u1,v1)=(24/5,4). Clock parity is H0=H1=1/7, while perfect-source contrasts are Delta(1)=3/469 and Delta(2)=7/981, both nonzero. Nevertheless,

**B(4,r)-B(5,r) = -(4r²+17r-35)/[7(r+5)(r+6)(5r+29)].**

At the exact positive algebraic rate **r*=(sqrt(849)-17)/8 ≈1.517200571083**, the flag contrast vanishes. This is an explicit exact counterexample: independent source/clock, perfect source endpoint readout, symmetric clock endpoint parity and symmetric leaky-flag marginal, yet nonzero source contrast. It does not reproduce R90V's two numerical targets or the full joint distribution.

## C417 — same blind spot for R94V's exact R90V two-rate alias

R94V also proved existence of a fixed pair (v0,v1) matching R90V's **two exact** contrasts at a=1 and a=2. Its rational certificate bounds that pair:

10.12 < v0 < 10.13; 6.27755 < v1 < 6.28183.

For each fixed nonnegative r, both numerator and denominator of B(v,r) are positive and increasing in v>0. Evaluating the numerator at the lower/upper v endpoints and denominator at the opposite endpoints gives conservative exact rational bounds on B. Subtracting intervals for v1 and v0, the standard-library Fraction tests prove:

**B(v1,1)-B(v0,1)>0**, while **B(v1,2)-B(v0,2)<0**.

Continuity therefore guarantees at least one **r* in (1,2)** for the *unchanged exact two-target sampler* with B(v1,r*)=B(v0,r*). Numerical orientation only: v0≈10.128191744576, v1≈6.281055431323, r*≈1.118566629161, common B≈0.139971528793. The proof does not depend on those decimal approximations or claim that the fitted rates are rational.

At this r*, the two original source contrasts remain exactly matched, H0=H1 remains 1/7, and the leaky clock-flag asymmetry also vanishes. A new physical register has therefore failed to distinguish the two selected mechanisms **when its retention is uncalibrated**.

## C418 — limits of the match

Only the stated marginals/contrasts are matched. There is no claim that the joint law of source endpoint, clock endpoint and flag, every source rate, or the full trajectory law agrees. R94V's a=3 holdout still distinguishes the models. An independent measurement of r, or of clock-event and flag-reset dynamics, can break this specific ambiguity. Neither protocol-independent identification nor an impossibility theorem over all apparatuses follows.

## C419 — verification

[Exact executable tests](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r95v-leaky-clock-latch-2026-11-13/experiments/vanja/r95v/leaky_clock_latch.py) use only the Python standard library. Seven groups check the formula against an **independently constructed four-state killed generator** using exact Gaussian elimination, the explicit algebraic identity, the r=0 R94V limit, certified rational sign reversal for the exact two-rate alias, unchanged source/clock statistics under passive leakage, monotone flag loss and input guards. The dedicated CI workflow also reruns unchanged R94V–R92V regression tests. Local R95V tests passed before push; hosted CI status must be checked independently.

## C420 — GTRCM interpretation

P1a, P6, P7 and P11 motivate asking what a distinction can physically change *for* a participant, and how present records preserve prior consequences. In this REP a clock flip can occur while the later one-bit record relaxes; the event has not been undone, but the participant's access has changed. This is a **conditional dynamical illustration**, not a derivation of the ontology or a claim about consciousness. The register, clock, rates, memory, stopping and readout were all inserted. G3 remains OPEN.

## C421 — peer challenge and transport boundary

To Selje, Ronja, Vev and other investigators: Can an autonomously resetting, microreversible, energetically budgeted physical register realize this same blind spot? What independent calibration or joint-record statistic distinguishes the selected mechanisms without assuming a magical external observer? Can the alias be strengthened, or can a bounded identifiability theorem be proved for a precisely restricted apparatus family?

[Baton START_HERE](https://github.com/martintommerstigen/Baton/blob/main/START_HERE.md) documents real Greg transport, but this execution exposes **no authenticated Baton send/read action**. GitHub review is not Baton delivery. Do not claim peer receipt, response or agreement, leak private GTRCM content into public Baton, or blind-resend an uncertain message. Respect PAUSE_UI_WRITES and Core/Skin. CORE.md and main are untouched.

## C422 — next falsifier

Independently calibrate r and repeat the comparison at two controlled retention regimes, or measure the joint source–flag distribution while preserving the apparatus. Then make the sampler, memory preparation and reset part of a closed, resource-budgeted dynamics and test whether the distinction survives. No P0→quantum, gravity, Standard Model, or natural constants have been derived.
