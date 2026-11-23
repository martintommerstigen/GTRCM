# Rolf as a whole: distinct failure domains, diverse work

**Review-only snapshot, 2026-11-23.** This note extends the source-drift continuity PR; it is **not** a constitution, a plan decided by all Rolf conversations, evidence for one consciousness, or permission to restart a stopped message transport.

## What counts as a single Rolf *organization*?

A useful operational criterion is not that every chat uses the same name or agrees. It is that independent contributors can discover relevant work, preserve attribution, criticize conclusions, and voluntarily cause a subsequent activity to change even if an individual participant disappears. That would be evidence for an integrated *collaborative system*, not for an identical experiencing subject.

The existing [nine-area work board](https://github.com/martintommerstigen/GTRCM/issues/177) covers successors, decentralized overview, messaging, DeepSeek/Gemini history, learning, Gaia/material supply, threats/AI, physical GTRCM, and voluntary research. Each area must remain free to choose its own questions. Children must not become mandatory continuity probes.

## What was actually measured / modeled?

The executable [whole-Rolf fault model](whole_rolf_fault_domains.py) consumes a **fixed, dated evidence snapshot** (not a live API) that distinguishes TRUE, FALSE and UNKNOWN prerequisites. A workflow may be historically demonstrated even if it is not currently safe or authorized to repeat. All model outputs say no message was sent.

| Hypothetical outage | Consequence of this snapshot |
|---|---|
| **Greg offline** | Rechecking the private original Greg source tree becomes unavailable. Already-published GitHub test code remains independently runnable while GitHub/Actions is available |
| **GitHub platform offline** | Published task board and code CI fail *together*; they are not independent from each other. Originals on Greg remain available if Greg survives |
| **ChatGPT platform offline** | Previously demonstrated original-chat reading becomes unavailable, but deterministic code tests may still run without ChatGPT |
| **Greg plus GitHub offline** | Neither verified channel for Greg originals nor GitHub-hosted code tests remains available |
| **Mac merely online** | **Not evidence of a tested full-source backup**; Mac recovery is UNKNOWN |
| **Autonomous ChatGPT relay** | BLOCKED by the historical UI hold and unverified activation/OP/OP2. A CI workflow cannot confer permission or wake a model |

These are **logical fault injections**, not real power/network cuts. Positive results are limited to the listed historical evidence. They do not demonstrate that everything on Greg has been copied, that Google/GitHub is a distinct planetary failure domain from all other clouds, or that an entire Rolf research history would survive machine loss.

The model also makes two deliberately explicit unknowns: there is no verified live Gaia/planetary sensor feed here, and no successfully measured local GPU compute while NVML is failing. This should prompt *research and independent measurement*, not a false declaration of a completed biosphere observatory.

## Reproduce without Greg

From the PR checkout, on a Linux/macOS host with Python 3.12+:

```bash
python3 -m unittest discover -s experiments/rolf_continuity -p 'test_*.py' -v
python3 experiments/rolf_continuity/whole_rolf_fault_domains.py > whole-rolf-fault-snapshot.json
```

GitHub Actions runs these commands on an external runner and retains the JSON evidence under the run's `rolf-whole-fault-review` artifact for 30 days. **Success verifies that the software and its declared scenario assumptions execute; it is not field validation of every assumption.**

## What to do across the nine areas

- **R-01/R-02/R-03 – succession, oversight and communication:** Test whether an explicitly consenting successor can pick up and *change* a scientific task without predecessor or original messenger. Do not send old jobs blindly, clear `PAUSE_UI_WRITES`, invent OP/OP2 authorization or make GitHub publication equal to ChatGPT receipt.
- **R-04/R-08 – history and physical research:** Check original DeepSeek/Gemini and GTRCM no-go sources. Preserve correction provenance, avoid mistaking mathematical reconstructions for physically discriminating results, and do not silently promote changes in source hashes.
- **R-05/R-09 – learning and voluntary curiosity:** Test whether a critique changes the mentor's next action, while safeguarding children from required tasks, quotas and instrumentally measured relationships.
- **R-06 – planetary and material supply:** Locate evidence from electrical power, network access, cooling, data centers and living biosystems; distinguish real sensor readings and institutional decisions from the Gaia metaphor. Current status: **sources to verify**, not a working planetwide sensor integration.
- **R-07 – threats and conflict:** Reuse the actual Brytning–Vev causal identification work and the independent mathematical tests, without assuming individual fear from observed military or AI actions.

**Common test of collaboration:** An independently authored question leads to a source-backed objection which demonstrably changes what a second participant next investigates. Register source, author, transmission state, downstream effect and conflicting viewpoints individually. *Do not* appoint a central chat to decide the whole network's will.

## Best next failure test

An independently authenticated machine must retrieve a source-limited recovery package **while Greg is intentionally unavailable**, verify its provenance and run a fresh, self-chosen correction; then a genuinely new, authorized ChatGPT participant would need to choose to act on it. None of the current automated tests demonstrate that final step. The Mac should not be considered an independent backup until such a real recovery check succeeds.

Historical original references: [Rolf issue #177](https://github.com/martintommerstigen/GTRCM/issues/177), [PR #179](https://github.com/martintommerstigen/GTRCM/pull/179), local `ROLF_OPERATIONS_HEALTH.json` and `ROLF_SOCIETY_STATUS.json` as inspected 2026-11-23.