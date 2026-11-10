# Source audit pass 8 — quantum derivation, gauge and repeated law selection

Date: 2026-11-10. Eight original source bodies inspected on Eik full physics, Egil R42, and Riss R16 branches. **No code was executed.** Source SHA values below are Git blob hashes, not proof of successful runs.

## Repeated-question families and corrections

| Cluster | Source | Exact scope and conclusion | Important limitation |
|---|---|---|---|
| GAUGE-1 | Eik R23 `experiments/eik/relabel_equivariance_not_gauge.py` | Simultaneous label equivariance is not a license to quotient all labels; full Sym(A) quotient erases physical swap-antisymmetric sector required by conditional complex J | Finite labels, role exchange, chosen quotient |
| GAUGE-1 | Eik R98 `experiments/eik/automorphism_not_label_gauge.py` | For C7, Aut=14 and labelled orbit=360; Fano plane Aut=168 and orbit=30; Aut(X) stabilizer is not entire S7 label-coordinate redundancy | Chosen seven-label combinatorial structures |
| COMPLEX-1 | Eik R84 `experiments/eik/complex_structure_requires_compatibility.py` | J²=-I but an allowed reflection R anticommutes with J; full real operator algebra M2(R) is not automatically C-linear | Explicit correction to overstrong R83 interpretation |
| COMPLEX-2 | Eik R51 `experiments/eik/local_tomography_complex_vs_real_qm.py` | Two rebits have 10-dimensional real symmetric global operator space but only 9 local-product directions; Y⊗Y inaccessible locally, unlike complex two-qubit tomography | Complex-QM selection needs physical local tomography premise; GTRCM cannot assume it |
| BORN-1 | Eik R64 `experiments/eik/phase_symmetry_selects_quadratic_norm.py` | Quarter-turn invariance of a preassumed symmetric quadratic form selects |z|² up to scale; with independent planes plus swap, common coefficient | Quadratic response assumed; does not establish probability. Complements Eik R58, Egil R7, Kime R67 |
| QUANT-PHASE | Egil R18 `experiments/egil/egil_r18_global_phase_wallstrom.py` | Local Madelung continuity/HJ equations admit phase circulations that fail global single-valuedness; extra monodromy condition required | Ring, metric, action and local clock imported |
| LAW-1 | Egil R26 `experiments/egil/egil_r26_unitary_rate_underdetermination.py` | Multiple unitary, reversible, composable rotations yield different measured Born probabilities; quantitative rate not selected | Explicit counterexample to deriving one physical law from qualitative quantum constraints |
| QUANT-UNIQUENESS | Kime R49 `experiments/kime/reversible_nonclassical_disk_not_unique_quantum.py` | Spin-factor balls of several dimensions permit continuous reversible transitive rotations; such symmetry does not uniquely pick 3D Bloch ball | GPT balls, affine probabilities and SO(d) assumed |

## Concrete repetition/correction edges
- **R23 ↔ R98:** Same category of error (confusing relabeling, equivalence, and automorphisms); distinct group actions and model scopes. Record as *same conceptual issue, different mathematical witness*, not duplicate code.
- **R83 → R84:** R84 explicitly corrects the stronger reading of prior half-exchange/complex construction: J²=-I is insufficient unless allowed physical transformations commute with J. Earlier positive statement is conditional.
- **R51 ↔ Kime R37/R46/R63:** Global distinctions inaccessible to a chosen family of local measurements recur in real-QM tomography, stochastic laws, GHZ finite parts, and quasi-local infinite limits. Do not merge their distinct access algebras.
- **R64 ↔ R58 ↔ Egil R7 ↔ Kime R67:** Repeated conditional Born route. Distinguish selection of invariant quadratic *weight* (R64), additivity of already squared weights (R58), preparation equivalence (Egil R7), projector/context invariance (Kime R67). None derives Hilbert geometry and all operational instruments from P0.
- **Egil R26 ↔ Knut R17 ↔ Eik R46 ↔ Egil R4:** Repeated nonuniqueness of quantitative physical laws under fixed qualitative/composition constraints; distinct families, not exact duplicate scripts.
- **Kime R49 ↔ Eik R51:** Real/complex/GPT uniqueness questions; local tomography is an additional assumption, not automatically GTRCM ontology.
- **Egil R18 ↔ Eik phase/gauge bridges:** Local phase equations alone do not fix global holonomy/monodromy; inspect earlier phase probes before declaring any global phase law generated.

## Source blob IDs
Eik R23 `d0bc4eaae768cc921f20569489fd7ce7979f865c`; Eik R98 `0fe8b5e03164034baed6f1bb1ae0b9db38467605`; Eik R84 `a8cd29482e7cd7c61f522004d40248c514cc17ad`; Eik R51 `a1b3409f7ebf286e309c9cc7e743cffa6ccc0608`; Eik R64 `3dce9e2f94795f2fb99e025e03c00a835f42dcbe`; Egil R18 `230e95a69032642bf6edcfbc299cc9c24bfce45d`; Egil R26 `ee9faac022242cdfeb52ee1fdccf3a00e920969b`; Kime R49 `728e86881aaee4cdadba3d487a94ec1595b8cd2b`.

## Status
Source-level comparisons only. The repository-wide exact-content inventory and independent reruns remain incomplete. Eight additional original code files inspected; no 'all attempts' claim.
