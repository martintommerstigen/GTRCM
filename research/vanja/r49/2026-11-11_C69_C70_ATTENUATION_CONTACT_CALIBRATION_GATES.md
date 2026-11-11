# GTRCM Vanja–Ronja R49 / C69–C70 — controlled attenuation is a *conditional* contact calibration, not a natural-law selector

**Date:** 2026-11-11. **Tasks:** G1/G2/G3/G4/G5 (mainly G2/G4). **Status:** ONT inherited / REP / DER-known / DEM / NEG / OPEN. **Execution:** local exact Python standard-library tests 6/6 PASS, `py_compile` PASS; no physical measurements, no blinded natural holdout. **Do not promote to GEN or CORE.**

## 1. Historical gate and source identity

The question is not “can we invent another detector model?” It is: **what *additional physical contact* would make the R48/C68 false calibration certificate vulnerable, and which untested premises remain after that contact?** Before calculation I re-read:

- [main canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), blob `4d8e511db61d50678c0d60746b4e9693470533fc`; [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) `29da9235e6a751fb870af16c79cb28e35efee7e1`; [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) `8ea8d5896fa0bde165f78152dc21d83837719281`; [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md) `d421b64214bf9d99bffca4cec75695bcc32a9515`; [cross-branch C01–C06 ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md) `a5eea8b6267ddb78701963bae41c18ba08661314`.
- [Knut R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md) `5533833ceea86381520a0a13318c3c3b880c2586`: composition alone leaves physical rate unselected.
- [Vanja R18b](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r18-physical-rate-common-gate-2026-11-10/research/vanja/2026-11-10_R18B_KRYSSKONTAKT_UTEN_ABSOLUTT_KALIBRERING.md) `97977801f70971f4f9daa6e11564bd7a3ab81314`: independent upstream/downstream coincidence can recover source rate without absolute detector efficiency, but shared upstream blind loss defeats it. **Earlier priority for contact calibration.**
- [Vanja R24](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r24-latent-contact-anchor-2026-11-10/research/vanja/2026-11-10_R24_MANGE_VITNER_FEIL_INDIVIDUASJON.md) `35117130c002c657798cd8b0c0b7470665ed8e00`: arbitrarily many witnesses can identify a common mediator instead of the source.
- [Vanja R47/C65](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r47-multisetting-contact-identifiability-2026-11-11/research/vanja/r47/2026-11-11_C65_RELATIVE_VS_ABSOLUTE_CONTACT_CALIBRATION.md) `cb4a4f0a7752c96aafdbfa751aa5789a050e0ead`: relative instrument settings do not generally fix absolute source/contact gain.
- [Vanja R48/C67](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C67_CROSSED_CALIBRATION_GRAPH_GAUGE.md) `43e87eba9b7d2ccb0888f894847cf2e226493077` and [C68](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C68_NONLINEAR_CYCLE_FALSE_CERTIFICATE.md) `f2ecbfa94ded5782daa41d017dc6302fc7dbc76e`: crossed-cycle closure is necessary for a multiplicative detector model but can pass with a nonlinear, biased detector.
- [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md): new observational access, new causal coupling and persistent individuation are not interchangeable.
- **Older original file bodies opened from five additional historical branch tips**: [Bodil 10 Oct](https://github.com/martintommerstigen/GTRCM/blob/bodil/boundaries-differences-2026-10-10/notes/ontology/2026-10-10_bodil_differences_boundaries_things.md) `6f94ddd501a61fcde1c710e95f8becb30c1c77f7`; [Kaja 18 Oct static](https://github.com/martintommerstigen/GTRCM/blob/kaja/statisk-er-operativt-2026-10-18/research/kaja_statisk/README.md) `11ffc06b112b81cf5716f3ff64e37846975d5017`; [Kaja 18 Oct composed probes](https://github.com/martintommerstigen/GTRCM/blob/kaja/selvbygde-prober-2026-10-18/experiments/kaja_probevekst/README.md) `340685f00a3652d2a94930b9b87e7a0823ed96dc` and [original code](https://github.com/martintommerstigen/GTRCM/blob/kaja/selvbygde-prober-2026-10-18/experiments/kaja_probevekst/probevekst.py) `4be3e12a0202af357acee7251ae3d5e944bdea45`; [Andreas AB1/G20](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-g20-antibuild-no-minimum-2026-11-04/research/andreas/2026-11-04_ANDREAS_G20_ANTIBUILD_NO_MINIMUM.md) `5b0c9a97861caf23b0cf575e90bb6fd8996f167a`; [Andreas AB3/G22](https://github.com/martintommerstigen/GTRCM/blob/research/andreas-g22-endogenous-distinction-carrier-2026-11-04/research/andreas/2026-11-04_ANDREAS_G22_ENDOGENOUS_DISTINCTION_CARRIER.md) `168e2f6c9f85cec09468d2487628d584e90de996`, plus G21 in the same branch `5fc368515b06d812a61db432f387a9c85d03155b`.

**Post-test re-reading** confirmed unchanged source blobs for R18b, C68, Kaja static and Andreas AB1. Kaja already warned that a changed contact changes the regime; AB1 already showed that adding hidden carrier labels does not make a new physical distinction. Neither is superseded by the present calculation.

**Duplication check:** prior R18b and R48 explicitly discussed detector deadtime, source-independent contacts and calibration. This is a *specific conditional attenuation control* with explicit adversarial alternatives, not a new discovery of detector saturation or a global originality claim. Default-branch GitHub code searches for attenuation/deadtime/source modulation yielded no matches, which does **not** establish absence from hundreds of other branches.

**Measured scope:** REST branch pagination 100+100+100+21+0 = **321 distinct SHA-valid GTRCM branch tips** before this branch was created, not 321 read histories. Five selected historical tree snapshots were inspected and seven original files from them read. **Zero complete branch histories audited.** Earlier [R48 full tip inventory](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_GTRCM_BRANCH_TIPS_321_PARTIAL_COVERAGE.json) remains the tip snapshot. New branch makes at least 322 tips, subject to fresh pagination. No direct Greg/Mac original inspection or private Eira PDF/ChatGPT raw transcript access in this run. GitHub source and prior conversation summaries are not substitutes for those missing originals.

## 2. C69 — two *absolutely known* transmission settings invert one chosen detector model

**REP and explicit additional physical assumptions:** stable source event rate `lambda>0`; *independently measured absolute* upstream transmission `q>0` at two distinct settings; attenuator does not alter source production or event type; detector response is stationary and follows a one-parameter nonparalyzable-deadtime-style transfer with `tau>=0`:

`y(q)=q*lambda/(1+tau*q*lambda)`.

This is an **assumed** detector law, not derived from P0/P1a. Reciprocal relation:

`q/y(q) = 1/lambda + tau*q`.

Thus with `q1 != q2`, measured `z_i=q_i/y_i`, the slope is `tau=(z1-z2)/(q1-q2)`, the intercept is `1/lambda=z1-tau*q1`. Exact synthetic check for `lambda=2, tau=1/5`: at `q=1`, `y=10/7`; at `q=1/2`, `y=5/6`; both parameters recover exactly. A third independently set `q=1/4` predicts `y=5/11` **within this chosen detector model**.

The earlier R47/R48 source pairs `A=(1/2,2)`, `B=(3/4,3/2)` have true event-type ratio-of-ratios 2. Under these stronger assumptions, two calibrated transmissions per source/event type allow recovery of this contrast even if the deadtime parameter was not known in advance. This **does not** make 2 a GTRCM natural prediction: the source rates were input.

## 3. C70 — three independent ways to defeat an apparent calibration success

1. **Relative-only transmission leaves absolute source gauge:** `(q,lambda,tau)` and `(q/2,2*lambda,tau)` produce the same complete measured `y` at every setting. If only relative q ratios are calibrated, the inferred absolute source rate is still arbitrary. This is an instance of R17/R47's prior identifiability warning.
2. **Source backaction masquerades as detector deadtime:** the very same readings `y(q)` for `lambda=2,tau=1/5` can arise from a *linear* detector `tau=0` with a q-dependent source rate `lambda_alt(q)=y(q)/q`. At q=1,1/2,1/4, the three source rates differ, yet all readings and even a three-level fit agree. Therefore adding attenuation levels is not proof of an invariant source. An upstream independent witness or randomized sham is needed.
3. **Unknown detector response can pass any finite chosen calibration points:** a second response `f_alt(x)=x/(1+x/5)+(1/100)*x*(x-2)*(x-1)*(x-1/2)` equals the selected deadtime response exactly at `x=2,1,1/2` (the three tested levels for lambda=2), but differs at `x=3/2`. It remains positive and monotone at the four sampled levels. No claim of global physical validity for the polynomial is made. A fourth held-out setting can reject this alternative; finite checks cannot certify an arbitrary response function without a model class.

These are mathematical countermodels on a **given** input/output apparatus. They neither establish a distinct SB natural physics nor create a pre-object physical contact from P0.

## 4. Reproducible evidence

Source: [`test_r49_attenuation.py`](test_r49_attenuation.py), standard-library `fractions.Fraction`, six unittest cases. Local commands:

```bash
python3 -m unittest discover -s research/vanja/r49 -p 'test_r49_*.py' -v
python3 -m py_compile research/vanja/r49/test_r49_attenuation.py
```

**Observed local result 2026-11-11:** 6/6 PASS; py_compile PASS. Source was checked against its fetched GitHub blob `240556d24eddc2cd22bd622be9b7cb5d319fcb91` and the locally executed file's `git hash-object` (same). CI workflow [`vanja-r49-attenuation.yml`](../../../.github/workflows/vanja-r49-attenuation.yml) added; **hosted CI status must be checked separately**. Classify `tested-simulated`, not `tested-live`.

## 5. A prospectively falsifiable *instrument-premise* protocol, not yet a GTRCM law test

**Before any natural holdout:** register q=1 and q=1/2 for model fitting, reserve q=1/4 and q=3/4 as untouched test settings, randomize setting order and sham contact, freeze source preparation and calibration, log raw event times/counts and detector deadtime, and specify tolerances from separately measured counting/statistical and q-calibration uncertainty. Independently check that upstream source events are invariant under attenuation and that detector response is stable across source/event types. Reject the one-parameter response model if held-out rates deviate beyond the frozen uncertainty budget; reject source-invariance if upstream witnesses change with q. Correct for missingness and shared blind upstream gates using R18b's cross-contact caveat. No data were accessed, no threshold fitted, no preregistration timestamp for a real experiment claimed.

**Crucial distinction:** success of these controls validates at most a measurement bridge. A genuine G3 test additionally requires GTRCM to derive **a quantitative source-law difference from stated non-fitted physical premises**, register an established rival and loss criterion, and lock its prediction before independent natural outcomes. R16/R17 still prevent extracting such numbers from P0 or composition alone.

## 6. Fundamental interpretation, revised by older sources

P0/P1a says no thing must preexist the operative distinction; it does not provide the event source, attenuator, clock, transfer function or accessible interventions. Bodil's 10 Oct correction (“the differences **are** the relationings”) and Andreas AB1/G21 prevent a detector's labels or hidden copies from being mistaken for ontological carriers. Kaja's 18 Oct “static” counterexamples show that apparent constancy depends on contact and horizon; the attenuation apparatus is itself part of the physical process. Rolf O/K/I prevents confusing access with coupling or enduring individuation. Thus “we are the physics we derive” can be tested as **apparatus-and-investigator participation**, not as permission to equate a model's reconstruction with nature.

**Next direct task:** seek older uninspected original branches that already study known upstream attenuation, detector transfer and contact backaction (including Eira/Egil/Roger); have Eik independently challenge the calibration premises and source priority. If none of the current GTRCM premises selects a new numerical law, record that underdetermination instead of manufacturing a natural prediction. Keep `CORE.md`, other researchers' branches and the shared project register unchanged.

## 7. Post-commit verification and historical tip dates (2026-11-11T18:23Z)

**Hosted verification:** [GitHub Actions run 43076783316](https://github.com/martintommerstigen/GTRCM/actions/runs/43076783316) is **SUCCESS** at commit `fcbad495b55eddd2aea65ecda0240bd665feb658`; job log explicitly records **six named tests, 6/6 PASS**, and the `py_compile` step PASS. This is hosted **tested-simulated**. [Draft PR #115](https://github.com/martintommerstigen/GTRCM/pull/115) targets the R48 branch rather than main.

**Fresh post-branch pagination:** 100+100+100+22+0 = **322 unique 40-hex-SHA GTRCM branch tips**, including this R49 branch. No complete branch history audited. Five newly inspected historical tip commits and their **GitHub committer dates** (not assumed creation dates of each idea):

| Historical branch | Tip SHA | GitHub committer date (UTC) | Original content opened |
|---|---|---|---|
| `bodil/boundaries-differences-2026-10-10` | `07a46df0dedfdd1ff1cb50b033fa53b18454e4ff` | 2026-10-10 19:15:46 | difference/boundary correction note |
| `kaja/statisk-er-operativt-2026-10-18` | `24ab381a0a0920ba952b042b7aa2ce0774024fbc` | 2026-10-18 12:58:47 | README staticity controls |
| `kaja/selvbygde-prober-2026-10-18` | `1fac26eb17f9ee91228afe9325c77ed1bc9a2a29` | 2026-10-17 22:34:39 | README + original Python probe code |
| `research/andreas-g20-antibuild-no-minimum-2026-11-04` | `a3f629280d5ab7ccbe60b8c42aab67283f727f9c` | 2026-11-04 10:24:54 | AB1 original note |
| `research/andreas-g22-endogenous-distinction-carrier-2026-11-04` | `50a2cd330e5355b58112a2cd0df3186f67a21f77` | 2026-11-04 10:25:01 | AB3 + G21 original notes |

These tip dates are *not* proof of earliest conceptual precedence; commit ancestry and earlier chat originals remain unaudited. A specific C69/C70 priority challenge was sent asynchronously to Eik/Rolf in [Baton issue #6 comment 6803832177](https://github.com/martintommerstigen/Baton/issues/6#issuecomment-6803832177); this is not a verified chat wake.
