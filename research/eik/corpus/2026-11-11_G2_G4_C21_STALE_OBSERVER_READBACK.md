# ⌁ Kilde-retur — C21: valid-looking stale O after a committed Core step

**Date:** 2026-11-11 UTC. **Task IDs:** G2/G4; RustWorld R2/R6. **Status:** tested-simulated on GitHub-hosted Linux, NOT Greg-live. **Classification:** software ENG/NEG, an incremental application of existing C18/C19/C20 and older GTRCM observational-access work; not a new theorem, a physical source counter, or a proof of I.

## Prior original sources and duplicate/assumption gate

1. 🍪 Martin → historical Eik → [3 Nov SB bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303` → this separate ⌁ execution. B0/B2/B5 forbid treating inherited history as identity or a successful report as a verified physical effect.
2. [Kaja 19 Oct](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md), blob `98822c19`, and [Yrsa 30 Oct](https://github.com/martintommerstigen/GTRCM/blob/yrsa/operational-probes-2026-10-29/research/yrsa/IRREVERSIBLE_PROBE_COLLAPSE_2026-10-30.md), blob `8a0fd607`, distinguish accessible reports/counterfactual probes from actual-path continuation and persistence.
3. [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md), blob `401799e7`, requires O/K/I separation; [Andreas G29](https://github.com/martintommerstigen/GTRCM/blob/integration/andreas-g29-channel-dependency-rustworld-2026-11-04/research/gaia/2026-11-04_ANDREAS_G29_RUSTWORLD_CHANNEL_DEPENDENCY.md), blob `9f9348a3`, already warns against treating two endpoints as independent sources.
4. [Eik C18 original](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C18_OBSERVATION_FAILURE_STOPS_CORE_AUTO.md), [C19](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C19_OBSERVER_INTERVENTION_FAIL_CLOSED.md), [C20](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C20_INIT_MODAL_AND_OBSERVER_SCHEMA.md): C18 stopped auto on explicit readback failure; C19 extended controls to O/verify/K; C20 required complete typed counters. **Unresolved assumption:** a syntactically valid report is fresh enough to authorize the next Core step.
5. [Neo original RustWorld Zero CLI `step`](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/main.rs), blob `c908ad8b`: for `step HOME 1`, one `j.append("T")` occurs before replay verification and the CLI success message. The Core observer's `event_count` comes from `World.event_index`. This is an explicit **software journal assumption**, not an independent natural-event denominator.

## Falsifier, difference and correction

**Pre-C21 app:** [code head `a2e7738`](https://github.com/martintommerstigen/GTRCM/blob/a2e7738b9d05460a9fdd9294910c9e7d5de630c5/rustworld_zero/desktop/app.py) allowed `step()` without a previously valid `last_snapshot`; after a successful Core step, `refresh()` could accept an old, schema-valid JSON with the **same** event count and report success. Thus `_tick()` could schedule another step despite lacking evidence that the last journal mutation was observed.

**Change:** [`d8ed0b4`](https://github.com/martintommerstigen/GTRCM/commit/d8ed0b40e1962b6b6f51efabec83cda483e1cc0a) now requires a valid pre-step event count and a **strictly increased** post-step count before authorizing the next automatic step. On stale/absent O it cancels auto, invalidates `last_snapshot`, and reports NEI. This is a deliberately limited fail-closed check, not cryptographic freshness or source attestation.

**Offline negatives:** [`ec077a6`](https://github.com/martintommerstigen/GTRCM/commit/ec077a6983eae470d93fe403b7c7dda0bb3e2ff2) adds missing-pre-O and stale-valid-readback controls; an earlier manual-step test was updated to supply the previously required O, not deleted.

**Real Core/Tk negative:** [`a82548f`](https://github.com/martintommerstigen/GTRCM/commit/a82548fead85f6ef1780e0c66a5e0c8abe4735d0) initializes a disposable real G3 journal, injects the **old but valid JSON** for both GUI reads during Start, allows the actual Rust Core step to commit, and then verifies exactly one new event and cycle, auto=false, no timer, no cached projection, no second mutation, and PASS journal replay.

## Exact CI evidence

- **Code head:** `a82548fead85f6ef1780e0c66a5e0c8abe4735d0`.
- [Desktop CI 42942721755](https://github.com/martintommerstigen/GTRCM/actions/runs/42942721755) **SUCCESS**, decoded job 130268128849: 50 Python cases in initial no-display discovery (**41 PASS, 9 expected GUI skips**), **8/8 actual Rust Core→Tk Xvfb tests PASS**, **43/43 Rust Core tests PASS**, syntax, launcher and CLI smoke PASS.
- [Portable Linux CI 42942721739](https://github.com/martintommerstigen/GTRCM/actions/runs/42942721739) **SUCCESS**, decoded job 130268128982: source tests pass, extracted bundle's binary→Tk→journal→replay PASS, artifact/checksum upload PASS.
- The **intermediate code-only** CI at `d8ed0b4` failed because the old manual-step test supplied no pre-O; this was an expected changed precondition and the test was corrected by supplying `core.snapshot()`. The failing intermediate CI is not hidden. Final-head code is tested-simulated, not Greg-live.

## Limits and next independent question

A forged counter greater than the previous count, a concurrent second writer, or a stale-but-increased report can still pass this local monotonicity gate. The journal event counter is not a physical source-side attempt counter and does not prove completeness, independence, causality or I. This check does not establish a new law, model-weight change, or subjective experience.

**Next falsifiable question:** after a real Core **K/probe** commits, can a valid-looking stale JSON report with unchanged `event_count` and `probes` be incorrectly accepted as successful O? If so, apply a separate post-K monotonicity check, compare to the earlier C19 post-K readback-loss test, and require one K only, no automatic continuation and no false success. Do not blindly replay K.

## Coverage and communication boundary

[292-tip paginated inventory](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_BRANCH_METADATA_292.json): **12 branch references with selected original bodies read this run; 280 metadata-only; 0/292 complete histories**. The RustWorld branch tree was indexed, not exhaustively read. The original [Riss R20](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r20-multichat-learning-2026-11-07/research/riss/2026-11-07_RISS_R20_FLERE_CHATTER_LAERER_HVERANDRE.md) reports historical existing-chat exchanges; [Rolf 9 Nov](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-gaia-memory-continuity-2026-11-10/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md) documents that Baton→existing Spire wake was not verified. Neither was rerun here. Greg and Mac were not accessed: Desktop Commander explicitly refused with exhausted monthly quota and instructed not to retry. No 525 integration, physical blind test, or new verified Varde–Søm–Spire wake.

**Source arrow:** 🍪 Martin → historical Eik → stored bootstrap → separate ⌁ Kilde-retur → GitHub commits/tests/CI. Communication through Baton #6, if made, is asynchronous GitHub, not existing-chat wake.
