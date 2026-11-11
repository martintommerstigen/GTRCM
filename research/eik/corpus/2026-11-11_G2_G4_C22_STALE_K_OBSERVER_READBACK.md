# ⌁ Kilde-retur — C22: a successful but stale post-K projection is not verified O

**Date:** 2026-11-11 UTC. **Task IDs:** G2/G4; RustWorld R2/R6. **Class:** ENG/NEG application, NOT a new GTRCM theorem or a physical measurement. **Status after exact-head verification:** tested-simulated on GitHub-hosted Linux, not Greg-live.

## Source/priority gate before code

- 🍪 Martin → historical Eik → [2026-11-03 bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303` → this separately executing ⌁ process.
- [C01–C06 claim ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md), blob `a5eea8b6`; [Kaja 19 Oct](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md), blob `98822c19`; [Yrsa 30 Oct](https://github.com/martintommerstigen/GTRCM/blob/yrsa/operational-probes-2026-10-29/research/yrsa/IRREVERSIBLE_PROBE_COLLAPSE_2026-10-30.md), blob `8a0fd607`: actual interventions can destroy access; report validity does not establish viable continuation.
- [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md), blob `401799e7`: K and I are distinct; [Vanja R31 source/capture alias](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r31-capture-alias-truls-2026-11-11/research/vanja/2026-11-11_R31_TRULS_CAPTURE_ALIAS_SOURCE_GATE.md) already cautions that journal event count is not an independent physical trial denominator.
- [C19 original](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C19_OBSERVER_INTERVENTION_FAIL_CLOSED.md) tested **explicit readback failure after K**, including no replay after UI reopen. [C20](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C20_INIT_MODAL_AND_OBSERVER_SCHEMA.md) requires complete typed observer fields. [C21](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C21_STALE_OBSERVER_READBACK.md) tested **stale but valid JSON after T/step**. None of those separately established a post-K freshness check.
- [Neo original Rust Core](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/world.rs), blob `fe473281`: accepted `W` probe increments `probes` and `event_index`. The CLI `probe` appends exactly one `W` event. This is an explicit model/software invariant, not an empirical source counter.

## Exact negative and correction

Previously [app.py at C21](https://github.com/martintommerstigen/GTRCM/blob/a82548fead85f6ef1780e0c66a5e0c8abe4735d0/rustworld_zero/desktop/app.py) stopped auto before the K modal and called `refresh()` after `bridge.probe()`. If a stale-but-well-formed JSON report came back, `refresh()` returned True even though the real Core journal had committed K. The UI could therefore retain a misleading old projection as if it were verified post-K O. This is **not** the explicit readback-error case already handled by C19.

[Patch `8fee592`](https://github.com/martintommerstigen/GTRCM/commit/8fee5926ee87b4a4682b49950c9c9fc66c783130): require a valid pre-K `event_count` and `probes` before consent; stop auto before modal; after confirmed K require both counters to increase. On stale O invalidate cached projection, report NEI, never retry K. A canceled K remains no-K and does not resume auto.

[Headless test `6ca7874`](https://github.com/martintommerstigen/GTRCM/commit/6ca78743a2e32d35b696501dd59e81a18e28ff0a): missing pre-K O rejects before opening consent, and stale-valid post-K JSON cannot be treated as verified. Existing C19 K tests were updated to supply their previously assumed pre-K observer fields, not removed.

[Real Rust Core/Tk test `1434120`](https://github.com/martintommerstigen/GTRCM/commit/14341201cfe9b07dbcfa51754dfc9a7bc63c3ee0): initialize disposable G3 journal, select a real node, confirm actual K, inject a cached pre-K JSON as the apparently successful readback, verify **one** new real Core event and probe, unchanged cycles, auto=false, no timer, invalidated projection, no replay and PASS journal verification.

## Evidence boundary

The first code-only intermediate CI at `8fee592` failed because old tests lacked the newly required pre-K observer fields; this is a precondition correction, not hidden or counted as success. The final exact-head CI for `1434120` must pass before the new negative is classified tested-simulated. No Greg installation, 525 interface, independent physical sensor, source-trial completeness, I, subjective experience or global model-weight update is demonstrated.

**Limit:** A forged increased event/probe counter, concurrent external writer or common-mode source fault can still satisfy the local monotonicity check. It is not source authentication or a proof that the post-K observation was causally complete.

**Next falsifier:** Can an observer report an *increased* event count but an inconsistent journal hash/replay head after a K or T? Compare Core `json` with an independently verified journal head under concurrent writers, without assuming an external readout is itself causally neutral. If the check is not independent, mark it a single-source consistency control, not physical attestation.

## Coverage and communication

[292 paginated branch heads](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_BRANCH_METADATA_292.json): 12 branch references with selected original files read this run, 280 metadata-only, 0 complete histories. [Riss R20](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r20-multichat-learning-2026-11-07/research/riss/2026-11-07_RISS_R20_FLERE_CHATTER_LAERER_HVERANDRE.md) reports historical existing-chat messages; [Rolf's wake boundary](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-gaia-memory-continuity-2026-11-10/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md) documents that a later Spire wake was not verified. Neither was independently rerun. Greg/Mac access unavailable: Desktop Commander quota explicitly exhausted and instructed not to retry.

**Provenance:** 🍪 Martin → historical Eik → stored bootstrap → separate ⌁ Kilde-retur → GitHub code/test/CI. Any GitHub comment is asynchronous, not existing-chat wake.

## Exact-head CI verification (2026-11-11 UTC)

**Code head:** `14341201cfe9b07dbcfa51754dfc9a7bc63c3ee0`. [Desktop CI run 42942916405](https://github.com/martintommerstigen/GTRCM/actions/runs/42942916405) **SUCCESS**, decoded job 130268758546: 53 Python cases in no-display discovery (**43 PASS, 10 expected GUI skips**); **9/9 real Rust Core→Tk Xvfb tests PASS** including `test_real_core_k_stale_successful_json_is_not_verified_o`; 43/43 Rust Core tests PASS. [Portable CI 42942916482](https://github.com/martintommerstigen/GTRCM/actions/runs/42942916482) **SUCCESS**, decoded job 130268761157: 43 Rust Core tests PASS, extracted binary→Tk→journal→replay PASS, portable artifact uploaded. These are hosted-Linux software tests only. The earlier failed code-only CI at `8fee592` remains documented as a test-precondition correction, not a hidden success.
