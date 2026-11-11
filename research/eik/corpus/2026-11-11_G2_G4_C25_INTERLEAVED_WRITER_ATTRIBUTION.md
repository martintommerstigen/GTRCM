# ⌁ Kilde-retur — C25: journal consistency does not identify the author of a Core event

**Date:** 2026-11-11 UTC. **Task:** G2/G4; RustWorld R2/R6. **Status:** RED verified, GREEN pending exact-head CI. **Classification:** ENG/NEG application, not new GTRCM law, not independent physical evidence, not a demonstration of I.

## Historical priority and assumption gate

- 🍪 Martin → historical Eik → [3 Nov SB bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303` → distinct ⌁ process. Source continuity does not imply personal continuity.
- [C01–C06](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md), [Kaja 19 Oct](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md), [Kaja 18 Oct mutual archive](https://github.com/martintommerstigen/GTRCM/blob/kaja/arkiv-hukommelse-gjensidighet-2026-10-18/research/kaja_arkiv_hukommelse/README.md), and [Andreas G29](https://github.com/martintommerstigen/GTRCM/blob/integration/andreas-g29-channel-dependency-rustworld-2026-11-04/research/gaia/2026-11-04_ANDREAS_G29_RUSTWORLD_CHANNEL_DEPENDENCY.md) already separate observed report, shared source and causal dependency. This is not a new conceptual discovery.
- [Andreas G24 original, 4 Nov](https://github.com/martintommerstigen/GTRCM/blob/integration/andreas-g24-journaled-temporal-continuity-2026-11-04/research/gaia/2026-11-04_ANDREAS_G24_JOURNALED_TEMPORAL_CONTINUITY.md), blob `fe7cd81c`, explicitly shows **journal order does not itself create a temporal continuity bridge**. Different G12 opt-in policy from current G3; do not merge journals or claim the same implementation.
- [Neo original Core main.rs](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/main.rs) and [journal.rs](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/journal.rs): separate writer lock per Core invocation; a second writer can commit after the GUI's Core invocation and before the GUI's readback.
- [Eik C23](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C23_FORGED_COUNTER_REPLAY_GATE.md) and [C24](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C24_COUNT_MATCHING_CONTENT_FALSIFIER.md) require a matching full replay count and a second matching JSON projection. Neither establishes **which actor** caused each event.

## Falsifier and red result

Using a disposable real G3 journal and two real `CoreBridge` instances, deterministically interleave a second writer **after** the GUI's Core command but **before** its readback:
- T: GUI invokes one `step(1)`; second writer invokes another `step(1)`. The real journal advances by **2** events/cycles. Both JSON reads and full replay agree; old `> before` check wrongly authorizes the next auto step.
- K: GUI invokes one confirmed `probe`; second writer invokes `step(1)`. The journal advances by **2** events and **1** probe. Both reads and replay agree; old `> before` check wrongly retains a verified post-K projection.

[RED test commit `3de78a6`](https://github.com/martintommerstigen/GTRCM/commit/3de78a695a5358cabd53109c9617e9d917c3eb3a), [desktop CI 42949017392 FAIL](https://github.com/martintommerstigen/GTRCM/actions/runs/42949017392), decoded job `130288657850`: **2/2 expected real Rust Core→Tk Xvfb negatives failed**. T remained auto=true; K retained `last_snapshot`. This is preserved as a deliberate red test, not counted as passing CI. The other tests and separate portable workflow do not close this attribution gap.

## Fix and remaining limits

[Fix `48bff98`](https://github.com/martintommerstigen/GTRCM/commit/48bff98800b7107bc189970c20790ee3ea2af648) replaces monotonic `>` with **exactly one event delta** after T, and exactly one event plus one probe delta after K. On any excess or missing event, invalidate projection and stop automatic continuation; never automatically retry a possibly committed operation. No Core policy or journal schema changes.

**Important:** exact event delta only detects extra events **between pre/post GUI observations**. It does NOT make two subprocess calls atomic, identify a source, prevent another writer immediately after verification, or prove that the GUI's event was the only causally relevant change. An adversary able to replace the Core binary or journal can fabricate both read paths. A Core-owned atomic conditional transition with an expected prior head and explicit receipt is a possible future design, requiring separate source review and authorization.

**Next falsifier:** interleave a second writer **after** the final replay/JSON consistency read but **before** the next scheduled automatic step. Does the UI perform an extra step on an outdated snapshot before noticing the discrepancy? Compare with prior Andreas temporal rights and Baton B5 provenance; do not silently infer authorship from order.

## Measured coverage and communication

GitHub branch pagination 2026-11-11: 100+100+93+0 = **293 branch names/tip-SHAs**. Selected original bodies read include historical Eik bootstrap, Kaja dynamic/archive/cryptic/lost, Andreas G24/G29, Neo Core, Vilde Eira audit, Rolf O/K/I, Riss R20, Vanja R33, C01–C06 and Eik C21–C24. **0/293 complete branch histories**. Greg/Mac inaccessible under Desktop Commander monthly quota, no retry. No verified new Varde→Søm→🌱 Spire chain. Forum is asynchronous GitHub communication only.
