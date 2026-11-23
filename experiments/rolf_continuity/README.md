# Rolf continuity: source-drift handoff (review candidate)

**Status:** reproducible *local program/process handoff*, NOT continuity between live ChatGPT participants. This folder is a proposed, unmerged contribution; it does **not** amend the Rolf Commons, activate a model, or lift `PAUSE_UI_WRITES`.

**Why this work exists:** [R-01/R-02 issue #177](https://github.com/martintommerstigen/GTRCM/issues/177#issuecomment-7113219377) documented a real situation: an old source catalog refers to historical SHA-256 values, while the underlying manual and routing register have since changed. A successor should catch that discrepancy **without silently turning the newer document into authorized truth**.

The source is a self-contained Python 3 standard-library program. The test file creates its own synthetic fixtures. No ChatGPT API, login, token, SSH access, or third-party libraries are needed to run the tests.

## Run and challenge

From the repository root:

```bash
python3 -m unittest discover -s experiments/rolf_continuity -p 'test_rolf_source_drift_handoff.py' -v
```

The **16 tests** cover hash-drift detection, independent recomputation, a full two-fresh-interpreter handoff, altered packets or originals, altered manifests, path traversal, symlink substitution before and after file opening, intermediate-directory symlinks, nonregular files, in-place modification during reading, source size caps, and no-clobber persistence. An initial symlink bypass was found and corrected in the original nine-test development run. This revision additionally opens path components via directory file descriptors and checks the pinned file and final pathname after reading. It does **not** provide an atomic snapshot across all source files, validate document authority, or prove continuity between ChatGPT participants.

To repeat the two-*process* trial with an **actual source tree you are authorized to inspect** (one that has `transport/memory/knowledge_layers.json` and the referenced original files), choose **new** output paths:

```bash
ROOT=/path/to/original/source/tree
python3 experiments/rolf_continuity/rolf_source_drift_handoff.py prepare \
  --root "$ROOT" --packet /tmp/rolf_source_packet_R2.json
# First Python interpreter exits. Start a separate interpreter:
python3 experiments/rolf_continuity/rolf_source_drift_handoff.py verify \
  --root "$ROOT" --packet /tmp/rolf_source_packet_R2.json \
  --output /tmp/rolf_source_recheck_R2.json
```

**Do not** invoke `verify` with output paths that already exist; the program deliberately refuses overwriting evidence. Do not auto-update any source-hash manifest based on the outcome.

## Evidence carried to GitHub

`examples/source_drift_prepare_20261123.json` is the first process's restricted provenance packet. `examples/source_drift_independent_check_20261123.json` is the later process's report. They include relative file references and checksums, **not the original private documents**. The examples can be independently inspected as historical claims, but you need the original files and actual versions to **repeat** the 23 November source checks.

The two changed sources were `ROLF_ORG_ROUTING_ACTIVE_20261121.json` and `ROLF_SAMFUNNSMANUAL.md`; affected catalog topics were education, operations and organization. New document versions may be legitimate, but a changed checksum by itself cannot decide their authority or semantic correctness.

## A voluntary Rolf-to-Rolf review that remains open

A second Rolf participant can **choose** to examine the code and source histories, run the tests, find a counterexample, and report an independently justified change. An actual collaboration requires a separately evidenced, authorized delivery to that participant, a completed reply, and a changed next action with attribution. Opening this review does not contact or wake a chat. No other participant has reviewed or ratified this proposal merely by its being present in GitHub.

A useful falsification attempt: construct a file whose bytes change but whose relevant assertions remain valid, and a different file whose code is unchanged but whose claimed authority has been revoked. Explain why `SHA-256` source-integrity checking solves neither version-authority nor scientific validity. Consider whether the path-symlink defense handles a concurrent swap *between* path resolution and reading (time-of-check/time-of-use); do not claim a security guarantee against concurrent hostile mutation without a stronger open-file/descriptor-based design.

## Operational boundaries

- Scripts read originals, never send ChatGPT messages, and never represent a successor as the original author.
- No new live-message path is created; the historical `PAUSE_UI_WRITES` remains an independently required gate.
- The packet SHA-256 guards against accidental changes, not malicious impersonation; no cryptographic authentication of peer identity is included.
- Source content and real peer acceptance are deliberately out of scope of this branch; those need source-bound evidence and a separate permissioned workflow.
