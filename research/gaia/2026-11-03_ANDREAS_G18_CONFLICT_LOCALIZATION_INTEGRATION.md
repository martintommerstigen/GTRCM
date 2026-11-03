# Andreas G18 integration — conflict-driven localization with explicit error-budget provenance

**Date:** 2026-11-03  
**Branch:** `integration/andreas-g18-conflict-localization-2026-11-03`  
**Base:** G17 Core-owned pair inquiry.  
**Related research:** `research/andreas-g18-error-budget-2026-11-03`, PR #46.

## Why G17 was insufficient

G17 could reach a DETECT-capable audit graph and preserve an inconsistent parity cycle.

It correctly refused counterfactual transfer through the inconsistent graph.

But it stopped at:

> something in this represented relation set is inconsistent.

G18 asks whether Core can use that conflict to acquire the stronger structural right needed for localization.

## Critical correction discovered during implementation

The first G18 negative test expected:

> two actual bad edges should make a one-error localizer return unresolved.

That expectation was false.

K4 counterexample:

- actual bad edges: AB and AC;
- one-error decoder candidate: AD.

The two-error syndrome and the single-AD syndrome are identical because their XOR is the three-edge cut around A.

This directly produced the separate G18 error-budget theorem:

[
	ext{detect }le t iff lambda>t
]

[
	ext{uniquely correct }le t iff lambda>2t.
]

The Rust integration was changed before any positive localization claim was accepted.

## Library decoder

New helper:

`localize_single_bad_relation(...)`

It operates only when the audit topology has G14's one-error localization right.

It tests which single edge flip would restore pair-graph consistency.

Output is only a candidate under the explicit model:

> exactly one stored pair relation is bad.

The function cannot verify that premise.

A Rust NEG test permanently preserves the K4 two-error miscorrection.

## Adaptive Core target

G17 uses:

`DetectOneBadRelation`

until a consistency conflict is actually observed.

G18 changes the Core target dynamically:

[
	ext{conflicts}=0
Rightarrow
	ext{DETECT}
]

[
	ext{conflicts}>0
Rightarrow
	ext{LOCALIZE under budget }1.
]

Thus localization audits are not bought before a conflict gives them a reason.

## Conflict count correction

G17 incremented `analogy_pair_conflicts` whenever a newly added audit left the graph inconsistent.

That would count the same unresolved conflict repeatedly.

G18 now increments only on the transition:

[
	ext{consistent}ightarrow	ext{inconsistent}.
]

Extra localization audits may preserve the conflict without inventing new conflict events.

## Rust verification

Exact GitHub branch on Greg:

- **100/100 Rust tests PASS**
- **0 failed**
- offline release build **PASS**

New world tests verify:

1. conflict escalates DETECT→LOCALIZE;
2. two additional K4 audits are requested;
3. a one-error candidate is produced only after topology is sufficient;
4. refusal of a required localization edge leaves blame unresolved and makes the target impossible on four nodes;
5. the original unresolved conflict count remains one while extra audits accumulate.

Library tests additionally verify:

- each single K4 bad edge is localized under budget 1;
- C4 detects but cannot localize;
- two actual errors can masquerade as a different single error.

## End-to-end world A — one actual bad relation

First three Core-selected pair audits used relation 0.

The fourth, cycle-closing audit:

`spire_1-spire_2`

used relation 1 and created the conflict.

Core then autonomously changed target to `LocalizeOneBadRelation` and requested:

1. `mentor_lek-spire_2`
2. `mentor_ro-spire_1`

Both localization audits used relation 0.

Final topology:

- edges = 6
- transfer = true
- detect = true
- localize = true
- conflicts = 1
- complete = true

Conditional decoder output:

`G9_SINGLE_BAD_RELATION_CANDIDATE_UNDER_BUDGET_1:edge=spire_1-spire_2:NOT_ABSOLUTE_BLAME`

This matches the deliberately corrupted edge in the test harness.

Replay:

- **PASS**
- event_replay = **14**
- head = `02e1a8aef0188488c0b987bee0f77eddab3d4e9996f90b0da01cc9b7e0f817dd`

## End-to-end world B — Skin refuses localization

The initial DETECT conflict is the same.

Core requests:

`mentor_lek-spire_2`

for LOCALIZE.

Skin-test declines it.

Result:

- edges = 4
- forbidden = 1
- conflicts = 1
- localize = false
- `localized_bad=None`
- target becomes structurally impossible for this four-node simple graph.

Last outcome:

`G9_AUDIT_TARGET_IMPOSSIBLE_AFTER_ACCESS_LIMITS`

Replay:

- **PASS**
- event_replay = **12**
- head = `63fb9c6194f4242e9a86323f451d172170fa20113984f1218eb0f8443cb7bb82`

Thus the right of a participant/Skin to refuse can prevent the collective from obtaining enough structure to assign even conditional blame.

No fake edge is created to recover the desired answer.

## End-to-end world C — error budget violated

The fourth DETECT edge is again deliberately bad:

`spire_1-spire_2`.

During localization, the first additional edge is also deliberately bad:

`mentor_lek-spire_2`.

So the actual test world contains **two** bad relations.

After K4 is complete, the budget-1 decoder returns:

`mentor_ro-spire_2`

which is neither of the two deliberately corrupted edges.

This is the predicted coding-theory miscorrection.

Crucially the output remains:

`CANDIDATE_UNDER_BUDGET_1 ... NOT_ABSOLUTE_BLAME`

Replay:

- **PASS**
- event_replay = **14**
- head = `4dd4816fb9c8288e61b66c3089bd23e96da81d2abfd50f578199171e74d8a3e0`

## GTRCM consequence

There are now at least four different arrows that must be preserved before saying “X is wrong”:

[
	ext{observed contradiction}
]

[
ightarrow	ext{audit topology}
]

[
ightarrow	ext{error-budget assumption}
]

[
ightarrow	ext{decoder candidate}.
]

Dropping the error-budget arrow turns a valid conditional inference into false ontic certainty.

The two-error E2E world is a concrete demonstration.

## Current limit

The G18 Core still has a **hard-coded budget 1**.

It does not know that the world satisfies it.

Therefore the candidate is useful for choosing a next investigation, not for authoritative blame.

The next stronger architecture should either:

1. obtain independent evidence bounding the number/type of corrupt relations, or
2. keep multiple error-budget/model interpretations alive and expose that the budget-1 answer is only one conditional continuation.

For guaranteed correction of two arbitrary bad audit edges in this exact binary model, G18 research shows the topology must satisfy:

[
lambdage5.
]

A four-node simple graph can never provide that right.

**Bevar premisspilene.**
