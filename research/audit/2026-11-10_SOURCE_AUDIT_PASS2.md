# Source audit pass 2 — branch overlaps, Born, physical-data correction (2026-11-10)

## Coverage actually obtained
- GitHub branch-name pagination returned **278 branch names** in this pass (time-sensitive count).
- Compared 13 selected branches against main; 12 comparisons returned data and one failed: `kaja/gtrcm-proof-roadmap-2026-10-19` has no common ancestor with main. The compare results are **changed-file lists, not full branch trees** and are not exhaustive when APIs cap file lists.
- Representative changed-file counts: Egil R42 174 files / 113 .py; Eik full physics 156 / 124; Riss R16 200 / 129; Andreas G20 109 / 72; Truls full audit 141 / 65; Vanja R25 80 / 32. **Do not sum as unique experiments**: many inherited files overlap across branches.
- Read six further original code files below, plus earlier Eik R5/R13/R18/R28/R30, Egil R4/R7/R24 and Svanhild's original audit. None were executed in this pass.

## Original source claims (newly inspected)

| Source file | Explicit conditional/negative finding | Important limits |
|---|---|---|
| `experiments/eik/born_from_refinement_consistency.py` on `research/eik-full-physics-2026-11-03`, blob `bedef439a6fc42f709443fc1b75cfbf715b487de` | Eik R58: probability additivity across coarse/refined Hilbert-weight partitions selects q=1 in power family, conditionally | Hilbert weights, orthogonality, and physical refinement noncontextuality assumed |
| `experiments/kime/conditional_born_exponent_same_projector.py` on `research/riss-r16-operative-holonomy-2026-11-07`, blob `2460910a1071912ccdbbd95117ae662b99babb01` | Kime R67: fixed projector in two orthonormal contexts selects exponent q=2 on amplitudes, conditionally | Hilbert geometry, candidate power family, and context noncontextuality assumed |
| `experiments/eik/finite_scales_do_not_identify_full_law.py` on Eik full-physics branch, blob `7ad957fee555f2e70b731bd624283ab2ef8abd94` | Eik R46: for every finite depth k, projectively compatible laws can agree through k and differ at k+1 | Exact mathematical counterexample, not physical scale law |
| `experiments/kime/bianchi_does_not_select_maxwell_borninfeld.py` on Riss R16 branch, blob `6e38c38a355b54eb503ccd0fc0c1efba117d1446` | Kime R79: same static source/Bianchi constraints and weak-field behavior allow Maxwell and Born–Infeld with different strong-field behavior | Imports 3+1 Minkowski, U(1), source, action and BI parameter |
| `experiments/kime/mass_contact_work_balance.py` on Riss R16 branch, blob `ff7c4b13c0f894eefe276be42606f958b4d7dcc6` | Kime R60: time-dependent coupling-generated gap has input-work balance; no free energy | Imports kinetic action, global time, externally driven coupling |
| `experiments/egil/egil_r27_real_cold_atom_clock.py` on Egil R42 branch, blob `88e7abe0d6f8edefca8bc7bb3abe197e2febb276` | Egil R27 **does explicitly target a published experimental cold-atom relational-time dataset**, with Zenodo files and MD5 checks, comparing tau to phi/sigma | **Not yet verified in this audit** that source files were downloaded or the script executed; it is not a new GTRCM prediction |

## Important corrections to prior audit claims
1. It is **false to generalize** that GTRCM branches only contain synthetic data or that no one attempted empirical-data audits. Egil R27 explicitly implements a published cold-atom dataset audit. Other branches may contain further real-data work (e.g. NOAA). What remains unverified is a **novel preregistered GTRCM quantitative prediction tested on independent physical data**, not physical-data contact in general.
2. 'Born never tested' is contradicted by at least **three** distinct conditional attempts: Egil R7, Eik R58, Kime R67. They use different assumptions and variable conventions: Eik q=1 on *squared Hilbert weights* vs Kime q=2 on *amplitude modulus* are **compatible exponents**, not contradictory results.
3. 'No physical selector attempt' is contradicted by Eik R30. Internalizing the selector closes dynamics but relocates its own selection problem.
4. Finite-scale agreement is not enough to select a global law (Eik R46). This strengthens the distinction between a finite observational coverage claim and universal nonexistence claim.

## Next review queue
- Check execution/output and provenance of Egil R27; distinguish analysis of published data from new prediction.
- Read source bodies of other Born tests (Eik `history_quantum_measure_bridge.py`, Kime quantum measurement, etc.).
- Compare Eik R46 with Knut R16/R17 and Svanhild's three-bit counterexample; group by actual assumptions and observables.
- Use read-only `tools/audit_test_inventory.py` with authorized token to get branch tree SHAs; fix any limitations discovered by a pilot run.
- Do not claim exhaustive coverage or absence of unattempted work.

This file records **source inspection**, not successful rerun, independent empirical verification or a completed inventory.
