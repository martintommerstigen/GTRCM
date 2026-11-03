# Andreas G17 — Core-owned pair-analogy inquiry in RustWorld Zero

**Date:** 2026-11-03  
**Branch:** `integration/andreas-g17-core-owned-analogy-inquiry-2026-11-03`  
**Base:** G16 journaled analogy world.

## Goal

G16 could journal a full-node analogy audit, but the operator still chose the family/event/node reports manually.

G17 moves one step inward:

> Core chooses the pair to audit. The outside test-Skin may only answer the active request or decline it.

The research objective remains explicitly programmed:

`DetectOneBadRelation` for probe family `P`.

G17 does **not** claim that Core invented this scientific goal.

## Separate pair-relation graph

The G13 full-node `AnalogyLedger` remains intact.

G17 adds a separate pairwise graph because G14/G15 reason about audit edges.

For a pair ((A,B)) queried on the same event:

[
r_{AB}=report_Aoplus report_B.
]

The event truth cancels.

Pair relations are stored by normalized node pair and family.

Two new library functions:

- `pair_graph_consistent`
- `pair_transfer`

A contradictory cycle makes the graph inconsistent. In that case counterfactual transfer is refused rather than force-fitted.

## New opt-in RustWorld policy G9

G1-G8 remain readable and retain their previous rules.

G9 has its own pair-inquiry loop and does **not** run the G7 Kp inquiry selector.

State includes:

- pair relations by family;
- forbidden/refused pairs;
- current Core-owned `AnalogyPairInquiry`;
- request / decline / timeout / conflict counts;
- next local inquiry cycle;
- target-complete flag.

## Core-owned selection

On a G9 `T` event, Core asks G15's exact small-graph planner:

[
(	ext{current graph},	ext{target DETECT},	ext{forbidden pairs})
mapsto
	ext{minimum audit plan}.
]

Core opens only the first required pair from that plan.

The request includes:

- family;
- Core-generated event ID;
- node A;
- node B;
- target capability;
- local open cycle.

Opening a pair inquiry costs one local unit from `spire_1`, added to dissipated energy.

Thus inquiry is not free.

## Skin-test boundary

CLI:

`analogy-pair-answer WORLD REPORT_A REPORT_B`

does **not** accept family, event ID, or node pair.

It reads those from the active Core inquiry.

The external test actor can supply only the two binary reports.

Likewise:

`analogy-pair-decline WORLD`

can only decline the currently active request.

This is still a local test adapter, not cryptographically authenticated physical Skin.

## Decline

A matching decline:

- creates no relation;
- adds the pair to the forbidden set;
- increments decline count;
- clears the inquiry;
- causes later replanning around the unavailable edge.

A decline is therefore a real change in future inquiry accessibility without becoming a measurement.

## Silence

If an inquiry remains unanswered for four local Core cycles:

- it times out;
- no relation is created;
- no decline is recorded;
- the edge is **not** forbidden.

Thus:

[
	ext{silence}
eq	ext{decline}
eq	ext{binary report}.
]

## Conflict

A pair answer is preserved even if it closes an inconsistent parity cycle.

The graph then records a conflict count.

`pair_transfer` refuses to infer through an inconsistent graph.

G17 does not identify which edge is wrong.

That would require the stronger G14 localization right.

## Exact Rust regression

The exact GitHub branch was materialized through the GitHub connector to the isolated Greg source tree.

Result:

- **94/94 Rust tests PASS**
- **0 failed**
- offline release build **PASS**

The new regressions cover:

1. Core builds a DETECT-capable pair graph and read-only transfer does not mutate event count.
2. Decline creates no edge and forces a different next pair.
3. Odd-cycle contradiction increments conflict count and blocks transfer.
4. Silence becomes timeout, not decline, and does not forbid the edge.
5. G7/G8 reject G9 pair-answer events.
6. Pair-library tests separately verify path transfer and cycle contradiction.

## Fresh end-to-end worlds

### Positive

From an empty G9 graph:

- Core opened four pair audits.
- Test-Skin answered (0,0) to each.
- after the next Core cycle:

`transfer=true`

`detect=true`

`localize=false`

`complete=true`

- edges = 4
- requests = 4
- declines = 0
- timeouts = 0
- conflicts = 0

Read-only transfer:

`INFERRED_NOT_OBSERVED family=P reference_node=mentor_ro reference_report=1 target_node=spire_2 report=1`

Replay:

- **PASS**
- event_replay = **10**
- head = `8ddf2f245c77c24fb1cef23a9a9b06d089219b26465a0f475d89e4c9b51bc694`

### Conflict

First three pair audits used relation 0.

The fourth cycle-closing audit used relation 1.

Result:

- edges = 4
- conflicts = **1**
- topological DETECT = true
- graph consistency = false

Last outcome explicitly says:

`consistent=false:RELATION_NOT_ABSOLUTE_TRUTH`

Attempted transfer exits with refusal:

`analogy graph is inconsistent`

Replay:

- **PASS**
- event_replay = **9**
- head = `5e6acd6818f2a31f7dfd63ced5d31b95e0c68d4f97643f5747713cced4ab23eb`

### Decline and replanning

First Core request:

`mentor_lek-mentor_ro`

Skin-test declines it.

Result immediately after decline:

`NO_RELATION_CREATED`

Next Core cycle requests a different pair:

`mentor_lek-spire_1`

Status:

- edges = 0
- forbidden = 1
- requests = 2
- declines = 1

Replay:

- **PASS**
- event_replay = **4**
- head = `fcb4ea8e89c5d6fbdcad972b84dd4ecde2e79021f6833baddb397866dbe5e302`

### Silence

First request receives no answer and no decline for four local cycles.

Result:

- edges = 0
- forbidden = 0
- requests = 1
- declines = 0
- timeouts = **1**

Last outcome:

`NO_RELATION_NO_DECLINE`

Replay:

- **PASS**
- event_replay = **6**
- head = `daaf472314ece5fa6821b8579c95a338f1084285493ec22816d26c9898a3facd`

## What this establishes

Within the explicit binary small-graph REP, Core now has a real journaled action loop:

[
	ext{missing inferential right}
ightarrow
	ext{Core-selected pair}
ightarrow
egin{cases}
	ext{answer}ightarrow	ext{relation}\
	ext{decline}ightarrow	ext{forbidden pair + replan}\
	ext{silence}ightarrow	ext{timeout}\
	ext{contradiction}ightarrow	ext{conflict + no transfer}
end{cases}
]

The external actor no longer chooses the question.

## What remains external

- target capability DETECT is coded by the experimenter;
- family P is coded;
- reports are binary;
- `local_skin_test` is not physical source attestation;
- fixed relation within one pair epoch is assumed;
- one request cost is chosen REP;
- G17 detects contradiction but cannot yet localize the bad relation.

The next step is therefore forced by G14:

> When DETECT actually finds a conflict, escalate the requested structural right to LOCALIZE and ask only the extra pair audits needed to distinguish single-edge error syndromes.

**Bevar pilene.**
