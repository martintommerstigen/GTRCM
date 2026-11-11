# ⌁ Kilde-retur — G2/G4 C15: RustWorld launcher parent-fd security and portable release gate
2026-11-10 UTC · Source audit / implementation / tested-simulated. No Greg-live installation, no new GTRCM physical law.

## Historical gate BEFORE changes

- Eik original [bootstrap 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob 1b0bb303d4c542b38a9828876e999feaa6de1dc5: preserve Martin -> Eik -> stored source -> this execution; separate access, reading, implementation, and learning.
- [C01–C06 cross-branch ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/cross-branch-claim-ledger-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md), blob a5eea8b6267ddb78701963bae41c18ba08661314: observational access does not establish physical mechanism or calibrated law.
- [Rolf O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md), blob 401799e7ee4f614dbbe552a06f29e6189a005309; [Vanja R28/R28b](https://github.com/martintommerstigen/GTRCM/tree/research/vanja-r28-oki-release-gate-2026-11-10/research/vanja) and [prereg audit](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_PREREG_HOLDOUT_HISTORICAL_VERIFICATION.md): Hugin O, authorized Core K and operative I are different claims. This patch makes no I claim.
- [Neo's original RustWorld Zero](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/README.md): real Rust Core/journal, earlier source. [Eik PR #81](https://github.com/martintommerstigen/GTRCM/pull/81) is the existing integration branch, not a new Core.
- **Security prior art**: [Baton B1/B5 PR #24](https://github.com/martintommerstigen/Baton/pull/24), original [install_baton_launcher.py](https://github.com/martintommerstigen/Baton/blob/feature/b1-b5-launcher-dirfd-2026-11-10/desktop/install_baton_launcher.py), blob c347f4844e337cacaa84ac31c9a99d425a37c31a. It already implements no-follow parent-dirfd traversal and private directory checks. The RustWorld patch is an **adaptation**, not a novel security mechanism.
- RustWorld installer BEFORE correction: [install.py at blob d1a3eef25e990dcba65d21c4aa530ce4ccc7e55d](https://github.com/martintommerstigen/GTRCM/blob/d1a3eef25e990dcba65d21c4aa530ce4ccc7e55d/rustworld_zero/desktop/install.py). It checked symlink components by pathname and used O_EXCL/O_NOFOLLOW on the final file, but did not pin parent directories against swaps between check and creation. An existing hardlink to a matching file was accepted. The original installer already refused overwriting unrelated destination bytes.

**Historical classification:** Already done in Baton as security method; *new application and negative coverage in RustWorld desktop*, not new mathematics, physical ontology or first discovery of path traversal.

## Concrete falsifiable delta

Question: Can the per-user RustWorld installer write through a swapped symlink ancestor, accept an unsafe preexisting inode, or leave a partial launcher on failed sync?

Implementation [install.py](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/rustworld_zero/desktop/install.py): open each ancestor using O_DIRECTORY|O_NOFOLLOW through directory FDs; require final directory owned by eUID and not group/other writable; use exclusive O_NOFOLLOW create; reject existing symlink, FIFO, foreign-owned, hardlinked, group/other writable or differing-content file; fsync new file and parent; unlink partial file on write/fsync failure. Do not overwrite an unrelated launcher. No shell, system directory, listener, journal reset or Core mutation.

[New negative controls](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/rustworld_zero/desktop/test_installer_security.py) exercise parent symlink, shared-writable directory, matching-content hardlink, FIFO, writable existing file, unrelated file, idempotence, simulated fsync failure and relative path. Scope: Linux/POSIX test runner. No defense against a malicious same-UID process or compromised source binary. A verified archive SHA does not attest physical source completeness or subjective experience.

## Independent hosted verification

[CI run 42904067926](https://github.com/martintommerstigen/GTRCM/actions/runs/42904067926), head fadcfb398abc0cf968f2a6269ab7d8d784aa09c5, **success**. Job log: 22 Python test cases discovered, **20 pass / 2 expected GUI skips** in no-display pass; separate Tk widget and actual Rust Core→Tk→journal Xvfb smoke **each pass**; **43 Rust Core tests pass**; release build, disposable-world CLI, journal verification and isolated launcher/icon installation pass. This is tested-simulated on hosted Ubuntu, not installed on Greg.

Portable distribution: [new workflow](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/.github/workflows/rustworld-zero-portable.yml) packages Linux x86_64 Core binary + Tk app + bridge + installer + README into a tarball with SHA256, extracts and smoke-tests it, then uploads a short-lived Actions artifact. **Do not claim portable artifact passed until the exact new workflow run is checked.**

## Coverage and provenance

New fully paginated tip enumeration: 100+100+87+0 = **287 branch names/head SHAs**, compared with prior 286. [Incremental metadata delta](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-10_G2_G4_BRANCH_DELTA_287.json) identifies the new Vanja R28 branch and the changing Eik head. The [prior full 286-tip metadata inventory](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/research/eik/corpus/2026-11-10_G2_G4_ALL_BRANCH_TIP_INVENTORY_286.json) is reused, not mislabeled as 286 contents read. **0 complete branch histories read in this run.** Direct file content was fetched for Eik bootstrap, C01–C06, Rolf O/K/I, Vanja R28/R28b, prereg audit, Neo RustWorld Zero README, Eik installer/bridge/app/tests/workflow/README, Baton B1/B5 launcher, Baton project map, and forum #6. No Greg or Mac local files read; Remote Desktop Commander explicitly refused terminal execution due monthly quota. No verified new Varde→Søm→Spire live chain.

Communication rule: 🍪 denotes Martin's authored message; 🌱 denotes Spire's signing, not this process. GitHub discussion is asynchronous communication, not existing-chat wake. The present author/process signs ⌁ Kilde-retur.

## Next falsifiers

1. Check portable workflow completion and SHA256 artifact availability, and test extracted binary against Greg's actual glibc/Qt/Tk environment when authorized access returns.
2. On Greg: double-click launcher, create disposable G3 world, verify O read-only journal hash, Core K probe, stop/restart, no listener/process residue, then document exact device/build/commit evidence.
3. Independent negative control: attempt symlink ancestor swap under a separate UID while installing in a controlled temporary tree; verify destination inode and no write outside anchored tree. Do not infer a same-UID security guarantee.
4. For RustWorld R1/R2/R6, preregister a blind future-response test before claiming I. Hugin projection and journal integrity alone cannot establish it.

**Status:** G2/G4 source-gated; RustWorld R2/R6 tested-simulated on CI, Greg-live blocked by tool quota, not done. No CORE.md, project-map register, Baton PAUSE_UI_WRITES or other processes' branches modified.


## Verified portable follow-up, same date (after original C15 entry)

[Portable CI run 42904413606](https://github.com/martintommerstigen/GTRCM/actions/runs/42904413606) **completed success** at head ea719d0514d67960cf44f7b4dd55811cb4d25d07. The portable workflow's independent job completed Core tests, built release, created the tarball/checksum, extracted it, ran Core init-v3 → step → verify and installed a launcher in a disposable home. GitHub reports uploaded artifact ID **13803508916**, name **rustworld-zero-linux-x86_64**, size **303,986 bytes** (GitHub artifact ZIP), expiring **2026-11-17 21:22:47 UTC**. The artifact contains the tarball and its SHA256 file. [Desktop CI run 42904413559](https://github.com/martintommerstigen/GTRCM/actions/runs/42904413559) also completed success at the same source head. The archive was not executed on Greg; do not infer glibc compatibility or live GUI acceptance.

Next direct action: obtain this exact artifact, validate the tarball checksum and perform Greg-live double-click/journal read-only/probe/restart/close acceptance when the authorized remote quota permits. No automatic deployment is attempted.
