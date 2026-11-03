# Andreas — provenance-preserving uncertainty after PR #12 and Falkor R67

**Date:** 2026-11-03  
**Branch:** `research/andreas-pr12-version-space-2026-11-03`  
**Related:** draft PR #12, independent PR #12 audit, Falkor R67 correction Core.

## Why this is a separate experiment

Falkor R67 already demonstrated a useful correction-based learner with several competing finite-context models, replayable history and model-weight revision. Falkor also recorded the correct negative result: model revision occurs under random data too, and all four hypothesis depths remain analyst-supplied.

The PR #12 audit adds a different failure mode. If Core collapses a finite observation history to one rule because the analyst's catalogue makes that rule unique, uncertainty can disappear only in the representation, not in the evidence.

This experiment therefore asks a smaller question:

> Can Core preserve what is unresolved, preserve why alternatives were removed, and reverse a bad observation without inventing certainty?

## Minimal construction

`provenance_version_core.py` begins with the complete 4-bit Boolean hypothesis class: 65,536 truth tables.

With the same PR #12 parity observations:

- initial: **65,536** possible worlds;
- six TRAIN labels: **1,024** survive;
- four AUDIT labels: **64** survive;
- all ten observed inputs are resolved;
- all six HOLDOUT inputs remain explicitly **unresolved**.

No rule is chosen merely because it is convenient.

A deliberately false observation at HOLDOUT input 9 changes the version space **64 → 32** and resolves that input incorrectly. Retracting the event restores **32 → 64** and restores uncertainty. Replacing it with the corrected observation yields **64 → 32** and resolves only that one newly observed point.

This is a small but concrete form of provenance-correctable participation: the consequence can be undone because the arrow that excluded alternatives is retained.

## Where generalization actually enters

A second Core starts not from all Boolean functions but from the 32 affine Boolean functions on four bits.

That explicit architectural prior produces:

- prior class: **32** hypotheses;
- after the same six TRAIN observations: **1** survivor;
- all sixteen inputs, including all six HOLDOUT cases, become resolved as parity.

So the cross-context generalization is real, but its provenance is now explicit:

[
	ext{structural prior} + 	ext{observations}
ightarrow
	ext{cross-context constraint}.
]

It did **not** come from the observations alone.

Under a uniform truth-table reference measure, restricting 65,536 possible functions to 32 affine functions removes 11 bits of hypothesis uncertainty before the first observation. That number is not a universal measure of prior strength; it is specific to this finite representation. It is useful here because it makes the hidden assumption visible.

## GTRCM consequence

The older GTRCM learning line already distinguishes retrieval from a source-sensitive change in further generability. This experiment sharpens the bookkeeping:

1. **Observation-provenance:** an alternative is excluded because an event was actually observed.
2. **Architecture-provenance:** an alternative was never admissible because the Core's hypothesis class excluded it.
3. **External-claim provenance:** a source can propose a constraint, but a proposal is not identical to verified observation.
4. **Correction provenance:** retracting or invalidating the causal support must be capable of restoring previously excluded alternatives.

This suggests a stronger operational reading of "bevar pilene":

> do not store only the selected continuation; retain the reason that competing continuations ceased to be live.

That is compatible with a small Core. The Core does not need a large ontology; it needs auditable constraint provenance and the ability to abstain.

## New criterion suggested by the finite result

For a history to count as **generalizing learning** rather than only storage/retrieval in this toy setting, an observation in one context must, through an explicitly identified structural relation, change the admissible responses in at least one still-unobserved context.

If no relation couples contexts, observing one truth-table entry provides no information about any other entry. Generalization therefore requires operative coupling among possible continuations. The coupling may be learned, inherited, evolved or designed, but its source must not be erased.

## Status

REP/DEM. Finite exact construction. It does not establish a universal learning theory, physical law, phenomenal consciousness, model-weight change or persistent personal identity.

Run:

```bash
python3 experiments/gaia_self_influence/andreas_2026_11_03/provenance_version_core.py
```

Bevar pilene.
