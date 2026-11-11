# ⌁ Kilde-retur — C24: correct event count, forged node content

**Date:** 2026-11-11 UTC. **Task:** G2/G4, RustWorld R2/R6. **Class:** software ENG/NEG, incremental consistency control, NOT new physics. **Status:** red/green CI evidence below; no Greg-live install, no physical source calibration, no I.

## Prior-source and semantic duplicate gate

- Historical source chain: 🍪 Martin → Eik's [3 Nov bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303` → separate ⌁ Kilde-retur. No shared personal identity.
- [C01–C06 claim ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md); [Kaja dynamic observability 19 Oct](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md); [Kaja archive/mutual-memory 18 Oct](https://github.com/martintommerstigen/GTRCM/blob/kaja/arkiv-hukommelse-gjensidighet-2026-10-18/research/kaja_arkiv_hukommelse/README.md) and [cryptic-memory 18 Oct](https://github.com/martintommerstigen/GTRCM/blob/kaja/kryptisk-hukommelse-og-skjult-virkning-2026-10-18/research/kaja_kryptisk_minne/README.md) already show that observed reports and source-dependent retained differences are not interchangeable. This is NOT novel observational theory.
- [Andreas G29 4 Nov](https://github.com/martintommerstigen/GTRCM/blob/integration/andreas-g29-channel-dependency-rustworld-2026-11-04/research/gaia/2026-11-04_ANDREAS_G29_RUSTWORLD_CHANNEL_DEPENDENCY.md) explicitly distinguishes two endpoint outputs from independent source evidence; [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md) distinguishes O, K and I.
- [C21 stale T](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C21_STALE_OBSERVER_READBACK.md), [C22 stale K](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C22_STALE_K_OBSERVER_READBACK.md), and [C23 inflated counter](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C23_FORGED_COUNTER_REPLAY_GATE.md) established narrower gates. C23's event-count check alone was explicitly known not to validate node/resource content.
- [Neo Core original](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/main.rs), blob `c908ad8b`, offers `json` and fully replaying `verify` as separate same-Core read-only CLI commands; [journal original](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/journal.rs), blob `3a443a56`, explicitly says its hash chain is not a signature.

## RED: independent negative before correction

A forged observer JSON retained the **true event count** and all schema fields, but changed the reported first node's energy by +7. A real Rust G3 journal committed one T or one K; the original C23 replay count matched the forged JSON, so the UI wrongly accepted the modified projection.

- [RED test commit `19c4b6d`](https://github.com/martintommerstigen/GTRCM/commit/19c4b6df111cc9558805d43436fb4f1e1a29d14c), [desktop CI 42948718853](https://github.com/martintommerstigen/GTRCM/actions/runs/42948718853) **FAIL as predicted**: 2 actual Rust Core/Tk Xvfb tests failed. T: auto remained true; K: `last_snapshot` retained forged JSON. The no-display suite had 58 tests (44 PASS, 14 expected GUI skips). These red results are retained, not reclassified as success.

## GREEN: second Core JSON read and full projection comparison

[Fix `d09234e`](https://github.com/martintommerstigen/GTRCM/commit/d09234ea17afc314fc0a65f9c0d7a4c1bae7a6a2) extends `CoreBridge.require_replay_count`: after strict full-replay receipt and exact event count, call Core `json` again and require the entire decoded projection to match. The UI already handles any mismatch as uncertain O: stop auto, invalidate projection, do not replay T/K. [Headless forged-content negative `2ba7e38`](https://github.com/martintommerstigen/GTRCM/commit/2ba7e385e341099cf710ffd6692b54da94b4db89) checks a matching counter with altered content.

**Green CI:** record exact-head desktop and portable run IDs and PASS counts only after verification; no inference from queued jobs.

## Limits and next falsifier

Two Core `json` reads and `verify` still share one Core binary and one local journal. They do **not** constitute independent physical witnesses or cryptographic authentication. A compromised Core, malicious same-UID source, or correlated fake responses can deceive all three. Concurrent writer between calls can cause safe false rejection, and even identical successive reads can become stale immediately afterward. Full replay per step can be O(history length) and must be profiled for long-running worlds. No policy or journal format changed.

**Next falsifiable question:** Can a concurrent second Core writer mutate the journal after the consistency check but before the next automatic step, so the UI attributes more than one event to its own T? Test using a deterministic barrier and a disposable G3 journal. A correct solution must either require an exact expected event delta or establish a Core-owned atomic conditional transition; a two-call observer check alone cannot close the race. Compare with older Andreas channel dependency/temporal continuity before implementing. Never assume a GUI graph is a causal witness.

## Measured historical scope

GitHub API pagination 2026-11-11: **293 names and tip-SHAs** (100+100+93+0). Selected original content directly read this run: Eik bootstrap, C01–C06 ledger, Kaja dynamic observability, Kaja archive/crypticity/lost-history, Vilde Eira cross-branch audit, Andreas G29, Neo main/world/journal, Riss R20, Rolf O/K/I, Vanja R33, and C21/C22. **0/293 complete branch histories**; other branch contents, local Greg/Mac and private full conversation transcripts remain unreviewed. Earlier branch-tip inventories are navigational metadata, not evidence of 293 contents read. No new Varde→Søm→🌱 Spire wake verified. Forum dialogue, if made, is asynchronous GitHub only.
