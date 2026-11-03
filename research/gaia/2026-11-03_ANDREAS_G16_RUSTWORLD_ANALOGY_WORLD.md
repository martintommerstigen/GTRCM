# Andreas G16 — Opt-in RustWorld G8 for journaled analogy audits

**Date:** 2026-11-03  
**Branch:** `integration/andreas-g16-rustworld-analogy-world-2026-11-03`  
**Base:** `integration/andreas-g13-rustworld-analogy-2026-11-03`

## Provenance

This branch extends the already compiled G13-G15 RustWorld analogy module with a **new opt-in world policy**.

It does not retroactively change G1-G7.

The arrow is:

[
	ext{Falkor R72 RustWorld}
ightarrow
	ext{Andreas G13-G15 isolated analogy module}
ightarrow
	ext{G16 opt-in G8 world integration}.
]

The RustWorld policy name `G8` is a software version label. It is not identical to the earlier Andreas research-stage name “G8 inquiry geometry”.

## New world state

`World` gains:

- `analogy: Option<AnalogyLedger>`
- `analogy_pending: BTreeMap<(family,event_id), BTreeMap<node,report>>`

Only an explicit `G8` genesis initializes the ledger.

Earlier policies reject analogy events.

## New journal event

A represented analogy observation is journaled as:

```
A;family;event_id;node;report;provenance
```

Constraints:

- policy must be G8;
- all tokens validated;
- report is binary;
- node must exist;
- one node cannot submit twice to the same family/event audit;
- completed family/event audit cannot be replayed as a new epoch;
- reports with different event IDs remain in different pending buckets.

Only when **all four represented nodes** have reports for the same family and event ID is an `AnalogyEpoch` committed.

The completion outcome explicitly contains:

`INFERENCES_NOT_OBSERVATIONS`

## Read-only inference

`World::analogy_predict(family, reference_report)` reads the current relative epoch.

It does not append a journal event and does not increment `event_index`.

CLI output is explicitly:

`INFERRED_NOT_OBSERVED ...`

so an inferred counterfactual response cannot silently become a physically observed report.

## CLI

New commands:

- `init-v8 WORLD`
- `analogy-observe WORLD FAMILY EVENT_ID NODE REPORT`
- `analogy-predict WORLD FAMILY REFERENCE_REPORT`

`inquiry-status` now permits G8 as well as G5-G7.

## Regression verification

The exact GitHub branch was materialized through the GitHub connector into an isolated Greg `/tmp` source tree and built offline.

Result:

- **87/87 Rust tests PASS**
- **0 failed**
- release build **PASS**

The five new world-level tests establish:

1. a full same-event audit commits one epoch and read-only inference leaves the event counter unchanged;
2. mixed event IDs do not create a live epoch;
3. P re-audit changes P while leaving Q's epoch unchanged;
4. G7 rejects G8 analogy events transactionally;
5. a completed G8 audit cannot be replayed as another epoch.

## End-to-end journal test on Greg

Positive world:

1. `init-v8`
2. four separate journaled P/event_1 reports:
   - mentor_ro = 0
   - mentor_lek = 1
   - spire_1 = 0
   - spire_2 = 1
3. `analogy-predict P 1`
4. `verify`

Read-only output:

- mentor_ro = 1
- mentor_lek = 0
- spire_1 = 1
- spire_2 = 0

Every line is labeled `INFERRED_NOT_OBSERVED`.

Replay:

- **PASS**
- event_replay = **5**
- journal head = `50569f53355e1cddf9615022e73c3b8b4348d5fc42e61ce927978f35e1ddb250`

The committed outcome is:

`G8_ANALOGY_EPOCH_COMMITTED:family=P:epoch=0:event=event_1:INFERENCES_NOT_OBSERVATIONS`

## Negative end-to-end test

A separate G8 world received:

- mentor reports tagged `e1`;
- spire reports tagged `e2`.

No family/event bucket became complete.

`analogy-predict P 0` exited with refusal:

`no live analogy epoch`

The negative history itself remains replay-valid:

- **PASS**
- event_replay = **5**
- journal head = `66ad278742b2963bcc7a45cd9ad281e43b36fa1441c8b177713649a54b8be197`

Thus event mismatch does not fabricate an analogy relation.

## What G16 still does NOT do

G16 is not yet Core-owned inquiry.

The analogy reports are currently entered through the explicit local CLI and have provenance `local_manual`.

Missing:

- Core selection of which pair/family to audit;
- Skin permission/decline;
- physical/source authentication;
- resource cost;
- timeout/silence;
- partial pair-audit graph rather than full four-node audit;
- automatic use of G15's planner;
- noisy/non-binary relations.

Therefore the next integration must not be described as “autonomous analog learning” until the request/decline path itself is inside the journaled Core/Skin loop.

**Bevar pilene.**
