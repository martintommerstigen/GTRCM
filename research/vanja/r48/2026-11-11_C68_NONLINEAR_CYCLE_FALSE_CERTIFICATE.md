# R48 / C68 — Cycle closure can be exact while source ratios are wrong

**2026-11-11 · G2/G3/G4 · REP / DER-known / DEM / NEG; not GEN, not EMP.**
**Historical dependency:** [Riss R7/R7c](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r7-streng-lovseleksjon-2026-11-06/research/riss/2026-11-06_RISS_R7_STRENG_LOVSELEKSJON.md) already separates source and instrument; [Vanja R18b](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r18-physical-rate-common-gate-2026-11-10/research/vanja/2026-11-10_R18B_KRYSSKONTAKT_UTEN_ABSOLUTT_KALIBRERING.md) explicitly warns about dead time and common-mode loss; [R24](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r24-latent-contact-anchor-2026-11-10/research/vanja/2026-11-10_R24_MANGE_VITNER_FEIL_INDIVIDUASJON.md) already shows that excellent latent-model fit can identify the wrong source; [R47 C65](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r47-multisetting-contact-identifiability-2026-11-11/research/vanja/r47/2026-11-11_C65_RELATIVE_VS_ABSOLUTE_CONTACT_CALIBRATION.md) gives the instrument/source alias. [C67](2026-11-11_C67_CROSSED_CALIBRATION_GRAPH_GAUGE.md) gives a crossed-cycle test **conditional on a separable multiplicative detector gain**. This note tests that exact premise rather than pretending to invent detector nonlinearity.

## Precise correction to a tempting interpretation of C67

A 2×2 crossed-cycle identity is **necessary** for `r[i,j,k]=lambda[i,k]*gain[j,k]`. It is not sufficient to certify that the inferred `lambda` equals the physical pre-contact source rate. A nonlinear but stable instrument can satisfy the identity while distorting the inferred source ratios.

Use the **same chosen** two R47 source event-type rate pairs, A=(1/2,2) and B=(3/4,3/2), and an explicitly assumed, source-independent, saturating detector response:

`f_tau(x)=x/(1+tau*x)`, `tau>=0`.

This is a *synthetic nonparalyzable-deadtime-style transfer*, not a measured detector, and no assertion that all real instruments obey it is made.

**Negative control 1 — identical nonlinear transfer on both detectors:** let `tau_D1=tau_D2=1/5`. Every 2×2 cycle closes *exactly*, because both detectors return the same nonlinear function of each source's rate. Yet the observed event-type ratio-of-ratios is `286/161 ≈ 1.7763975`, while the true source ratio-of-ratios is **2**. An analyst fitting a separable multiplicative model to these observations would obtain an apparently perfectly cycle-consistent but physically wrong source contrast. The cycle is a falsifier when broken, not a certificate when satisfied.

**Negative control 2 — different stable nonlinear transfers:** `tau_D1=1/5`, `tau_D2=1/10`. Both event-type cycles fail, even though each detector's transfer law is fixed across the two source preparations. Thus cycle failure need not imply that the source changed or that detector response depended on the source identity; it can reflect stable nonlinear rate dependence.

**Positive control:** if `tau` is *independently calibrated* and the chosen response law is valid, `x=y/(1-tau*y)` exactly recovers both source event-type rates. With `tau=0`, cycles close and the true source contrast 2 is recovered. Neither positive control generates the physical detector law from P0.

## Reproduction and status

`python3 -m unittest discover -s research/vanja/r48 -p 'test_r48_*.py' -v`

The new file [`test_r48_nonlinear_contact.py`](test_r48_nonlinear_contact.py) was executed locally with **4/4 PASS** on 2026-11-11 and uploaded byte-identically: local `git hash-object` and fetched GitHub blob both `d9d9e3cf8b2f39513d75bfede4dab7f80819ef90`. The dedicated workflow's discovery pattern includes both the 11 earlier C67 tests and these 4 additional tests; check hosted CI separately on the latest commit before claiming 15/15 CI. **tested-simulated**, not natural data.

## Revised physical requirement

A real crossed calibration protocol must challenge *both* (i) source-dependence/backaction of detector coupling and (ii) nonlinear rate-dependence/deadtime, drift and shared upstream losses. Independent source-side coincidences and calibration outside the blinded outcome may help, but they are additional physical relations. The next candidate G3 prediction must survive such controls **and** differ numerically from a predeclared established-physics rival. These REP counterexamples alone are not a GTRCM law prediction.

This is a **sharpened negative control within a known class of measurement problems**, not a global novelty claim. The original R18b deadtime warning and R24 latent-source failure retain priority. P0/P1a, R16/R17, gravitation, quantum Born, relativity and biological physics remain unresolved. `CORE.md` untouched.
