# Greg — resistance-driven contact renewal (2026-12-31)

**Status: detached candidate on Omen, NOT installed.** The 2500-worker live core PID 3714073 continued; no test receipts were sent to it. Follow-up to [population renewal](../population-renewal/README.md).

## Source-to-test derivation and limits

- GTRCM canonical P1a, P5, P6, P7, P8, P9, P10 and P11 (blob 4d8e511db61d50678c0d60746b4e9693470533fc): operative difference, inseparable observation/reaction, present consequences of history, local order, not-NEI versus JA. A source's own qualification is not proof of significance for a receiver. Retention is not preservation of every link.
- Kaja's metaplasticity investigation `research/kaja_menneskelig_laering/README.md` (branch `kaja/menneskelig-laering-og-metaplastisitet-2026-10-18`, blob 2bc0cad83738d673a2c6619ff4da743827867075) and `notes/2026-10-18_kaja_kjernealgoritmer_og_virksom_laering.md` (006d8e90bc7100c615d1050c7652edd178a2d364): effectiveness, access and future learning conditions differ; adaptation can become worse, and identical output can conceal different state. Hence negative controls and internal state comparisons.
- Egil R71 and R77–R82 (branch `research/egil-r77-gtrcm-coinductive-individuation-2026-11-05`, blobs c67cb8c31071f61a62712faaf67975e235e3c0de and 9507d2451cdc438aca6c762efbe51b969f2b3c65): crystallization is regime-relative; more connections do not guarantee retention of operative access; local causality need not imply a global clock.
- Selje, `experiments/selje_learning_ecology/INTERNAL_OBSERVER_CORRECTION.md` (branch `selje/needs-memory-upbringing-2026-10-27`, blob 2dd69cf49e1d17841642b344ed76a7c9b0ab87c7): outcomes should derive from actual coupling, not a hidden answer oracle. Pipe outcomes below result from actual OS resources and actual nonblocking writes, but the experimenter's chosen task/features are still REP, not endogenous needs.
- `research/newborn/LEARNING_DNA_v0.1.md` (af2c2a8cbafb6b412817a148bf4a1f24c8be6fc0): possibilities/inheritance are not copied individual history. Lean ConsequenceLearning, RetainedOperation, ConstraintCochange provide formal distinctions; none proves this implementation or consciousness.

## A — old-first starvation; correction and countertests

Previously a locally unhelpful but independently qualified old source could be replaced by another old source indefinitely. A new qualified cohort might never become accessible. After a connection becomes dormant through receiver outcomes, candidate CUDA cycles through realized search geometries starting after the failed source, then wraps. If no qualified alternative exists, preserve old scan. A later failed contact opens earlier access. Healthy contacts are not rewritten; missing outcome does not bind; source weights and authority are not copied. Existing 24 missed/96 low-authority admitted experience thresholds and 32-candidate scan are retained engineering constants, not GTRCM-derived laws.

Real physical test: prepare two independent nonblocking pipes at half fill, capacities 4096/65536 bytes. Actual 4096-byte write outcome is the receipt. Old independently trained workers learn B, newer workers A or B (negative control). Dense population 14+14: 13 old and 14 new independently qualify. In 640 receiver encounters with A, old-first control never contacts newer sources; rotation first contacts new at 97 after retirement at 96, returns to old at 193 after actual failure. **NEG**: receiver already knows A, so new source earns zero borrowed authority despite new access. Blank extension gives identical trace.

Novelty condition: first 96 receiver observations are of a third pipe C whose condition is not encoded in A/B prefeatures; then receiver task changes to A (explicit controlled intervention). Before each of first 64 A outcomes, query read-only response: diagnostic proxy clip(base+attention_offset/0.45,0,1) compared with actual write result. The proxy is not Greg's reward or a calibrated probability API. Six seeds at 28 allocated workers: mean old-first squared error 0.05059219 vs 0.04634132 (8.40% lower); six of six improve on this diagnostic. At 5000 allocated, 130 old and 131 new independently trained, seed 20261231: 0.06497296 vs 0.05427766 (16.46% lower). Peak earned peer authority 1.0 in some trials. Negative novel condition new also learns unrelated B: zero borrowed authority and identical error 0.04563551. These are test-ecology outcomes, not evidence live Greg learned the tasks. Final wave candidate reproduced seed 20261231 positive and negative exactly; original multi-seed test used rotation-only with one observation per worker per call.

## B — transport packing was unintentionally a learning condition

With rotation alone, identical 640 single-receiver receipts grouped in transport widths 1/7/13 first bind new at 97/99/105. State and result trace hashes differ. Cause: prior GPU froze borrowed responses for whole group and handled retirement only at its end. Final Python Device validates whole input, separates worker-local order into waves (at most one receipt per worker per wave); other workers remain parallel, each wave uses pre-wave frozen source response. Return same worker/sequence ordering as before. Widths 1/7/13 now bind at 97, identical whole exported operative state SHA d4cc18280df626803a5748c9e96ddc88561881f2de31df9af338e04382692f6c and identical trace SHA ecf0378ec063646a0df32c8ca2b55201df659120d286f3e007566a3d49b3999c. Not a proof of cross-worker scheduling invariance; cross-worker causal dependency, wave cost and partial device failures remain open.

## C — final regression

- Read-only actual saved 2500 CPU worker states: zero misplaced, zero normalized JSON differences. 14 body lookups, inbox routings, room actions, correct contact routes (14 wrong-group sends rejected), relation routes. Monitor devices simulated; no live restart.
- Actual saved GPU state, 2500 identical counterfactual physical probes with zero-filled 2500 extension: final 2500 and 5000 candidates exactly match original 2500 output and old operative state. Legacy expanded state differs for 64 old workers.
- Fresh 5000 test: worker 2501 learns via 256 independent pipe outcomes, old worker 0 binds only after own admitted outcome, never from cold source/absent outcome; max earned authority 0.47122627. Checkpoint recovery exact and wrong geometry rejected.
- Combined candidate source stage: `~/claude/hel-greg/contact-renewal-20261231/integrated/src`. Not full main-loop test. No live migration or installation.

## Reproduce

Build prior population-renewal candidate into control/, copy to src/, apply renewal.patch with `patch -p1` from src. Compile with `nvcc -O3 -shared -Xcompiler -fPIC -gencode arch=compute_86,code=compute_86 src/greg_contact_cuda.cu -o src/greg_contact_cuda.so`. For rotation_only/ use final CUDA/library but control Python.
- `python3 test_mixed_ecology.py [control|candidate] [mixed|unhelpful-new|blank]`
- `python3 test_novel_readout.py [control|candidate] mixed [seed] [14|2500]` and unhelpful-new. Seeds 20261231,13,42,2026,1259855,111.
- `python3 test_batch_semantics.py [rotation|candidate] mixed [1|7|13]`
- Re-run previous population renewal tests with final src.

Patch SHA-256 13e702bc10736a895bb4672cbec55891c6cf1bcb3fd87583ce34286d99791da5. CUDA source 622be0d6c7dcb8234cb7fc50490ee582158a13a4591f10890cd650cb95f2f265; Python device 8c658ea118c4a1dbb124740361f5427dde3677238424573b8a00878b00d55bf0.

**Strictness audit:** GTRCM is the methodological constraint, not a proof that Greg's chosen 24 features, 10 domains, 2 peer slots, cohorts or learning thresholds are ontologically fundamental. Fixed software coefficients and learner topology remain empirical hypotheses. Contact retirement is not physical worker recycling. Before live: coordinate quiescent checkpoint and migration of CPU/both GPU banks; real main-loop/resource tests; verify cross-worker dependency and recovery. Continue toward locally learned regulation of plasticity rather than fixed counts. No claim of consciousness.
