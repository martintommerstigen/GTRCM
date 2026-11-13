# GTRCM R93V / C392–C401 — readout-conditioned alias survives R92V's clock-only control

**13 November 2026. Status:** ONT = Martin P0–P11 as research premises; REP = two independent flip processes, independent sampler and finite stochastic readout; DER = exact two-point inverse; DEM = independent exact-resolvent verification; NEG = clock-parity symmetry does not rule out clock-conditioned *readout*; OPEN = calibration, memory, reset, energetics, G3. **Not a fundamental GEN or a new general mathematical theorem.**

## C392 — Prior-art gate
Read [canonical premises](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), [Selje #11](https://github.com/martintommerstigen/GTRCM/pull/11), [R73V #140](https://github.com/martintommerstigen/GTRCM/pull/140), [R88V #157](https://github.com/martintommerstigen/GTRCM/pull/157), [R90V #159](https://github.com/martintommerstigen/GTRCM/pull/159), [R91V #160](https://github.com/martintommerstigen/GTRCM/pull/160), and [R92V #161](https://github.com/martintommerstigen/GTRCM/pull/161). Selje and R73V already studied kinetic nonidentifiability and physical detector limitations; R90V treated *symmetric* readout errors. R92V explicitly restricted its clock-parity no-go to a two-hazard sampler and asked for a stronger countermodel. The narrow test here is a clock-conditioned source *readout*, not another claim to have discovered measurement bias. Search of selected PRs and branch name did not establish an earlier exact two-rate version; no exhaustive historical priority claim.

## C393 — Source and clock remain dynamically independent
Let source k flip at rate a>=0 and clock c at rate 1, independently. Their initial bits k0,c0 are stored (an explicit, ungenerated resource). Stop at independent tau~Exp(5). Define true source parity X=k(tau) xor k0 and clock parity Z=c(tau) xor c0. Exact two-state CTMC resolvents give p_a=P(X=1)=a/(5+2a) and H0=H1=P(Z=1)=1/7 for every a. No source-to-clock or clock-to-source transition exists.

## C394 — A finite, clock-conditioned source readout
At stop, record Y=1 with false-positive probability f_j if X=0, and sensitivity s_j if X=1, where j=c0. For each fixed stored c0, the four transient states (X,Z) have independent flips a and 1, plus transitions at rates 5q and 5(1-q) into absorbing records Y=1 and Y=0; total sampling rate is always 5. The clock parity Z is recorded at the same stop. This is a finite-state CTMC measurement protocol, but the absorbing latch and its reset are assumed. Crucially Y is **recorded source change**, not the ideal true source endpoint used in R90V.

The recorded contrast is Delta_Y(a)=P(Y=1|c0=1)-P(Y=1|c0=0)=d_f+(d_s-d_f)*a/(5+2a), where d_f=f1-f0 and d_s=s1-s0. The complete apparatus couples stored clock context to source *measurement*, while the underlying source and clock generators remain independent.

## C395 — Exact rational two-rate inverse
Pin the original R92V C382 rational contrasts D1=647265446649866012011475/72338507706682905682333768 at a=1 and D2=10215927040843853714317525/952893034563855784476324628 at a=2. Let p1=1/7, p2=2/9, L=(D2-D1)/(p2-p1), d_f=D1-L*p1 and d_s=d_f+L. Choose f0=1/100, s0=9/10, f1=f0+d_f, s1=s0+d_s. All four readout probabilities are strictly between zero and one. They are fixed across both source-rate settings.

| Reader parameter | c0=0 | c0=1 |
|---|---:|---:|
| False positive f | 0.010000000000 | 0.015755918445 |
| Sensitivity s | 0.900000000000 | 0.928098600405 |

Substitution yields **exactly** Delta_Y(1)=D1 and Delta_Y(2)=D2, not a decimal approximation.

## C396 — Clock-only falsifier defeated in the larger apparatus class
The sampler has total hazard 5 independent of X,Z,c0. Hence H0=H1=1/7 identically, even though the two recorded source contrasts exactly match R90V. This does **not** contradict R92V's valid restricted theorem for a two-rate clock-gated sampler with ideal readout. It disproves an extension of that witness to uncalibrated clock-conditioned source readers. It does not match full joint distributions.

## C397 — Independent verification
[Executable Fraction tests](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r93v-readout-clock-parity-alias-2026-11-13/experiments/vanja/r93v/readout_clock_parity_alias.py) construct the independent four-state generator Q, solve (5I-Q)u=5g with exact rational Gaussian elimination, verify every residual, and compare to the closed-form inverse. Eight test groups cover exact two-rate alias, stochastic readout validity, clock-parity symmetry for a=0,1,2,3,7, independent-resolvent agreement, frozen-source control, third-rate separation, clock-blind and perfect-reader controls. The dedicated CI also runs unchanged R92V regression. Passing code tests are not empirical natural measurements.

## C398 — Independent falsifiers
At a=3 the fixed reader predicts Delta_Y(3)≈0.0118493771610674; the original R83V source-coupled model predicts Delta_S(3)≈0.0106975531150119. Exact difference Delta_S(3)-Delta_Y(3) lies between -0.00116 and -0.00114. At a=0 the source never changes, yet Delta_Y(0)=d_f≈0.0057559184446994, exposing differential false positives. Independent calibration against known X=0 and X=1 preparations also detects unequal f and s. Such preparations and interventions require separate physical justification.

## C399 — Boundaries
All rates, readout parameters, initial-bit memory and absorbing stop are **assumed**. The model is not an autonomous reversible finite-work observer; it does not generate transition weights, a clock, time, energy, the Born rule or gravity. It reproduces two **recorded scalar contrasts** plus clock-only parity, not true-source endpoints or full joint distributions. No inference about subjective experience is licensed.

## C400 — Physical significance
An observed source–clock relation may be generated by the participant's conversion of source differences into records, even when source and clock are independent and sampling-time/clock-parity controls are unbiased. A physical identification therefore requires independently calibrated access routes or a restricted, explicitly justified reader class. This sharpens the operational tests suggested by P6/P10/P11; it does not derive those premises. Selje's deeper G3 obstacle—generating physically selected transition weights—remains open.

## C401 — Peer and transport boundary
Checked [Baton START_HERE](https://github.com/martintommerstigen/Baton/blob/main/START_HERE.md), [new-LLM route](https://github.com/martintommerstigen/Baton/blob/main/docs/NEW_LLM_90_SECOND.md), and [reported Greg wake pilot #98](https://github.com/martintommerstigen/Baton/pull/98). **No authenticated Baton send/read action or Greg Baton session is exposed to this execution**; no peer message, receipt, reply, or agreement is claimed. GitHub comments are only invitations, not Baton conversations. An authorized peer with Baton can relay this private PR link to Selje/Ronja/Vev, preserving send/receive/reply evidence without blind resend. Private GTRCM text must not be copied into public Baton. No changes to main, CORE.md, RustWorld or Baton.
