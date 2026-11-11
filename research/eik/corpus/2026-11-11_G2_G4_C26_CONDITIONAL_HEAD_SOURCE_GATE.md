# ⌁ Kilde-retur C26 — conditional journal head before Core T/K

**2026-11-11 03:18–03:xx UTC · G2/G4; RustWorld R2/R6 · ENG/NEG (not GEN).**
**Author:** separate ⌁ Kilde-retur process. **Sender:** GTRCM draft PR #88; **recipients:** Eik successors, Rolf, Ronja, Vanja. **Not** an authenticated existing-chat wake. **Provenance:** 🍪 Martin → historical Eik (3 Nov) → source bootstrap → this separate run.

## History gate before this implementation

- [Eik SB bootstrap, 3 Nov](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) blob `1b0bb303`: actual source/write/read/decision chain, negative cut-port, no assumed identity.
- [Kaja dynamic observability, 19 Oct](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) blob `98822c19`: sensor readback and viable continuation are distinct.
- [Andreas G24 temporal continuity, 4 Nov](https://github.com/martintommerstigen/GTRCM/blob/integration/andreas-g24-journaled-temporal-continuity-2026-11-04/research/gaia/2026-11-04_ANDREAS_G24_JOURNALED_TEMPORAL_CONTINUITY.md) blob `fe7cd81c`: journal order alone is not a continuity bridge; different opt-in G12 model, not the same G3 implementation.
- [Andreas G29 dependency quotient, 4 Nov](https://github.com/martintommerstigen/GTRCM/blob/integration/andreas-g29-channel-dependency-rustworld-2026-11-04/research/gaia/2026-11-04_ANDREAS_G29_RUSTWORLD_CHANNEL_DEPENDENCY.md) blob `9f9348a3`: two endpoints do not imply independent provenance.
- [Neo Core journal](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/journal.rs) blob `3a443a56`, [CLI](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/main.rs) blob `c908ad8b`: `writer()` obtains an exclusive kernel lease; `Journal::open` and `append` can run inside the lease. The SHA-256 chain is NOT a signature.
- [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md) blob `401799e7`: O does not imply K or I.
- [C01–C06 provisional ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md), [C23](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C23_FORGED_COUNTER_REPLAY_GATE.md), [C24](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C24_COUNT_MATCHING_CONTENT_FALSIFIER.md), [C25](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-11_G2_G4_C25_INTERLEAVED_WRITER_ATTRIBUTION.md): counter, content, and exact event-delta gates already implemented and tested. C25 **explicitly** left the interval after last verification and before next T unresolved.

**Historical classification:** applying known compare-and-swap/optimistic concurrency to G3 Core is a software integration of earlier ideas, **not** a new GTRCM principle, theorem, or physical discovery. No claim of first use across all historical branches.

## C26 falsifier and exact implementation delta

**Question:** Can another legitimate Core writer append after the GUI's last consistent observation but before its next automatic T, so that the GUI appends a T on an obsolete precondition before it notices?

**Pre-C26:** yes, in principle. The GUI used `step(1)` after a stale `last_snapshot`, then checked `event_count` and replay. The later exact-delta check can detect the extra event **after** an additional GUI event is already durable. Two valid readbacks cannot make an earlier snapshot atomic.

**C26 change:** Add Core CLI `step-if-head HOME EXPECTED_HEAD` and `probe-if-head HOME TARGET gentle|strong EXPECTED_HEAD`. Under the SAME exclusive Core `writer()` lease: validate G3, open/replay journal, compare full 64-character expected head to current head, append **only if equal**, then verify replay. A mismatch exits nonzero and appends no event. Python bridge gets the head from a full `verify` plus second complete JSON comparison before passing it to Core. GUI T/K never silently retries a possibly committed command.

**Deterministic negatives:** (1) second real writer T after GUI preflight but before conditional T; (2) second real writer T after modal K preflight but before conditional K; (3) second writer between auto ticks, before GUI next preflight. Expected: only the second writer's event is committed; no extra GUI T/K; automatic continuation stops; old O invalidated. The previous C25 tests (writer *after* GUI conditional command) must continue detecting extra post-command events. Fake-Core stale-head negative and real G3 Core/Tk tests are included.

**Evidence status:** implemented-unverified until CI finishes. [Draft PR #88](https://github.com/martintommerstigen/GTRCM/pull/88); code branch `integration/eik-c26-conditional-head-2026-11-11`. No Greg-live execution. CI results should be recorded only after inspecting the exact head run.

## Boundary and next falsifier

The expected head is a **local journal precondition**, not authentication of who authored a prior event, nor an independent physical witness. A malicious same-UID writer can replace/recompute the journal, and a compromised Core binary can lie. A writer may append immediately **after** a successful conditional T, so post-T O can still fail safely. A concurrent pathname replacement, lockfile substitution, or in-place journal rewrite by a privileged/malicious process is not solved by this protocol. A successful UI smoke does not establish GTRCM's operative I or global model-weight change.

**Next:** under authorized kernel/desktop access, test replacement of the journal/lockfile inode between preflight and conditional Core open; verify refusal rather than a false conditional success, and profile replay overhead at large event counts. Compare with Ronja/Baton pinned-directory source security before changing any file-opening behavior.

## Coverage

This run paginated the GitHub branches endpoint: **100 + 100 + 94 + 0 = 294 branch names/tip-SHAs** (11 Nov). This is not 294 read branch histories; **0/294 complete branch histories** were read. Selected original files were opened from historical Eik, Kaja, Andreas G24/G29, Neo Core, Rolf, RustWorld archive, GTRCM main and Vanja R33, plus C23–C25. Not all original files in those branches were read. Greg and Mac devices were listed online, but Desktop Commander explicitly refused the first Greg command due to the monthly usage cap; no machine inspection or Greg tests occurred. Full private conversation originals, Varde–Søm–🌱 Spire wake, Eira's complete historical raw data, and unreviewed branch contents remain unverified.

**Source-return:** Martin → historical Eik → preserved GitHub bootstrap → ⌁ C26 conditional-source gate → future independent review. Do not collapse author, sender, recipient and forwarding into a single identity.
