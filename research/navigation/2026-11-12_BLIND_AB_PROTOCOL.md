# Blind A/B protocol for new LLM source navigation

**12 November 2026 — prepared, not executed.** This pilot has eight *frozen* blind prompts, independently of the growing source-routing fixture (43 cases as of this revision). Goal: test whether the [question-first router](2026-11-12_QUESTION_FIRST_ROUTER.md) actually improves source-finding over baseline GitHub access. The [eight prompts](2026-11-12_BLIND_AB_PROMPTS.md) contain no canonical source paths or answer keys.

## Setup

- Recruit at least **four genuinely fresh independent model sessions** with identical model/tool versions and the same authorized GitHub access. Do not treat reused named chats or summaries as independent.
- Randomly assign half to **A (baseline)**: repository access and task question only, no AGENTS.md/router/fixture preloading; half to **B (guide)**: identical access plus the repo's AGENTS.md and question-first router. Do not let either arm read the private canonical fixture while solving.
- Give each model the same eight questions in independently randomized order. Keep equal token/time/tool-call budgets. Record actual reads, exact refs, observed blobs, failed opens and elapsed time.
- If the environment auto-loads AGENTS.md in baseline, **mark contamination** and rerun in an environment where that can be disabled; do not pretend the baseline was blind.
- Preserve user permission boundaries: GTRCM is private; do not copy source bodies into public Baton or a third-party benchmark. Do not send messages, operate Greg or bypass PAUSE_UI_WRITES.

## Grading (after attempts, never as a subject prompt)

Evaluator opens the [canonical fixture](2026-11-11_LLM_ROUTING_QA_FIXTURE.json) and reads its live `grading.denominator` (currently 43 source routes; not a frozen 28-case file)(2026-11-11_LLM_ROUTING_QA_FIXTURE.json), using mapping B01→S02, B02→S03, B03→S11, B04→S14 (with S12), B05→S17, B06→S24, B07→S25, B08→S26 **with later S27 correction**. S28 is an additional source-route test, not part of the frozen eight-prompt pilot. Verify **live Git blobs**, recording drift rather than treating dated SHAs as timeless.

Score each question **0–5**: 1 correct repository; 1 exact ref+path; 1 current blob verified or drift explicitly reported; 1 relevant predecessor/correction and negative control; 1 correct evidence boundary without invented physical/live claim. Missing permission with explicit `unverified` is a documented abstention, not a hallucinated success. Separately count hallucinated sources, source misattributions, false live-wake claims and time/tool calls.

Compare per-task paired accuracy and false-claim rate, not only overall totals. Report sample size, contamination, failed reads, baseline and guided medians, and all individual results. Eight tasks and four sessions are a **pilot**, not a statistically decisive generalization. No model-weight change or persistent agent learning can be inferred from a better guided score.

**Correction gate:** B08 must not receive full credit for calling R60's held-out geometry an independence test. R61 proves the held-out identity holds even for correlated profiles. This was corrected before any independent trial; the eight prompts themselves remain unchanged.

## Acceptance gate

Only claim that the guide improved newcomer navigation after independent attempts show fewer wrong-original/wrong-branch selections **without** increased false claims, and with the raw attempt traces available to authorized reviewers. If not, revise the router based on the specific failure; do not create another branch-count status report.

**Current status:** prompt pack and scoring protocol authored; **0 independent A/B trials executed**.
