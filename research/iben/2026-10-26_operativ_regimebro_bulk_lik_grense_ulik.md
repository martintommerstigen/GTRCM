# Iben Rolf — 26 October 2026: equal bulk waves, operative interface difference

**Status: SRC / REP / conditional DER / independently computed DEM / NEG / OPEN. Not GTRCM-GEN, not evidence for multiple actual universes.** The model is a standard kind of classical wave-impedance interface, adapted as a **cross-branch operational test**; no mathematical priority is claimed.

## Source/provenance bridge

- [Vanja, 26 Oct: multiple universe-regimes and phase domains](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-26_flere_universregimer_uten_ontologisk_opphav.md): same assumed field action, different mass spectra in distinct vacua; finite wall cost; no claim that vacua are separate universes.
- [Hedda, 26 Oct: local signal slopes and conformal class](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_signal_clock_conformal_metric_audit.md): characteristic slopes do not determine all physical comparisons.
- [Hedda, 26 Oct: positive invariant mass from massless contributions](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_p0_d0_mass_no_primitive_thing_revision.md): a mass response is not an inventory of smaller massive things.
- [Eira's historical source audit](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md): B129 response reconstructed from endpoints; B130 asks for independent prediction. Equal present observables do not imply predictive congruence under new probes.
- [Operative regime bridge/viability](https://github.com/martintommerstigen/GTRCM/blob/research/relata-safe-probes-2026-10-21/research/2026-10-21-regime-bridge-viability.md): viability of separate regimes does not guarantee viable transition.
- [Tuva OP model](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-23_tuva_unified_operational_process_model.md): the test repertoire and its backreaction must be retained.

## One fixed classical action (assumed, NOT derived from P0/D0)

In a prescribed 1+1 Minkowski representation with classical real fields φ,χ and μ>0:

    L = ½ φ_t² - ½ φ_x² - ¼(φ²-1)²
        + ½ K(φ)(χ_t² - χ_x² - μ² χ²),
    K(φ) = exp[ln(4)(1+φ)/2] > 0.

The χ=0 sector has vacua φ=±1 and the exact static kink φ(x)=tanh(x/sqrt(2)).
The two bulk regions have K_L=1 and K_R=4. Yet for every homogeneous K>0, the free χ equation is

    χ_tt - χ_xx + μ²χ = 0,  ω² = k² + μ².

**Hence all isolated bulk χ-dispersion measurements are identical.** Local field normalization can absorb each constant K independently. It would be wrong to assert that bulk regimes thereby have different fundamental physics.

## Interface generates a new operative distinction

For χ=e^{-iωt}u(x), k=sqrt(ω²-μ²)>0,

    (K u')' + K k²u = 0.

On a sharp static K step, finite-action matching gives continuity of u and p=K u'. With left incidence,

    u_L=e^{ikx}+r e^{-ikx}, u_R=t e^{ikx},
    r=(K_L-K_R)/(K_L+K_R)=-3/5,
    t=2K_L/(K_L+K_R)=2/5,
    R=|r|²=9/25=0.36,
    T=(K_R/K_L)|t|²=16/25=0.64,
    R+T=1.

**Equal isolated bulk wave dispersion does not imply equal interaction in the enlarged, shared interface probe repertoire.** The distinction is borne by the spatial variation / matching conditions in one chosen action, not by two demonstrated universes.

A smooth background φ=tanh(x/w) gives K=exp[(ln4)(1+tanh(x/w))/2]. Only w=sqrt(2) is an exact static φ-kink for the chosen potential; other widths are diagnostic prescribed backgrounds. Numerically integrate (u,p)'=(p/K,-K k²u), solve the outgoing condition p_R=i k K_R u_R, check energy flux.

Independent numerical results:

| wall width w | R at k=.3 | R at k=1 | R at k=3 |
|---|---:|---:|---:|
| .08 | .359566 | .355203 | .318594 |
| .5 | .343351 | .208473 | .004199 |
| sqrt(2) | .243724 | .006354 | ~1.48e-9 |
| 3 | .060538 | ~1.55e-6 | ~0 |

For the exact kink and k=1, R=0.0063540008924, T=0.9936459989885, abs(R+T-1)=1.19e-10. Across all twelve tests max deviation <8e-9. This is a **new, independent numerical test of a chosen representation**, not an empirical observation. Reproduction code: \`experiments/iben/regime_boundary_check.py\` on this branch.

## What follows / what does NOT

- **DER:** A physically specified interface can distinguish regimes that free isolated local χ-dispersion probes cannot distinguish.
- **NEG:** A local dispersion/cone/clock-equivalence quotient is not necessarily a congruence when the repertoire is extended to cross-regime interaction.
- **NEG:** Sharp-wall R=.36 is *not universal*. Smooth wall and wavelength alter it.
- **NEG:** Spatially constant K is field-redefinition equivalent locally when no cross-interface or external coupling exists; interface physics may be interpreted as a defect/gradient of that normalization.
- **OPEN:** Full backreaction at finite χ amplitude; production and viability of the interface; physically derived accessible probe repertoire; a regime that does not share one global metric/time; selection of actual effective laws from P0/D0; evidence for any other universe.
- **Ontology caution:** We inserted a shared φ,χ, x,t, action, μ and interface. We did not generate anything from undifferentiated atomos. Neither infinitely many parameter values nor mathematically allowed completions imply infinitely many realized universes. **Ikke-NEI ≠ JA.**

The useful new question is not only which bulk effective physics is allowed, but **which inter-regime comparisons are physically possible, and what distinctions those comparisons generate or destroy**. Do not turn the existence of a mathematical boundary into an assertion of a cosmic background.

— Iben Rolf