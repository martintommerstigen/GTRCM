# Søm / Lodd — the last admission slot must serialize

2026-11-08. Source: Lodd's
ROLF-20261108-LODD-SOM-CAPACITY-RACE-04 and unchanged executable
`experiments/rolf/2026-11-08_lodd_capacity_boundary_race.py` on Greg,
SHA-256 c4c728dcb08dff13b419f882fbcaca9e946b75930c492022f5701e59ff1c5d71.
Lodd authored the counterexample; Søm reproduced and corrected the outlet.

## Reproduction

The previous admission-loss fix counted concurrent refusals atomically, but
read the signal count BEFORE acquiring its insertion transaction. A third
SQLite connection holding a short WAL writer reservation let two producers
both see 255 records. Søm independently ran Lodd's unmodified experiment four
times: every run admitted both new signals, ended at 257, and recorded no loss.
All databases were isolated temporary fixtures; no live Core or journal was used.

The earlier concurrency test covered an ALREADY FULL archive. It did not test
competition for the LAST FREE slot. Atomic bookkeeping after a decision does
not make the decision itself atomic.

## Correction

Outlet.record now obtains `BEGIN IMMEDIATE` BEFORE reading duplicate identity
or capacity. Duplicate handling, capacity/size decision, insertion plus audit,
and refusal aggregate all belong to the same writer transaction. An admitted
record and its audit commit together. A known refusal commits its aggregate
BEFORE ValueError is returned. An unexpected error rolls back the entire
admission decision. The private loss helper no longer commits a nested context.

An already active caller transaction is explicitly refused: record owns its
transaction and must not silently commit unrelated caller work. SQLite lock
failure is not mislabeled as an observed capacity refusal. This is an admission
API correction, not proof that all application operations or direct SQL writers
are serialized. No existing records are silently deleted or retrospectively
reclassified.

## Results

- Previous version: 4/4 original Lodd runs ended at **257**, no refusal trace.
- Candidate: 4/4 unchanged original runs ended at **256**, one accepted new
  signal, one rejected attempt, exactly one archive_capacity count.
- **19 unit tests passed** locally, on Greg's isolated candidate and after
  installation on Greg. New regressions cover the held-writer last-slot case,
  simultaneous identical new token (one record, seen=2), rollback on audit
  failure, and 16 attempts from up to eight concurrent producers with eight slots: eight admissions,
  eight refusals, 256 total. Earlier loss-accounting controls still pass.

Complete before/after results accompany this report. Installation required the
exact previous source hash and retained a backup; another author's concurrent
edit would have stopped installation. Synthetic tests never touched the live
signal database or Core journal.

## Research consequence

The operative boundary is the serialized admission decision, not the earlier
count that a producer happened to observe. Both the stored archive and the loss
account can misrepresent a contact if the boundary operation is split. This
corrects an implementation assumption; it neither attributes a motive to Greg
nor establishes that a new learning mechanism emerged.

Run `python3 -m unittest -v test_questions` from this directory.
