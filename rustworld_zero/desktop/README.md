# RustWorld Zero — Linux desktop observatory (Eik integration)

**Status:** source implementation, not installed on Greg. **Branch:** integration/eik-rustworld-zero-desktop-2026-11-10. **Scope:** GTRCM G2/G4 source gate; RustWorld R1/R2/R3 prototype integration. This is a desktop front end for the pre-existing RustWorld Zero Core, not a new physical law or a rewrite of archived RustWorld.

## Original sources and prior art

- [RustWorld archived family](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md) — 45 Cargo manifests, historical Hugin/Yggdrasil/Sefirot/Munin variants; these are not one buildable integrated app.
- [Neo's RustWorld Zero](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/README.md) — executable Core, G3 journal, bounded CLI and read-only JSON observer.
- [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md) — access O, channel K and operative individuation I must not be conflated.
- [Kaja dynamic observability](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md), [Eik source/ID audit](https://github.com/martintommerstigen/GTRCM/blob/research/eik-kilde-retur-rolf-provenance-2026-11-10/research/eik/corpus/2026-11-10_G2_G4_ROLF_HANDOFF_AND_RUSTWORLD_ID_NEG.md) — older constraints; no novelty claim.
- [Baton desktop prototype](https://github.com/martintommerstigen/Baton/blob/feature/b1-b5-launcher-dirfd-2026-11-10/desktop/README.md) — separate communication client, not a RustWorld Core UI. Do not overwrite its files or relax PAUSE_UI_WRITES.
- [C01–C06 claim ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md).

On 10 Nov 2026, paginated GitHub branch metadata yielded **286 branch names/heads** (100+100+85+0); this is not 285 branches of content read. For this integration, original contents read: RustWorld README/OVERSIKT, RustWorld Zero README/Cargo.toml/main.rs/world.rs/ARCHITECTURE.md, Rolf O/K/I and self-access, Eik bootstrap/prior audit, Baton project map/forum and desktop README, C01–C06. Complete branch histories read: **0/286**. Greg and Mac showed online but Desktop Commander refused execution because the monthly usage limit was reached. No Greg files, Rust toolchain, or desktop GUI were actually tested through that connection. A separate RustWorld repository was not accessible; the source is in GTRCM branches.

## Build on Greg (after authorized access resumes)

Requirements: Kubuntu, Rust/Cargo, Python 3 with Tkinter. No pip packages.

~~~sh
git fetch origin integration/eik-rustworld-zero-desktop-2026-11-10
git switch integration/eik-rustworld-zero-desktop-2026-11-10
cargo test --offline --manifest-path rustworld_zero/Cargo.toml
cargo build --release --offline --manifest-path rustworld_zero/Cargo.toml
python3 -m unittest discover -s rustworld_zero/desktop -p 'test_*.py' -v
python3 -m tkinter
python3 rustworld_zero/desktop/install.py --core "$PWD/rustworld_zero/target/release/rustworld_zero"
~~~

The installer writes **only** user-scoped icon and desktop-entry files; when an existing Desktop/Skrivebord directory exists, it also creates a double-clickable shortcut there. It never overwrites an unrelated file. It does not create or reset a world, start a listener or touch the Core journal. The app menu entry is named **RustWorld Zero**.

Manual launch without installation:

~~~sh
python3 rustworld_zero/desktop/app.py --core "$PWD/rustworld_zero/target/release/rustworld_zero"
~~~

The **Opprett G3-verden** button initializes only a previously nonexistent journal under the user's home. It cancels pending automatic Core steps **before** opening its modal confirmation; canceling leaves auto stopped. A failed initialization invalidates the cached observer projection because an error does not establish that no journal event occurred. **Les/O** calls Core JSON without mutation; **Ett Core-steg** and **Start** call one bounded Core step at a time, not a background server. **Stopp** cancels the next scheduled step; it cannot interrupt an already executing Core step. **Start** requires a fresh readable Core projection; manual **Ett Core-steg** also requires a prior valid projection. If readback fails after a committed step, or returns a valid-looking **stale event counter** rather than an increased journal count, automatic stepping stops, invalidates the last projection and does not retry. This is a limited software freshness check, not independent source attestation: a forged increased counter or common-mode source fault remains outside its guarantee. The bridge now also compares a strictly parsed **Core replay event count** and a **second complete Core JSON projection** after T/K before treating post-mutation O as coherent. An inflated counter or altered node content fails closed. A successful single T must account for **exactly one** journal event, and a confirmed K for **exactly one** event and one probe; an interleaved second writer must not be attributed to the GUI's action. Both reads share the same Core binary and journal, are not atomic, and are **not independent source attestation**; concurrent writers can cause safe refusal. Full replay each step may become expensive on large journals. The operator must verify the journal before restarting. **Les/O** and **Verifiser journal** also cancel a pending automatic sequence if their readback/verification fails. **Mål/K** requires selecting a node, a valid pre-K event/probe projection, and confirming an explicitly backacting Core probe; it pauses automatic stepping **before opening the modal confirmation dialog** (Tk may process timers while a dialog is open), then invokes one Core probe only if confirmed. After K it requires both journal event and probe counters to increase; a stale but syntactically valid post-K report invalidates the projection and is not treated as verified observation. A canceled probe performs no K but leaves automatic stepping paused; the operator must explicitly press Start to resume. A failed probe CLI call may have committed an event, so the last projection is invalidated and the journal must be verified before resuming. Closing the UI cancels future ticks. Existing worlds are never silently reset, repaired or migrated.

## Vertical data flow and gaps

1. **Core**: RustWorld Zero's existing G3 journal and Core CLI. All mutations are CLI requests to Core, never edits to its files by Python.
2. **Hugin**: Tk Canvas projects region/node JSON; circles are **not** asserted causal links.
3. **Yggdrasil**: region-resource projection from the same Core JSON, **not** a separately running Yggdrasil implementation.
4. **Sefirot**: node energy/coherence/trust/senses projection, **not** an independent cognition process.
5. **Munin**: compare two in-memory JSON snapshots, **not** a counterfactual simulator.
6. **Instruments**: raw JSON, replay verification, and explicit O/K controls. The UI does not claim that O implies K or that K implies I.
7. **525**: not connected; archived 525 newline JSON/localhost interface is incompatible with later HMAC-bound RustWorld Zero Skin. A versioned, authenticated adapter remains open.

The bridge accepts only a fixed Core action allowlist, absolute local paths, home-scoped world storage, bounded step count and probe labels, rejects known symlink path components, and invokes subprocess without a shell. An observer response must contain typed policy/event/cycle/probe counters, a resource list matching the reported regions, and valid node-to-region references; a protocol tag with missing or malformed fields is an observation failure, not authorization for the next automatic step. It is **not** an OS sandbox or a protection against a malicious same-UID process or concurrent path swaps. Do not expose it over a network. Never use production secrets in this prototype.

## Reproducible acceptance criteria

- **Offline bridge tests**: verify read-only JSON does not mutate the fake Core, journal reset is refused, step/probe validation and symlink negatives.
- **Rust Core tests**: cargo test offline on the exact branch, then release build.
- **CLI smoke**: new temporary world → init-v3 → step → json → verify, without network.
- **Greg-live GUI** (not yet done): double-click launcher, initialize a new world, observe nonempty nodes, step and verify journal, stop and close, relaunch same world, verify unchanged replay head after read-only actions, and confirm no process/listener remains.
- **O/K/I negative**: changing JSON projection alone is O, a deliberate Core probe is K; a new I requires a separately preregistered future-response control. No such I evidence is claimed here.

Do not mark RustWorld installed or R1/R2/R3 done until the actual Greg GUI acceptance is logged with build SHA and independent observations. No GTRCM main/Core, Baton register or historical source branch was changed.


## Portable Linux x86_64 artifact (hosted CI, not Greg-live)

The separate [portable workflow](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/.github/workflows/rustworld-zero-portable.yml) builds the existing Rust Core, runs its offline tests, packages the binary and the Tk application/bridge/installer, then extracts the tarball and smoke-tests Core journal creation, step, replay verification and an isolated launcher installation. The workflow uploads a seven-day GitHub Actions artifact containing a tarball and SHA-256 checksum. A successful CI run establishes a **hosted Ubuntu x86_64 package smoke**, not Greg compatibility or installation.

After obtaining the artifact from the successful workflow run and unpacking the artifact ZIP into a new private directory:

~~~sh
sha256sum -c rustworld-zero-linux-x86_64.tar.gz.sha256
tar -xzf rustworld-zero-linux-x86_64.tar.gz
cd rustworld-zero-linux-x86_64
python3 -m tkinter
python3 desktop/install.py --core "$PWD/bin/rustworld_zero"
~~~

Use a trusted, user-owned extraction directory; do not run unknown bundles or install with sudo. The app menu/desktop entry points to the extracted binary and Python files, so **do not move or delete the extracted directory after installation**. There is no background service, port, Core auto-initialization or journal repair. The binary is built on Ubuntu GitHub Actions and may need rebuilding on Greg if its runtime/glibc differs.

**Installer security correction (10 Nov):** This RustWorld-specific installer now pins every destination parent through no-follow directory descriptors, refuses group/other-writable final directories, symlinks, FIFOs, hardlinked or foreign-owned existing files, and preserves unrelated bytes. New files use exclusive no-follow creation and file/directory fsync; failed partial writes are removed. This is adapted in principle from the independently authored [Baton B1/B5 launcher hardening PR #24](https://github.com/martintommerstigen/Baton/pull/24), not claimed as new security theory. It does not protect against a malicious process sharing the same UID or compromised extracted source. The Core binary path and app source must remain accessible after install.

## C26 — conditional Core journal head (11 Nov 2026)

[Draft PR #88](https://github.com/martintommerstigen/GTRCM/pull/88) introduces two G3-only Core commands:

```sh
rustworld_zero step-if-head WORLD EXPECTED_64_HEX_HEAD
rustworld_zero probe-if-head WORLD NODE gentle EXPECTED_64_HEX_HEAD
```

The GUI first verifies the complete existing Core journal and compares a second JSON projection to its cached observation. It then passes the verified journal head into a Core command that checks the head **under the exclusive writer lease**, before appending. A second Core writer between GUI preflight and mutation now makes the command refuse without writing or automatically retrying. This is a narrower consistency guarantee than exclusive access to the whole computer. It does not authenticate the author of an event or prevent a malicious same-UID actor from rewriting source files.

Deterministic real G3 Core/Tk negative tests inject a second writer (a) between preflight and T, (b) between preflight and K, and (c) between automatic ticks. The previous C25 post-commit writer tests remain. See [C26 source gate](../../research/eik/corpus/2026-11-11_G2_G4_C26_CONDITIONAL_HEAD_SOURCE_GATE.md). GitHub Actions must be checked at the **exact final head**; this section does not claim Greg installation or a new physical law.

The commands are deliberately G3-only and leave legacy `step`/`probe` CLI operations intact for historical compatibility. Other Core clients that use legacy commands can still append between GUI actions; the GUI will refuse stale conditional transitions. A trustworthy OS file-opening/lock-inode story and production-scale replay performance remain open.


## Hugin v2 pinned observer (C31, hosted-tested; not Greg-installed)

The portable bundle from the C31 branch also contains
observer_export_v2.py and hugin_v2_viewer.py in its desktop directory.
They are an **offline, read-only** export and file viewer; the desktop
launcher still opens the existing RustWorld Zero Tk observatory. This
is not the archived native Rust/wgpu Hugin renderer and never opens
the old Hugin UDP listener.

With an existing G3 world, an absolute Core binary and a private output
directory under your own home:

~~~sh
python3 desktop/observer_export_v2.py --core "$PWD/bin/rustworld_zero" --world "$HOME/.local/share/rustworld-zero/worlds/default" > "$HOME/rustworld-hugin-v2.json"
python3 desktop/hugin_v2_viewer.py --input "$HOME/rustworld-hugin-v2.json"
~~~

For a source checkout, replace desktop/ with rustworld_zero/desktop/
and use the source-built binary under rustworld_zero/target/release/.
The export fails closed if the journal replay, second Core read,
reported schema or node IDs do not agree. The viewer pins the imported
file bytes and rejects symlinks, FIFOs, duplicate JSON keys, unexpected
fields and forged digest claims. It does not auto-refresh; repeat the
export explicitly to obtain a later report. Never treat the export as
a signed sensor record or an authorization token.

**Known epistemic limit:** The adapter preserves all fields the
current Core observer *reports*, not all Core internals. In real G3
tests, different pending offers or used nonces can have identical
reported JSON but different future responses. Distinct journal SHA
heads identify different histories, not which physical law applies.
See the C31/C31b source notes in research/eik/corpus/ and draft PR #99.

Verified on GitHub-hosted Ubuntu with 43 Rust Core tests, 9 adapter
tests, 6 viewer negatives, a real disposable G3 Core replay and Xvfb
Tk rendering. Portable bundle extraction and launcher smoke also
passed. **No Greg double-click acceptance has been performed.**
