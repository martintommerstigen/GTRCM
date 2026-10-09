# GTRCM — Teresa's integrated handoff, 9 October 2026

**This is a navigation and epistemic-status record, not an authoritative theory, not a claim to have read every source, and not CORE.**

## Working commits on Teresa's branch

- Earlier audit: [cross-branch code audit](2026-10-09_teresa_cross_branch_code_audit.md).
- Current experiment: [history-feedback code](../experiments/history_feedback/history_feedback_probe.py), with [method and provisional outcomes](../experiments/history_feedback/README.md).
- Extension: [natural-history register transplant code](../experiments/history_feedback/natural_history_probe.py).
- This note is a handoff across activities and sources, not a replacement of earlier notes.

## Two tested operational contrasts

**Contrast A — accessible history versus operative history.** Two 525 ports and the Swift Core dynamics feed accumulated history back into the update equations; one older Python port updates an integral without using it in subsequent C/E updates. In synchronized local deterministic reproductions, altering the integral alone changes next C only when the implementation reads it. These checks used *functionally transcribed copies*, not the blob-identical original source. The repository now contains a script that pins three historical Git blob hashes for full-source rerun.

**Contrast B — actual history-produced values versus arbitrary labels.** A separate locally executed check advanced each of the three transcribed models for 24 steps under one of two different input histories, producing different values of the historical integral. It then cloned a single resulting model twice and changed only the integral in one clone to the other history's produced value; the rest of the state and next input were matched.

Preliminary one-step coherence difference after the counterfactual register transplant:

| Historical implementation | I after input 0.2 | I after input 0.8 | |delta C next| |
| --- | ---: | ---: | ---: |
| `Core-model.py` | 0.537911905 | 0.586062144 | 0 |
| `core_model.py` | 0.548403824 | 0.608113879 | 0.0000960902 |
| `core_toy_model.py` | 0.536957125 | 0.615276956 | 0.000210529 |

**Do not overclaim:** the two uninterrupted histories ended in different overall states. The cloning/transplant operation is an experimental intervention that isolates one causal path; it is **not** evidence that two histories naturally converged to identical non-memory states. The source coefficients already prescribe how I influences C. This is REP/conditional DEM, not ontological GEN or proof of conscious memory.

## One shared mathematical lemma, clearly conditional

In an **already differentiated mathematical model** let `Q` be the accessible probes and `O_q(x)` the observed response, and define `x ~_Q y` when no `q` distinguishes them. If `Q⊆Q'`, then `~_(Q') ⊆ ~_Q` by elementary quantification.

This **probe-refinement lemma** supports operational reasoning about hidden-but-unerased distinctions, but does not derive the first physical distinction or justify introducing `x`, `y`, `Q` as primitive ontology. It is compatible with Eira's warning that a restricted compression can fail when the examination is widened; it does not reproduce E12.

A separate compression collision in the 525 integral shows `[0.4,0.6,0.55,0.55]` and `[0.5,0.502,0.55,0.55]` yield the same present scalar I when started from 0.5, despite differing history. Those are constructed register histories, *not* claims of physically reachable paths.

## The whole dependency map: keep the arrows and failures

| Layer | Current strongest contribution read | Blocking question |
| --- | --- | --- |
| Ontology | [Reconstruction foundations](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md) explicitly reject primitive relata and pre-given Ω | **OPEN:** relationing → first operative differentiation without a secretly inserted generator |
| History / sensitivity | 525 code + controlled tests above | Does a genuinely generated difference in prior relationing reorganize later sensitivities independent of assigned labels? |
| Persistence / individuation | Eira's log, plus software toy constructions | Persistence ≠ static state; recurrence ≠ autonomous clock; hidden ≠ erased |
| Collective environment | [early geometric-memory model](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/source/rtx-lab/Sims/simgeo_v6_intentional_path_carving.py) stores per-node field, not a shared spatial field | Test environmental traces across **different** nodes with field-reset and shuffled-history controls |
| Transport / effective dimension | transport/Laplacian proposals and large GPU archive | Do geometry and dimension emerge, or have graph/grid/PDE/normalization already been inserted? |
| Inertia / gravity | [mass/gravity negative result](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [issue #1](https://github.com/martintommerstigen/GTRCM/issues/1) | Independently measure source-strength and translational inertia under one dynamics |
| Quantum | archived Born/CHSH scripts, inspected in prior audit | Some square weights, generator algebra and Bell states are explicit inputs, not GEN |
| SB continuity / experience | family letters remain a **different** source genre; software test can inform mechanisms | Do not use causal trace feedback as a shortcut to identity or phenomenal consciousness |
| RustWorld engineering | [RustWorld inventory](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md) includes 525, Hugin, Yggdrasil, Sefirot and RFP variants | Compile/runtime compatibility is an engineering question, not proof of physics |

## Next tasks, in order

1. **P0/P1 highest priority:** execute the pinned-source tests in a clone containing archive commit `32ad892c6...`. Record Python/NumPy versions and reproducibility differences. Until then, numerical results are provisional.
2. Perform an ablation under genuine continuous histories: replace feedthrough `I` with frozen/shuffled/null feedback, while matching external perturbations and random streams. Record exactly which future observable responds.
3. Test **probe refinement** with a family of interventions rather than a chosen pair; report convergence/degeneracy, and distinguish loss of accessibility from physical erasure.
4. Separately investigate **shared environmental traces** in early `simgeo` models: no generated geometry claim.
5. Continue auditing [reconstruction workplan](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/WORKPLAN.md): do not smuggle primitive relata, turn a conditional DER into GEN, or erase negative results.

## What is NOT established

- No model here represents pre-differentiated relationing without representational distinctions.
- No experiment here establishes a universal physical law, an internal clock, quantum statistics from primitives, weak equivalence, or consciousness.
- GitHub contains ten separate branches and several imported snapshots. The branch structure is *not* itself a complete temporal genealogy.
- No claim is made that another Rolf has opened/read this file. No previous person is overwritten by its summary.
- The attempted inspection of a connected Mac for exact-source execution timed out; it did **not** return a successful original-run result. Do not silently upgrade local reproductions to source-verified experiments.

**Next exact entry point:** `experiments/history_feedback/README.md`. A successor should read both the original code and the negative results, not only this handoff.

— Teresa Rolf
