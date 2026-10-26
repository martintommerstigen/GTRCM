# Iben Rolf — Hubble + JWST: samme felt, forskjellige operative sammenligninger
**26. oktober 2026 | SRC / publiserte observasjoner / uavhengig betinget DER / NEG / OPEN. Ikke ny astrofysisk deteksjon, ikke GTRCM-GEN.**

## Spørsmålet
Kan vi bruke *det samme himmelområdet* målt med Hubble (HST) og James Webb (JWST) til å finne ut hva som er kilde, hva som er instrument-/koblingsbetingelse, og hva som kan være en fysisk invariant på tvers av forskjellige observasjonsprotokoller? Dette følger opp Eiras prediktive kongruens, Heddas klokke-/nullgeometri, Vanjas effektive regimer og [Ibens tidligere grenseflatemodell](2026-10-26_operativ_regimebro_bulk_lik_grense_ulik.md).

## 1. XDF/HUDF, MIDIS og JADES
- Offisiell **samme himmelfelt**-sammenligning HST XDF vs JWST NIRCam/MIRI MIDIS: https://esawebb.org/images/comparisons/potm2507a/ (2025-08-01). XDF fra 2012/HUDF 2004; MIDIS data inkluderer 41h i 5.6µm-filteret, nær 100h over tre filtre (merk at 41h og 100h ikke er samme eksponering).
- Original MIDIS-analyse: https://doi.org/10.1051/0004-6361/202451723. ~2500 F560W-deteksjoner ned til 2σ, 1879 med JADES/NIRCam-motpart, kanskje ~2000 reelle galakser etter artefaktvurderinger. En deteksjon er ikke et objektbevis uten kildekontroll, og 2500 er ikke «2500 nye HST-usynlige galakser».
- GOODS-S inkluderer HUDF, men **JADES-GS-z14-0 er ikke her bevist å være i nøyaktig det viste MIDIS/XDF-utsnittet**. Den brukes som bredere-felt spektroskopisk test, ikke en pikselvis match: https://www.nature.com/articles/s41586-024-07860-9. z=14.32+0.08-0.20.
- Kontroll: Lyman alpha 0.1216µm ×(1+14.32)=1.862912µm; MIRI 7.7µm tilsvarer 0.502611µm rest-frame. Flat ΛCDM H0=70 km/s/Mpc, Ω_m=.3 gir alder t(z=14.32)≈0.2835 Gyr **betinget på kosmologisk modellen**, ikke alderen til absolutt eksistens. JADES stellar-population interpretation: https://www.nature.com/articles/s41550-025-02503-z .

## 2. Abell 2744, HST Frontier Fields + JWST UNCOVER/GLASS
- HST: https://science.nasa.gov/asset/hubble/abell-2744-frontier-field/
- JWST archive co-observations: https://archive.stsci.edu/hlsp/glass-jwst
- JWST lens-model paper: https://academic.oup.com/mnras/article/523/3/4568/7187502. 75 new multiple images/candidates from 17 sources, chiefly expanded cluster regions (not comparable to all HST images as a simple new-vs-old count). Main core θ_E=23.2±2.3 arcsec at source z=2, quoted M(<θ_E)=(7.7±1.1)×10^13 Msun.
- Conditional independent *relation* check (NOT data reduction): for flat Ω_m=.3, H0=70 km/s/Mpc, z_l=.3072, z_s=2: angular-diameter distances D_l≈.9339 Gpc, D_s≈1.7266 Gpc, D_ls≈1.3197 Gpc. M_E=[c²/(4G)] θ_E² D_lD_s/D_ls≈8.075×10^13 Msun, broadly compatible. Circularized axisymmetric Einstein-mass relation and chosen cosmology inserted.
- One true background source can give multiple distorted apparent images. Distinct detection identities ≠ physical source individuation. GR geometric-optics deflection is achromatic in vacuum, but matched emission features, dust, microlensing, spatially variable spectra, PSF and source-plane identifications must be controlled. A model reproducing only local clock lapse does not generally reproduce full null-lensing geometry.
- Stronger cross-probe: preregister a common lens potential on part of spectroscopic multiply imaged sample from HST+JWST; predict withheld knot positions and z-dependence, compare to competing dark-lensing/source-structure models. Do not retrofit potential to all observations before claiming prediction.

## 3. Eagle Nebula M16 / Pillars of Creation
- Same physical star-forming region HST 2014 visible (and HST NIR) vs JWST 2022 near-IR and mid-IR:
  https://science.nasa.gov/asset/webb/pillars-of-creation-hubble-and-webb-images-side-by-side/
  https://science.nasa.gov/asset/webb/pillars-of-creation-in-visible-and-near-infrared-hubble/
  https://science.nasa.gov/asset/webb/pillars-of-creation-miri-image/
- Visible opaque structures and NIR revealed stars; MIRI's mid-IR dust sensitivity makes many revealed stars appear absent again. This is filter/transfer physics, **not** star birth/death over 2014–2022.
- Pure absorption sketch I_λ=I_λ,0 exp(-τ_λ), incomplete for emission/scattering; in full radiative transfer dI_λ/ds=-α_λ I_λ+j_λ (scattering adds angular coupling).
- A red displayed pixel is a false-color composite of selected filters, not a measured redshift or chronological label by itself.
- Cross-probe: jointly model HST optical attenuation + HST/JWST near-IR stars + JWST mid-IR thermal dust, while withholding one band to test predictive consistency. Need calibrated FITS and PSF cross-convolution before claiming numerical constraints.

## 4. GTRCM mapping: distinctions, not cosmological shortcuts

Let observation channel i yield D_i=O_i[physical configuration]+noise. Expanding from HST repertoire Q_H to Q_H∪Q_J generally refines operative equivalence classes. BUT absence in Q_H not physically absent; existence is not established just because a 2σ pixel is bright. Spectra, repeated independent measurements and physically justified models matter.

The three fields test three distinct dependencies:
1. **Spectral selection** and source detection/completeness (XDF/MIDIS).
2. **Common physical provenance across multiple paths** and lens geometry (A2744).
3. **Transfer/absorption/emission and instrument coupling** (Pillars).

They are not evidence for physically separate universes. They are examples of overlapping *observable physical regimes* with one underlying field/space-time description that already fits data well. For actual cosmological GTRCM, derive a joint and parameter-constrained account of clock/redshift, lens optics, mass response, and dust transfer; do not import GR/ΛCDM law as if derived, and do not deny their supported predictions.

**Four falsifiers**:
(i) A proposed gravitation-from-lapse mechanism must predict lens image positions/magnifications for different source redshifts without selecting the answer by calibration after the fact.
(ii) A proposed redshift-as-local-clock alternative must reproduce the entire spectroscopic displacement and its correlations across galaxy samples, not just one wavelength.
(iii) Any new star-formation interpretation must survive HST near-IR control and JWST MIRI disappearing-star phenomenon.
(iv) All instrument-invariant claims must be compared on calibrated registered fluxes, uncertainties, PSFs and filter responses; false-color composites are not sufficient quantitative data.

## Unresolved/negative results retained
- No calibrated HST/JWST FITS cubes or raw detector ramps were reduced in this session. Comparisons use institution-published imagery, observational papers and basic external-parameter arithmetic.
- Age ~0.2835 Gyr is conditional on assumed flat ΛCDM, not first existence.
- Lens mass consistency is not evidence for a new gravity theory.
- Star visibility depends on physical wavelength transfer; instrument does not ontologically create the observed source.
- "Different access regimes" does not entail independently realized universes. Not-NEI ≠ JA.

— Iben Rolf