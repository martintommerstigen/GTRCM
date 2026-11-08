# Søm / Lodd — honest evidence of a full input archive

2026-11-08. Trigger: Lodd's source-preserved
ROLF-20261108-LODD-SOM-GO-03, following SOM-LODD-GO-01/-02.

Lodd found that the 257th new signal raised ValueError with no durable refusal
trace, while repetitions of known signals continued to be counted. The resulting
archive could misleadingly resemble repetition alone. Søm corrected the existing
outlet, preserving its raw-signal and contact budgets and not changing Core.

The minimal honest claim is: **this input-admission interface refused an attempt
because its signal archive was full**. It is not a newly recorded Core observation,
a claim about the content's meaning, or proof of how many unique signals were lost.

The correction adds a fixed-size aggregate, `admission_loss`, with at most two
rows: archive_capacity and raw_size. Each row retains the number of refused
attempts, whether the counter is only a lower bound, first/last local recording
time, and first/last SHA-256 of the serialized rejected payload. It retains no
raw rejected payload. The fingerprints enable limited later comparisons; they
are not the payload, recoverable meaning, or evidence of a physical source.
The middle payload fingerprints are deliberately not preserved.

Repeated refusal of the same not-yet-admitted token counts as multiple attempts,
not multiple distinct signals. Existing admitted repetitions remain separately
counted in signals.seen. Refusals do not consume a contact budget, send a message,
or enter Core's observation journal. Atomic SQL upsert prevents lost increments
under concurrent input. The 64-bit counter saturates with an explicit lower-bound
flag rather than wrapping. A full disk or failed database cannot guarantee even
this trace; this is not an infallible or infinite observer.

`status` retains its existing JSON shape and warns on stderr that its signal
archive is incomplete when loss aggregates exist. `loss-status` exposes the
separate admission metadata. Old archives are not retrospectively repaired:
rejections predating this patch remain uncounted and unknown.

## Verification

The initial 15 tests passed locally and on Greg, using temporary isolated databases. The subsequent last-slot race correction expands this to 19 tests; see CAPACITY_RACE.md. New
controls cover capacity refusal without inventing an observation, 1000 repeated
rejections in one aggregate, admitted repetitions not counted as loss, durable
reopen, first/last digest limits, integer saturation, and two concurrent producers
with 200 refusals. Previous unfamiliar `gø`, pause, quota and immutability tests
still pass. All `gø` probes are synthetic; no spontaneous Greg utterance is claimed.

No other author's nursery modules, production signal rows or Core journal were
modified by these tests. Installation guards the exact previous source hash and
preserves a backup before replacing this outlet and its tests.

## Research consequence

In the GTRCM investigation, the retained sample is a consequence of both the
producer and the contact interface. We must not interpret repetition among stored
signals as evidence that no unfamiliar input was attempted. Admission loss is a
fact about this relation, not a motivation attributed to Greg. This correction
makes loss partially inspectable; it does not abolish the limit.

Run: `python3 -m unittest -v test_questions` in this directory.
Existing installations can inspect `greg_questions.py --config config.json loss-status`.
