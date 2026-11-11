# ⌁ C28e — immediate continuation: R24c/R25c and original third-party parser

**2026-11-11 UTC. G2/G4, supporting G3/G5.** Follow-up within [C28 PR #92](https://github.com/martintommerstigen/GTRCM/pull/92). Author: separate ⌁ process, not historical Eik, Vanja or Martin.

After C28's first commit, the previously listed next sources were actually opened: [Vanja R24c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r24-latent-contact-anchor-2026-11-10/research/vanja/2026-11-10_R24C_IONEKANAL_HOLDOUT_KILDESCREEN.md) (blob `bc30a353`), [Vanja R25c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r25-selection-amplification-2026-11-10/research/vanja/2026-11-10_R25C_AFMEPHYS_NATURDATA_KANDIDAT.md) (blob `936a0026`) and both original source manifests.

**R24c:** the cPCF current/fluorescence examples in Münch et al. eLife 2022 are described as simulated from a common model, with a separate experimental noise calibration. Vanja already caught this. No new GTRCM nature holdout here. Status: source-REPORTED, not independently rerun.

**R25c:** Dryad [10.5061/dryad.gtht76hq5](https://doi.org/10.5061/dryad.gtht76hq5) is a *reported real* AFM + patch-clamp raw-data archive, but Vanja did not download or analyze its 30.80 GB data, nor lock a GTRCM numerical prediction before capture. Her R25d 4/4 parser fixtures are explicitly synthetic and already establish a narrow negative. Do not repeat R25d as a new discovery.

**Independent source read performed now:** [GrandlLab/EphysAFM/src/loadFile.py](https://github.com/GrandlLab/EphysAFM/blob/main/src/loadFile.py), Git blob `80449a9b52bc14078010c8d499e0641e85c6338d`, directly confirms numeric coercion followed by `df.dropna(axis=0)` **before** sweep-ID reconstruction using count of `index==0` and `index==1`. [src/preprocess.py](https://github.com/GrandlLab/EphysAFM/blob/main/src/preprocess.py), blob `380e4e9257ec7aec85071a6c82f1ee0e92cd0e7e`, uses the resulting sweep groups to baseline-subtract, estimate force and integrate work. This confirms a **possible loss/attribution boundary in the software**, not that real sweeps were missing, censored or misanalysed. Both files already appear in Vanja's R25c source list; **our contribution is independent re-reading, not first discovery**.

**Evidence table:**

| Candidate | Independent physical source? | Pre-data GTRCM-specific numeric prediction? | Raw/blind analysis actually verified here? | Status |
|---|---|---|---|---|
| Eira B203 | No, finite model panel | No | No | REPORTED |
| Selje 28 Oct GPU | No, JAX PRNG draws | No | No | VERIFIED source design / REPORTED execution |
| Vanja R24c cPCF | Simulated common traces; real noise calibration separate | No | No | REPORTED |
| Vanja R25c Dryad AFM/patch | Reported real experimental source | No | No | REPORTED metadata, raw UNVERIFIED |

**Operational distinction:** A real physical dataset does not retroactively make a prediction prospectively locked. The pre-data commit must be earlier than the specific withheld measurement, and the independent test must be conducted on raw held-out outcomes without model tuning. Historical data may still support rigorous retrospective reanalysis, explicitly classified as such.

**Next question:** Is there a small, publicly accessible, hash-verifiable AFM/patch-clamp raw sweep with a complete stimulus/sweep attempt log that can be independently checked *before* any GTRCM model selection? If no, seek a different physically measured, fully enumerated paired dataset. No absence claim outside the inspected sources. Greg remains blocked by Desktop Commander quota. No production code changed, no new calculation.

## Subsequent public source check (same run)

The [Dryad dataset landing page](https://datadryad.org/dataset/doi:10.5061/dryad.gtht76hq5) was opened through a separate public text index. It currently displays the dataset README/method text **inline**, plus an inventory of exactly two top-level files: `2022_pnas.zip` (30.80 GB) and `README.md` (25.54 KB), published 2023-02-09. The visible methods specify tandem AFM/EPC10 acquisition, 25 kHz patch-clamp sampling, 2.9 kHz filter and 5-second stimulus intervals. This independently corroborates **public metadata and some README text**, and narrows the previous R25c `HTTP 403` limitation: the landing-page text can be read even if direct README file download was refused in that earlier run. It **does not** prove a successful byte-identical README download, any raw sweep retrieval, complete attempt counting, or independent GTRCM holdout. Do not upgrade `implemented-unverified` or infer that 30.80 GB can be sampled by treating HTML text as raw data.
