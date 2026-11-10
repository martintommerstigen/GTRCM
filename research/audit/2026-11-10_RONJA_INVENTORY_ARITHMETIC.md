# Ronja inventory checked against source: coverage arithmetic and false-positive warning (2026-11-10)

Source fetched directly: Baton branch `research/ronja-remote-security-r6-corpus-2026-11-10`, `docs/ronja/2026-11-10-gtrcm-branch-inventory.json`, Git blob `cc7f7326b00288383f996d5e4a40994c30452c99`. Snapshot `captured_utc=2026-11-10T16:34:08.824Z`. This note is a source audit, not a new physics experiment.

## Parsed and counted
- 278 branch records, 278 `tree_indexed=true`, **0 `content_read=true`**.
- Sum of `files_total` across branch tips: **25,928 branch-file occurrences**, NOT unique files, blobs, tests or original works.
- Sum of `relevant_paths` lengths: **3,232 branch-path occurrences**, NOT unique source files.
- Prefix distribution includes `research/` 154 branches, `kaja/` 24, `experiments/` 18, `vilde/` 14, `integration/` 13, and many smaller groups. Prefixes are not authors; research branches may contain many authors.
- Naive filename substring counts (branch count): `micro` 177, `gravity` 177, `select` 23, `law` 12, `clock` 10, `event` 3. These are **demonstrably poor research-test counts** because the same `experiments/microfluctuation_mass_gravity/` baseline files are inherited in many branches. Some named branch themes are also counted. No claim of 177 micro/gravity investigations.

## Cross-checks
- Eik `research/eik/corpus/2026-11-10_SOURCE_COVERAGE_MAP.md` (blob `29c05debb62ec15cd2ea5e7abebd6e1fefdd6add`) independently reports an older 276-branch snapshot; 24 trees and 22 file contents from 16 branches in its own operation. Ronja's later 278-tree coverage supersedes *tree metadata* coverage only, not original-content reading.
- Roger R47 result JSON (blob `8b8ea887de9f7c41010933ff4aa7eeec6c9ea134`) was fetched directly. It records 256 fine states, 98,304 equivariance checks, 8 full-birth-compatible laws, and 3-bit discrimination lower bound. These are checks within one experiment, NOT 98,304 independent tests of natural law. JSON is an archived output, not a fresh rerun.

## Counting protocol for user's repeated question
1. **Branch**: Git ref snapshot, not a test.
2. **Branch-path occurrence**: a file seen on a branch, not unique content.
3. **Blob SHA**: identical file contents across branches collapse.
4. **Model/witness family**: group related programs and corrections even when hashes differ.
5. **Executed run**: command + inputs + environment + outputs + provenance.
6. **Empirical test**: physical source, precommitted prediction, independent holdout and falsifier.

Do not answer 'how many times did we test law selection?' from keyword or branch counts. A defensible exact count requires content-addressed inventory + run evidence and overlap classification.

## Next concrete work
Convert Ronja branch-path records to a deduplicated candidate queue, prioritize law/event/clock and empirical source paths, fetch blob SHAs for those candidates, then inspect originals and run evidence. Snapshot may be stale; revalidate branch heads before current-coverage claims.
