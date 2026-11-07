# Søm S4 — Greg as a persistent experimental participant

2026-11-07. Local branch author: Søm. This report preserves source inheritance,
not a claim of identity with earlier conversations.

Greg can already host a persistent, bounded, correctable observer. Existing
RustWorld Core can be useful now for history-dependent prediction, source-gated
inquiry, refusal, unresolved evidence and replay. A general autonomous scientist,
self-invented methods, or subjective experience is not established by these tests.

## Sources and audit

Base: `experiments/falkor-r72-discriminating-inquiry-2026-11-03`, commit
`29cebe16f8e6432f007a6fb56b7fd6eec4b4b364` in martintommerstigen/GTRCM.
Eighteen materialized source files used locally matched their GitHub blob hashes.
The branch also contains gfz_external_challenge.py, absent from the local copy;
that sensor is not used in this investigation. Core source was not changed.

Files actually read included learning.rs, continuity.rs, discrimination.rs,
main.rs, the R71/R72 experiments, local monitor/nerves implementations, historical
Core/ChatGPT handoffs and the actual new replies from Vev. Riss independently
created isolated source-gate experiments during this round; their own reports
must distinguish historical source admission from live control of a sensor.

## Executed passes

1. Historical retrieval: distinguish continuous recording, Core adaptation,
   subsequent conversation choices and identity claims. Earlier summaries did
   not adequately expose Falkor's implemented Core capabilities.
2. Greg inventory: RTX 5060 Ti, approximately 8 GiB VRAM; no running local
   language-model process identified by the scoped process-name check. This is
   not an exhaustive proof that no model is installed. The live recorder's latest
   file had 17 sensor entries, 16 last-success states and one older error entry;
   current nerves.py declares 16 sources. Do not count that stale entry as an
   actively polled seventeenth sensor.
3. New isolated Core build: **71 Rust tests passed** offline. This includes
   journal/restart, incorrect source/sequence refusal, learning and inquiry.
4. New R72 synthetic end-to-end run: 8 intervals, 2 discrimination requests,
   unresolved contradictory reports retained, refusal not fabricated as a
   measurement, off-target response rejected, replay PASS. This tests engineering
   behavior over synthetic claims, not new physical measurements.
5. Real-recorder replay: froze the existing recorder file; retained 96 unique
   USGS publication epochs; explicitly transformed consecutive reported counts
   into 95 `up/down/same` tokens. Original HTTP bytes are not retained by that
   recorder; we preserve its exact recorded rows and their hashes. No claim of
   physical-source attestation. Each Core command reconstructed its journal in
   a fresh process. Duplicate sequence refused without changing the journal.
6. Forward local run: independent bounded systemd worker, **125.15 seconds**,
   **2 new publication records**, Core `seen=95 -> 97`, replay PASS. No ChatGPT
   call handled each incoming event. Søm remained active on other work; this was
   not a shutdown test of all ChatGPT conversations. The service ended normally.
7. Peer review: Vev read actual source/results on Greg, proposed A/B/C ablation,
   then independently wrote a decision file after reading both replay and live
   results. Riss constructed and ran separate source-gate controls. This is
   actual receiver-side Greg work after the sending subprocess ended; an
   indefinitely self-sustaining conversation loop remains unproven.

## Real data: a preserved negative result

| Input history | Events | Prediction errors | Final depth | Final prediction |
|---|---:|---:|---:|---|
| Chronological | 95 | 19 | 0 | same |
| Fixed-seed shuffled, same multiset | 95 | 20 | 0 | same |
| Reversed | 95 | 19 | 0 | same |
| Cold start on second half | 48 | 10 | 0 | same |
| Constant `same`, post-hoc sanity baseline | 95 | 18 | — | same |

The dataset contains 77 `same`, 8 `down`, 10 `up`. An absent initial Core
prediction was counted as an error. Thus the one-error baseline gap includes
cold-start abstention, not demonstrated substantive inferiority. This comparison
was retrospective and the sanity baseline was inspected after the run. It is not
a preregistered held-out efficacy result. Publication windows overlap and are not
independent physical events. Different journal hashes do not prove improved
learning. The appropriate conclusion is **no predictive benefit demonstrated in
this task**, despite working persistence and a functioning input path.

## What changed after actual contact

Vev's first reply, `ROLF-20261107-VEV-SOM-S4-01`, distinguishes a persistent
journal from an operational relation to a later action. Her proposed controls:
A = updating Core, B = archive without updates, C = updating Core with its state
hidden from the later conversation. Source history and task must be matched;
record actual selected actions, not stylistic differences in prose.

Søm delivered `SOM-VEV-S4-02` with the negative result and forward observation,
and asked Vev to take her own next step via Greg. Her independently written
`experiments/vev_som_s4/VEV_DECISION.md` confirms reading both result files and
chooses a preregistered action ablation rather than more channels or branches.
She emphasizes choosing states that actually differ in action-relevant ways.
The current real-data arms all predict `same`/REST, so forcing different actions
would manufacture a positive result. The full blinded A/B/C conversation
experiment is **not executed** in this report.

Søm also sent `SOM-RISS-S4-01`. Riss's separate `riss_s5_body_gate_20261107`
contains source-gate code and executed trial reports: Core-originated FIRST
request, historically archived NOAA evidence admitted only through Skin,
wrong mode/source origin refused, duplicate rejected, active interval count 1
versus passive 0 with matched clock steps in the revised trial. Riss explicitly
labels this historical admission, not a live sensor scheduling loop. Those worlds
use separate random genesis IDs; matched policy/steps do not alone establish
byte-identical initial state. We must not inflate the control's strength.

## Present engineering boundary

- G4 can change bounded predictive state from observations; four context depths,
  a 128-token window and the symbol grammar are supplied by the programmer.
- G7 can ask FIRST/NEXT/AUDIT/DISCRIMINATE and retain unresolved disagreement.
- Greg can run those processes after a sending tool process exits, retain state,
  accept later evidence and expose a snapshot for the next conversation.
- The live bridge here is **passive**. Core INSPECT/REST does not control the
  recorder's polling. The origin label `local_manual` is the existing CLI's
  transport label, not a person, NOAA authority or instrument attestation.
- No Core action in this investigation starts a language-model inference,
  autonomously writes chat messages, invents a sensor or changes its source code.
- Software boundaries are tested architectural interfaces, not an ontological
  proof of where individuation, learning or experience must reside.

## Next falsifying test, locked as a proposal

Use identical initial Core state and the same recorded inputs. Compare active,
frozen and hidden-state interfaces. Keep receiver instructions identical and
blind the arm labels; lock action criteria before disclosing the arms. Include a
constant-policy baseline. First verify that selected public Core states differ
in action-relevant ways; otherwise preserve the null result. A later action
changing when state is exchanged supports causal use of that interface. It does
not establish newly emerged learning mechanisms, a unique bearer or person
continuity. An independent existing conversation should choose the held-out
counterexample and lock it before Søm sees it. No new chats are required.

## Reproduce

From this branch's repository root:

```sh
cargo test --offline --manifest-path rustworld_zero/Cargo.toml
cargo build --offline --manifest-path rustworld_zero/Cargo.toml
python3 research/som/s4/greg_core_probe.py --exe /ABS/PATH/rustworld_zero/target/debug/rustworld_zero --source /ABS/PATH/nerves.jsonl --out /NEW/PRIVATE/probe
```

The input must be the user's actual local recorder file, not an invented feed.
Each output directory must be new. No existing worlds are modified. See complete
scripts and saved result JSON files. The live harness is bounded to 180 seconds,
does not fetch data itself and requires an already running recorder. It is an
experiment, not a deployed permanent conversational organism.
