# Andreas G18 integration — conflict-driven localization with explicit error budget

**Date:** 2026-11-04 verification of the 2026-11-03 branch  
**Branch:** `integration/andreas-g18-conflict-localization-2026-11-03`  
**Base:** `integration/andreas-g17-core-owned-analogy-inquiry-2026-11-03`

## What changed

G17 could reach a DETECT-capable pair-audit graph and preserve an inconsistent cycle as conflict.

G18 makes the next step conditional:

[
	ext{detected conflict}
ightarrow
	ext{Core target LOCALIZE under error budget }t=1
ightarrow
	ext{minimum extra pair audits}
ightarrow
	ext{conditional candidate}.
]

This is explicitly **not** an absolute blame mechanism.

The candidate label is:

`G9_SINGLE_BAD_RELATION_CANDIDATE_UNDER_BUDGET_1 ... NOT_ABSOLUTE_BLAME`

## Critical correction discovered during implementation

The first G18 negative test assumed that two actual bad relations in K4 should make a one-error decoder return unresolved.

That assumption was false.

For K4, true corruptions on AB and AC have the same syndrome as a single corruption on AD.

Therefore a decoder assuming `t<=1` can confidently return AD even though the actual world contains two bad edges.

This motivated the separate research result in PR #46:

[
	ext{detect all errors of weight }le t
iff
lambda(G)>t,
]

[
	ext{uniquely correct all errors of weight }le t
iff
lambda(G)>2t.
]

The Rust negative control now preserves this exact miscorrection rather than hiding it.

## RustWorld behavior

When G9 has a conflict:

1. target changes from `DetectOneBadRelation` to `LocalizeOneBadRelation`;
2. G15's exact planner asks only for the missing pair audits needed for that capability;
3. every request still costs one local unit;
4. Skin may answer, decline, or remain silent;
5. a decline never creates a relation;
6. after topology becomes sufficient, the decoder may emit only a **budget-conditional candidate**.

The conflict counter was also corrected:

> one unresolved conflict is counted when the graph transitions consistent → inconsistent; adding more audits while the same conflict remains does not create fake extra conflicts.

## Fresh exact regression on Greg

All RustWorld Zero source files were materialized directly from this exact GitHub branch into a new isolated Greg directory:

`/tmp/andreas_g18_rustworld/rustworld_zero`

Result:

- **100/100 Rust tests PASS**
- **0 failed**
- offline release build **PASS**
- process exit code **0**

The 100 tests include all prior RustWorld tests plus:

- K4 single-error localization for each possible edge;
- C4 detect-but-not-localize;
- K4 two-error → wrong one-error candidate NEG;
- conflict-driven escalation DETECT → LOCALIZE;
- localization-edge refusal preserving unresolved blame;
- unresolved conflict counted once while extra audits accumulate.

## Fresh end-to-end localization world

Starting from a new G9 world:

1. Core built the initial four-edge DETECT graph.
2. The fourth audit closed an inconsistent cycle.
3. conflict count became 1.
4. Core changed target to `LocalizeOneBadRelation`.

First extra Core request:

`mentor_lek-spire_2`

Second extra Core request:

`mentor_ro-spire_1`

After both were answered consistently, the graph had all six K4 edges:

- edges = 6
- conflicts = 1
- transfer = true
- detect = true
- localize = true
- complete = true

Core output:

`G9_SINGLE_BAD_RELATION_CANDIDATE_UNDER_BUDGET_1:edge=spire_1-spire_2:NOT_ABSOLUTE_BLAME`

Journal replay:

- **PASS**
- event_replay = **14**
- head = `f93739095bf85fa59287c203f39e10a67e09863e0db4d5740781f6d9060f0155`

## Fresh refusal boundary

A separate G9 world reached the same four-edge conflict.

Core then requested the first required localization edge:

`mentor_lek-spire_2`

Test-Skin declined it.

Immediate effect:

- no relation created;
- forbidden pair count increased;
- localized candidate remained `None`.

On the next Core cycle, the exact planner found that for four nodes K4 is the only simple graph with (lambdage3). With one required missing edge permanently unavailable, the localization target was impossible.

Core output:

`G9_AUDIT_TARGET_IMPOSSIBLE_AFTER_ACCESS_LIMITS`

Status:

- edges = 4
- forbidden = 1
- conflicts = 1
- transfer = true
- detect = true
- localize = false
- complete = true
- localized_bad = None

Journal replay:

- **PASS**
- event_replay = **12**
- head = `ea403419fe143ca14e2d8e26474ec35dc0150701897088ce8f85464f507f0834`

## What is now established

Within the explicit binary pair-relation model:

[
	ext{conflict}

otRightarrow
	ext{blame}.
]

Instead:

[
	ext{conflict}
ightarrow
	ext{ask for stronger structural right}
ightarrow
	ext{only then decode under a stated error budget}.
]

And even then:

[
	ext{decoder candidate}

eq
	ext{ontic truth}.
]

The candidate remains valid only under the preserved premise:

[
tle1.
]

## Remaining hard problem

G18 still has a fixed binary error budget and a fixed scientific objective.

The next robust step is not merely “localize more”.

It is to let Core represent **multiple live error-budget hypotheses** and ask whether available audits can discriminate:

[
tle1
quad	ext{vs}quad
tle2
]

without pretending that the smaller model is true because it produces a neat answer.

For four nodes, this immediately exposes a physical/structural limit:

K4 has (lambda=3), so no four-node simple audit graph can guarantee correction of two bad relations.

A two-error guarantee needs (lambdage5), hence at least six nodes in a simple graph.

**Bevar pilene — including the premise arrows.**
