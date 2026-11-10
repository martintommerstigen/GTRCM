# Repeated-question audit pass 4 — mass, clocks, sources and interventions

Date: 2026-11-10. All rows below come from **reading source code bodies** on named branches. They are not newly executed or independently verified. This pass adds eight distinct original programs and extends the earlier question map.

| Cluster | Program / branch | Specific tested distinction | Limit |
|---|---|---|---|
| MASS-1 | Kime R24 `experiments/kime/equal_density_unequal_inertia.py` / `research/riss-r16-operative-holonomy-2026-11-07` | Gaussian profiles share integrated field proxy 1 while translational inertia scales as 1/(2w²); width ratio 16 yields inertia ratio 256 | Scalar field, space, kinetic term imported |
| MASS-1 | Vanja `experiments/vanja/vanja_samme_masse_ulik_respons.py` / `research/vanja-r25-selection-amplification-2026-11-10` | Sine-Gordon kink mass remains 8 for chosen deformations while fluctuation eigenvalues change | Assumed continuum field Lagrangian; finite-box spectral caveat |
| MASS-2 | Eik R78 `experiments/eik/phase_rate_not_mass_without_clock_normalization.py` / `research/eik-full-physics-2026-11-03` | omega tau invariant under common clock rescaling; absolute phase rate not mass before normalization; ratios survive common scaling | Reparameterization theorem, not measured physical mass |
| SOURCE-1 | Eik R71 `experiments/eik/redundant_records_not_independent_sources.py` / Eik full physics | m perfect broadcast copies of same bit retain 1 bit joint information; redundant access ≠ independent source | Classical pointer limit, ideal copies |
| SOURCE-1 | Kime R86 `experiments/kime/source_vs_correlated_instrument_same_records.py` / Riss R16 | Full asynchronous records can agree between dynamic source and correlated sensor-noise model; actual source RESET distinguishes | Assumes CTMC, clocks, correlated ancilla, implementable reset |
| CLOCK-1 | Egil R29 `experiments/egil/egil_r29_clock_ratio_invariants.py` / Egil R42 | dA/dB invariant under smooth common reparametrization, cocycle on overlapping valid charts; frozen-clock singularity | Requires comparable differentiable processes; physical rate ratio not generated |
| SOURCE-2 | Truls `experiments/truls/2026_10_28_embodied_cycle_archive/hidden_contact_law_calibration_no_go.py` / Truls full physics | Two reversible laws yield same full accessible source+meter trace distribution for uniformly sampled hidden baths at contact depths 1..8; fixed prepared contact b1=b2=1 distinguishes | Finite model, selected repertoire and hidden bath assumptions |
| SELECT-2 | Kime R65 `experiments/kime/selector_refinement_no_go.py` / Riss R16 | Uniform probability on fine labels fails arbitrary surjective coarse-graining naturality (3->2 gives 2/3 vs 1/2); extra measure restores consistency | Classical finite-label representation, not universal quantum no-go |

## Explicit repetition relationships
- **MASS-1:** Kime R24 and Vanja are distinct constructions of same broad NEG claim: one mass/proxy does not uniquely determine dynamic response. Also compare `main/NEGATIVE_RESULTS.md` original mass/inertia failure. **Do not** merge the precise observables (integrated proxy, rest mass, linear-response spectrum).
- **SOURCE-1:** Eik R71 and Kime R86 share the issue of *correlated observations ≠ independent causal sources*. Kime strengthens it by constructing observational equivalence and a specific distinguishing reset.
- **CLOCK-1:** Eik R78, Egil R29 and Knut R17 form related calibration/gauge questions. Eik: absolute phase rate changes under clock scaling; Egil: common-clock derivative ratios invariant; Knut: composition does not fix calibrated rate. Related, **not** identical theorems.
- **SOURCE-2:** Truls's prepared-contact discriminator and Kime R86 source reset are different physical interventions breaking different observational equivalences. Their common methodological lesson is not a new physical law.
- **SELECT-2:** Kime R65 adds a *refinement-consistency obstruction* to Eik R5/R28/R30 and the Born conditional refinement discussions. Do not conflate its uniform-label no-go with Eik R58's additivity of pre-given Hilbert weights.

## Verified source blob IDs (GitHub content)
Kime R24 `de3c37e0cb25c21394b0157c98345a1afcafc3a9`; Vanja mass `aa2744aede378777b2358d9fb8e5f0cd02b699e3`; Eik R78 `dcf1a57d86931471ba98b5843f49f1458a90de6e`; Eik R71 `6013a79365d5cfa29a7d5d4e69388806ffee0ea4`; Kime R86 `2cf72e5d2edf8c37d9bc32bf9fc85e63fa65b5e3`; Egil R29 `5f4165d47219028a86d475eb1aae7721ce958cb3`; Truls hidden contact `0c55c3078e41785e11a01aa92431347c0e3d9d43`; Kime R65 `7fd6298a966068b499c9e7c6db344e6a30946e92`.

## Audit boundaries
Eight new source bodies read; no code executed; full branch-tree inventory not run; no global duplicate counts. Desktop Commander monthly quota prevented accessing Greg/Mac; do not claim these were inspected. The prior 278 branch count is a branch-name snapshot, not a count of distinct experiment runs.
