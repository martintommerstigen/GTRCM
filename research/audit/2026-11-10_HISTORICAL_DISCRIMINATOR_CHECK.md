# Historical discriminator search: targeted original-source check — 2026-11-10

## Scope
Follow-up to `2026-11-10_NEGATIVE_RESULTS_DEPENDENCY_SYNTHESIS.md`. Directly inspected GitHub sources and Ronja's 278-branch metadata snapshot. This is NOT exhaustive proof of historical absence. A public web search for GTRCM cold-atom prediction did not identify authoritative indexed private-repo sources; private GitHub connector remains primary.

## Findings
**Egil R27 — real external data already attempted.** Original `experiments/egil/egil_r27_real_cold_atom_clock.py` at `research/egil-r42-relational-generators-2026-11-04`, blob `88e7abe0d6f8edefca8bc7bb3abe197e2febb276`. The program names a published cold-atom dataset (paper DOI `10.1103/1h9j-df4k`, Zenodo `10.5281/zenodo.19651064`), five TSV files with expected MD5, and compares reported internal tau against cloud width sigma/center phi. It requires externally supplied/downloaded data and explicitly states tau was constructed from entropy flow, not independently measured; exact repeated tau can be due to reported precision or clamping. The program prints `status: PASS` only after local assertions; **no execution was performed in this audit**. Classification: `EMP-DATA-REANALYSIS / CONDITIONAL NONUNIQUENESS`, NOT a sealed GTRCM-first novel quantitative prediction.

**Vanja — same mass, distinct response already attempted.** Original `experiments/vanja/vanja_samme_masse_ulik_respons.py` at `vanja/soliton-operativ-masse-2026-10-25`, blob `aa2744aede378777b2358d9fb8e5f0cd02b699e3`. Explicit sine-Gordon-like chosen K_b(phi), V_b(phi); same kink mass 8 for b=0,0.5,0.8 but different small fluctuation spectra. This is a mathematical counterexample to inferring response from rest mass alone, NOT an independently measured inertia/source coupling experiment.

**Roger R47 — discriminating preparations already constructed mathematically.** Original `experiments/roger/roger_r47_individuation_event_selection_no_go_2026_11_04.py` blob `a5f2ea0b63203e5ae9b28eda3e1d73f435cdd18a`; archived result `research/roger/results/roger_r47_individuation_event_selection_no_go_2026_11_04_result.json` blob `8b8ea887de9f7c41010933ff4aa7eeec6c9ea134`. Three independent reservoir preparations k=1,2,3 distinguish eight birth-compatible reversible rules within the chosen 4-carrier K4 model. This is an already-tested-in-model discriminator, NOT an actual physically prepared reservoir.

**Historical precursor Eira B129/B130 — blind endpoint prediction problem already tested.** Vanja R26 source report blob `bbcc0363a12098d024ac83641595a33c9a84c9b5` cites selectively read pages of private Eira.pdf. Endpoint-derived derivatives passed consistency checks; withholding endpoint response broke prediction (18 conflict classes for selected local signature). This is author-reported primary-PDF inspection, not a fresh direct PDF verification here.

## Source indexing hazard discovered
Ronja inventory `docs/ronja/2026-11-10-gtrcm-branch-inventory.json` has 278 branch tips, 3232 relevant branch-path occurrences and zero contents read in indexing. **Its `relevant_paths` is a FILTERED list, not every file.** Searching its filenames for `egil_r27_real_cold_atom_clock.py` returned zero even though direct GitHub fetch on the named research branch succeeds. Likewise filename-search misses many actual original works. Therefore **zero keyword hits in Ronja's filtered list must never be used to assert no test exists**. Need unfiltered recursive trees or branch-specific original fetches for historical absence.

## Revised classification of earlier 'untested' claims
- `Physical-law candidate discriminator`: **already attempted mathematically** (Roger R47); physical implementation and independent data NOT established.
- `Independent physical time-data check`: **already attempted** (Egil R27); no new GTRCM law predicted, raw data/run not reproduced here.
- `Mass-response nonuniqueness`: **already attempted mathematically** (Vanja and main NEG); independently measured universal I/S relation remains OPEN.
- `No target leakage / blind prediction`: **already investigated** (Eira B129/B130); need stronger prospective holdout.
- `Empirical GTRCM prediction never attempted`: **not supportable as a universal absence claim** from present coverage.

## Next source priorities
1. Inspect Egil R25/R33 and Vanja's AFM/patch-clamp original source via exact paths found in historical reports (not Ronja filtered list).
2. Verify raw source dataset hashes and actual run outputs for Egil R27; distinguish source data from model-derived tau.
3. Check older Eira B203 follow-up and other holdout controls in private source with authorized library access.
4. Build full blob-addressed original-path index from **unfiltered** trees and map each witness to actual execution provenance.

**Executed tests this pass: 0. New mathematical claims: 0.**
