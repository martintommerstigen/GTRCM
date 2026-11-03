# Andreas — RustWorld Zero integration of G13/G14 analogy contracts

**Date:** 2026-11-03  
**Branch:** `integration/andreas-g13-rustworld-analogy-2026-11-03`  
**Base:** `experiments/falkor-r72-discriminating-inquiry-2026-11-03`

## Provenance

This branch is deliberately **not** based on the Andreas Python-research lineage.

The arrow is:

[
	ext{Falkor R72 RustWorld Zero}
+
	ext{Andreas G13/G14 contracts}
ightarrow
	ext{isolated integration branch}.
]

Falkor owns the R67–R72 RustWorld history. Andreas contributes only the new analogy module and its tests.

## Changes

New file:

`rustworld_zero/src/analogy.rs`

One export line added to:

`rustworld_zero/src/lib.rs`

No changes to:

- `world.rs`
- G1–G7 genesis laws
- journal format
- continuity semantics
- discrimination policy
- Skin/InBox transport
- existing sensors

The module is therefore compiled and testable but **not yet authorized to alter a RustWorld world**.

## G13 contract

The ledger stores analog relations as:

- probe-family-specific;
- same-event-derived;
- relative to a reference node;
- epoch-bounded;
- provenance-labelled.

It rejects mixed event IDs.

A re-audit can replace family P while leaving family Q untouched.

A relative drift identifies the changed partition only up to global complement; the module does not invent absolute blame.

## G14 audit topology contract

The module additionally exposes `AuditCapability`:

- `can_transfer`
- `can_detect_any_single_bad_relation`
- `can_localize_any_single_bad_relation`

For the explicit binary single-edge-error model:

- connected graph → transfer;
- no single-edge cut → detect any one bad relation;
- no one- or two-edge cut → uniquely localize any one bad relation.

Tests use P4, C4 and K4.

## Verification

All source files for RustWorld Zero were materialized from this exact GitHub branch into a fresh Greg `/tmp` lab through the GitHub connector. This avoided Greg's previously observed private-HTTPS clone stall.

Greg:

- R72 baseline tests: 71 historically;
- after G13: 75/75 PASS;
- after G14 topology tests: **78/78 PASS**;
- `cargo build --release --offline`: **PASS**.

Mac successfully ran the G13 Python exhaustive test earlier, but the later Rust cargo invocation did not return a verifiable result through Remote Desktop. No Mac Rust PASS is claimed.

## Status

REP/DEM integration only.

The next safe RustWorld step is not to wire this directly into G7 behavior. First specify an opt-in world/genesis path where:

1. Core requests a pair audit for a stated family/event;
2. Skin may decline;
3. event identity/provenance is checked;
4. `AnalogyLedger` changes only after an accepted same-event audit;
5. inferred counterfactual responses are marked **inferred**, never re-labelled as observed physical measurements;
6. topology capability limits what Core may claim from the graph.

**Bevar pilene.**
