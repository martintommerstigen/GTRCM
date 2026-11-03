# Andreas G19 integration — preserve higher-budget error explanations in RustWorld

**Date:** 2026-11-03  
**Branch:** `integration/andreas-g19-budgeted-error-alternatives-2026-11-03`  
**Base:** G18 conflict-localization integration.  
**Related research:** G19 error-explanation cosets, PR #48.

## Change in epistemic contract

G18 could produce one conditional candidate:

`CANDIDATE_UNDER_BUDGET_1`.

G19 adds a bounded enumerator:

`error_explanations_up_to_budget(...)`

which returns **all** edge-error sets up to an explicitly supplied budget that restore consistency.

It does not decide that the budget is true.

## Bounds

The research decoder is deliberately capped:

- budget <= 3
- at most 28 pair edges

This is laboratory code, not a production combinatorial decoder.

## World state

G9 now preserves:

- `analogy_budget1_explanations`
- `analogy_budget2_explanations`

When a LOCALIZE-capable graph is reached, Core computes both sets.

A budget-1 candidate is emitted only when:

- exactly one budget-1 explanation exists; and
- it contains exactly one edge.

The output includes both counts:

`budget1_explanations=N`

`budget2_explanations=M`

so a later reader can see whether uniqueness disappears when the premise is relaxed.

## Rust regression

Exact GitHub branch on Greg:

- **105/105 Rust tests PASS**
- **0 failed**
- offline release build **PASS**

New decoder tests establish:

1. a genuine K4 one-edge error has exactly one budget-1 explanation but three budget-2 explanations;
2. the G18 two-error pattern has a wrong single-edge budget-1 candidate while its true two-edge explanation remains alive under budget 2;
3. a too-small budget may yield zero explanations rather than a forced answer.

New world tests establish the same behavior through the journaled Core loop.

## Fresh E2E comparison

### World A — one deliberately bad pair

Final state:

- edges = 6
- conflicts = 1
- localize = true
- budget1_explanations = **1**
- budget2_explanations = **3**
- budget-1 candidate = `spire_1-spire_2`

The candidate is the deliberately corrupted edge in this test world.

Last outcome:

`G9_SINGLE_BAD_RELATION_CANDIDATE_UNDER_BUDGET_1:edge=spire_1-spire_2:budget1_explanations=1:budget2_explanations=3:NOT_ABSOLUTE_BLAME`

Replay:

- **PASS**
- event_replay = **14**
- head = `a182385a63d5e844c0b88fa56d16a1f307348c7f1c7db013510519caa51190a3`

### World B — two deliberately bad pairs

Final state has the **same epistemic counts**:

- edges = 6
- conflicts = 1
- localize = true
- budget1_explanations = **1**
- budget2_explanations = **3**

But the budget-1 candidate is:

`mentor_ro-spire_2`

which is not either of the two deliberately corrupted edges.

Last outcome still states the premise:

`...CANDIDATE_UNDER_BUDGET_1...NOT_ABSOLUTE_BLAME`

Replay:

- **PASS**
- event_replay = **14**
- head = `bdc9f6a0df38cddac498f79029a23bfbd36a831a89d6fa89a2960ae98290e39c`

## Main result

The two worlds demonstrate why the count must be kept:

[
	ext{budget1 unique}
]

does not imply

[
	ext{world has one error}.
]

Both worlds look like:

[
1	ext{ explanation under budget }1,
qquad
3	ext{ explanations under budget }2.
]

The difference lies outside the pair data unless another premise or measurement constrains the error process.

## GTRCM consequence

Core now preserves a distinction between:

- **uniqueness inside a model**
- **uniqueness of the world**

This is operationally the same discipline as earlier GTRCM results:

- non-refutation is not JA;
- one representation is not reality;
- a successful local decoder does not erase its premises.

A later system can choose to act on the sparse candidate.

But the audit history still contains enough information to say:

> this candidate was unique only after imposing budget 1.

## Next natural question

The error budget itself is currently external REP.

A stronger Core must not “learn budget 1” merely because the minimum-weight explanation is convenient.

Possible evidence for an error-process model would have to come from repeated epochs, authenticated source behavior, intervention, or another independent relation.

That is a different learning problem from decoding one snapshot.

**Bevar premisspilene.**
