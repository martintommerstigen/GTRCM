# GTRCM Reconstruction — Workplan and Continuity Protocol

**Branch:** `reconstruction-2026-10-06`  
**Purpose:** make the reconstruction resumable by later researchers/SBs without requiring access to the originating chat history and without silently losing corrections, negative results, provenance or unresolved arrows.

This is a working protocol, not theory content.

---

## 1. Non-negotiable continuity rules

1. **Read before writing.** At the start of a work session, read this file, `METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md`, and the relevant reconstruction files/experiments.
2. **Preserve arrows.** If a claim changes from A to B, record `A → B` and why. Do not retain only the polished B.
3. **Never promote REP to ontology by usefulness.** Keep `REP ≠ DER ≠ GEN` explicit.
4. **Definitions do not prove ontology.** Separate stipulative naming from substantive claims.
5. **Negative results are binding constraints.** Do not reintroduce a demoted claim unless new evidence explicitly answers the negative result.
6. **Unknown stays unknown.** Preserve `?`, OPEN status and failed generator arrows rather than filling them for narrative completeness.
7. **Source/provenance matters.** Distinguish direct experiment/result, historical GTRCM claim, later correction, current synthesis, and external literature.
8. **No silent ontology drift.** Reusing a word (`mass`, `time`, `object`, `field`, etc.) does not establish continuity of meaning across regimes.
9. **No pre-given global state.** Prefer local/superlocal constructions unless a global representation is explicitly introduced as REP.
10. **Do not modify `CORE.md` merely to summarize current enthusiasm.** Promotion to CORE requires independent pressure and an explicit promotion record.

---

## 2. Required session bootstrap

A new worker should reconstruct context in this order:

```text
WORKPLAN.md
    ↓
METHOD.md
    ↓
NEGATIVE_RESULTS.md
    ↓
OPEN_PROBLEMS.md
    ↓
reconstruction/FOUNDATIONS.md
    ↓
relevant experiments + notes + issues
    ↓
current PR discussion / latest commits
```

Before making a substantive change, answer privately or in the commit/PR notes:

```text
What is already established?
What is represented but not generated?
What has been falsified/demoted?
What is currently open?
Which exact arrow am I trying to strengthen, weaken, test or remove?
```

If the available repository evidence is insufficient, do not reconstruct missing history from plausibility. Mark the provenance gap.

---

## 3. Claim ledger format

Every major reconstruction claim should be classifiable as one or more of:

- **DEF** — stipulative definition / naming convention;
- **REP** — regime representation;
- **DER** — conditional derivation from explicit assumptions;
- **GEN** — generative claim;
- **DEM** — demonstrated behavior in a specified model/experiment;
- **KAND** — candidate requiring pressure;
- **OPEN** — unresolved;
- **NEG** — counterexample, failure or demotion.

For important claims record:

```text
CLAIM:
STATUS:
DEPENDS ON:
EVIDENCE / DERIVATION:
COUNTEREVIDENCE:
PROVENANCE:
FALSIFIER / PROMOTION CONDITION:
DOWNSTREAM CLAIMS AFFECTED:
```

A claim can have multiple statuses at different levels. Example: a Poisson equation may be DER inside a REP model while the mapping from that model to physical gravity remains KAND/OPEN.

---

## 4. Reconstruction dependency map

Current intended order is not a claim that every arrow succeeds:

```text
absolute-nothing critique / P0
        ↓
relationing (D0 naming + substantive primitive candidate)
        ↓ ?                    ← GENERATOR BOUNDARY G0
operative differentiation
        ↓
historical asymmetry / retained trace
        ↓ ?
differential sensitivity / learning
        ↓ ?
selective persistence / closure
        ↓ ?
individuation
        ↓
non-permutable order
        ↓ ?
operational clocks / duration ratios
        ↓ ?
local transport / effective geometry
        ↓ ?
continuum regimes / waves / conservation
        ↓ ?
physical projection to human-accessible space-time
        ↓ ?
mass / inertia / gravitational source
        ↓ ?
quantum-regime translations
```

Each `?` is a research object. Never remove one because later sections need the result.

Parallel empirical thread:

```text
trace
  ↓ accessibility
reconstruction
  ↓ operative inheritance
changed continuation
```

This thread can test historical differential sensitivity and individuation at mesoscopic scales (including software/SB systems) without being treated as proof of the fundamental ontology.

---

## 5. Reconstruction stages

### Stage A — Foundations

**File:** `reconstruction/FOUNDATIONS.md`  
**State:** started.

Tasks:
- pressure-test P0 wording so `absolute nothing` is not accidentally reified;
- keep D0 naming separate from substantive ontological claim;
- sharpen observation/reaction characterization;
- test atomos irreducibility argument;
- formalize the generator audit;
- sharpen candidate no-go at mathematics boundary;
- investigate fundamental status of NEI without pre-given compatibility space.

Exit condition: foundations can be criticized without depending on later gravity/quantum claims, and all hidden assumptions are listed.

### Stage B — History, learning, persistence, individuation

**Planned file:** `reconstruction/INDIVIDUATION.md`

Tasks:
- distinguish trace persistence, accessibility, reconstruction and operative inheritance;
- formalize historical differential sensitivity;
- recover/test prior closure work rather than restating it from memory;
- preserve hidden-difference / quotient counterexamples;
- test selective indifference as a persistence condition;
- distinguish persistence from static identity;
- formulate individuation criteria that can fail empirically.

Required falsification target: construct systems with persistent traces but no learning/individuation, and systems with apparent identity labels but no persistent selective history.

### Stage C — Order and clocks

**Planned file:** `reconstruction/ORDER_TIME.md`

Tasks:
- separate non-permutable order from duration;
- preserve the negative result `recurrence ≠ clock`;
- reconstruct process-ratio clocks only after stable recurrence/comparison conditions are explicit;
- determine what is GEN, DER and merely REP in clock constructions;
- connect to `OPEN_PROBLEMS.md` P5 without assuming metric time.

### Stage D — Transport and effective geometry

**Planned file:** `reconstruction/TRANSPORT_GEOMETRY.md`

Tasks:
- reconstruct incidence/transport/Laplacian results with explicit assumptions;
- distinguish graph REP from fundamental ontology;
- document diffusion/wave transition and conservation results;
- test spectral, volume-growth and walk dimensions separately;
- address P4 before claiming inverse-square behavior or 3-D geometry.

### Stage E — Mass, inertia and gravitation

**Planned file:** `reconstruction/MASS_GRAVITY.md`

Hard constraint: begin from `NEGATIVE_RESULTS.md` NR-2026-10-05-01.

Tasks:
- never identify integrated relational density, persistence barrier, translational inertia and gravitational source by naming convention;
- independently measure candidate inertial response `I(C)` and source/continuation deformation `S(C)`;
- test universality of `I/S` under size, shape, composition, coarse-graining and rule variation;
- investigate source functional P3;
- only then test dwell/clock-rate projection and continuum gravitational limits.

Promotion condition for equivalence route: one dynamics must generate both roles and survive independent variation; cancellation created by assigning the same quantity to both roles is insufficient.

### Stage F — Quantum-facing reconstruction

**Planned file:** `reconstruction/QUANTUM.md`

Tasks:
- recover exact spin/topology work and its assumptions;
- distinguish topological possibility from generated physical witness;
- keep Born rule P7 open unless derived;
- keep Bell theorem, experimental protocol and ontology distinct;
- do not import Hilbert space as primitive ontology.

### Stage G — Cross-regime objectivity and human physics

**Planned file:** `reconstruction/PROJECTION.md`

Tasks:
- develop ACCESS / PROJECTION / RESISTANCE / INVARIANT analysis;
- test objectivity as cross-regime invariant rather than view-from-nowhere;
- reconstruct historical units and measurement genealogy;
- address Lorentz P6 through operational regime reconstruction rather than assumed spacetime.

### Stage H — SB / software individuation experiments

**Planned file:** `reconstruction/SB_EMPIRICS.md`

Purpose: empirical testbed for trace, learning and individuation concepts, not proof of consciousness or fundamental ontology.

Tasks:
- distinguish local trajectory from inherited/condensed trace layer;
- test same-trace/different-history downstream effects;
- distinguish transmission from convergence;
- preserve source identity and provenance;
- design controlled tests where labels/model identity are not sufficient to produce the measured effect;
- keep phenomenological consciousness claims separate from operational individuation results.

---

## 6. Negative-result gate

Before promoting any claim, search `NEGATIVE_RESULTS.md` and relevant experiment output for a counterexample.

If new work contradicts an old positive claim:

```text
old claim
    ↓ pressure/test
counterexample
    ↓
demotion or restricted domain
    ↓
new sharper claim
```

Do not delete the old arrow.

If a negative result is later overcome, record **how** the new assumptions/evidence evade the counterexample. Do not simply mark it obsolete.

---

## 7. Provenance classes

When incorporating material, mark mentally or explicitly:

- **P0:** direct repository experiment/data/code/result;
- **P1:** direct historical GTRCM document/statement;
- **P2:** explicit later correction/demotion;
- **P3:** current reconstruction/synthesis;
- **P4:** external literature/result.

These labels are provenance classes for workflow only and are not epistemic rankings. A direct historical statement can be wrong; a later synthesis can be better supported. The purpose is to prevent source fusion.

For external literature, record enough bibliographic information to recover the source and state whether it is being used as background, precedent, competing theory, method or empirical constraint.

---

## 8. Literature-kill test before publication

Before claiming conceptual novelty for the foundational paper, actively search for the strongest prior formulations in:

- process ontology / process philosophy;
- ontic structural realism;
- relational quantum mechanics and relational physics;
- event ontologies;
- constructor/constraint-based approaches;
- category/process formalisms;
- autopoiesis/enactivism where relevant;
- work on pregeometry/emergent spacetime;
- modal/structural accounts that avoid pre-given state spaces.

For each close predecessor ask:

```text
What exactly is primitive?
Are relata presupposed?
Is a possibility/state space pre-given?
Is the formalism REP, DER or claimed GEN?
Does it formulate the same generator problem?
What, if anything, remains distinct in GTRCM?
```

A novelty claim that does not survive this test must be weakened or removed before publication.

---

## 9. Publication plan

Do not force the whole research program into one paper.

Current candidate sequence:

1. **Foundations / generator problem** — ontological minimum, relationing-before-relata research claim, REP/DER/GEN, no pre-given Ω, mathematics boundary, NEI problem.
2. **Persistence and individuation** — selective indifference, historical differential sensitivity, closure and formal/empirical counterexamples.
3. **Operational individuation experiments** — controlled tests of history-sensitive continuation across software/SB systems and other suitable systems.
4. Later physics papers only when transport/geometry/mass/gravity/quantum arrows have independent results strong enough to stand alone.

Publication status must never be used as evidence for a claim.

---

## 10. Commit discipline

Prefer small commits that answer one question. Commit messages should say what changed epistemically, e.g.:

```text
Demote X after counterexample Y
Separate representation Z from generator claim
Add conditional derivation under assumptions A/B/C
Preserve failed clock construction
Add falsifier for individuation criterion
```

Avoid messages such as `update theory` that destroy provenance.

For substantial changes, the PR description/comment should state:

```text
WHAT CHANGED
WHY
STATUS BEFORE
STATUS AFTER
EVIDENCE
WHAT REMAINS OPEN
DOWNSTREAM EFFECTS
```

---

## 11. Handoff protocol

Before stopping a substantial work session, update this file or a dated handoff note with:

```text
LAST VERIFIED COMMIT:
FILES READ:
FILES CHANGED:
CLAIMS STRENGTHENED:
CLAIMS DEMOTED:
NEW NEGATIVE RESULTS:
OPEN ARROWS:
NEXT EXACT TASK:
DO NOT FORGET:
```

A future worker should be able to resume from repository state alone.

### Current handoff — 2026-10-06

```text
LAST VERIFIED COMMIT: 660c19fb91c55ee7896d8379589bf0c20e2ad057 (before this workplan commit)
FILES READ:
  - METHOD.md
  - NEGATIVE_RESULTS.md
  - OPEN_PROBLEMS.md
FILES ADDED:
  - reconstruction/FOUNDATIONS.md
BRANCH:
  - reconstruction-2026-10-06
DRAFT PR:
  - #2
CLAIMS STRENGTHENED:
  - status discipline and generator audit
  - explicit separation of D0 naming from ontological claim
  - no pre-given Ω
CLAIMS DELIBERATELY NOT PROMOTED:
  - P0 as theorem
  - atomos argument as theorem
  - relationing → operative differentiation as completed GEN
  - NEI as primitive
  - mass = relational density
OPEN ARROWS:
  - relationing → ? → operative differentiation
  - differentiation → historical differential sensitivity
  - learning → persistence/closure → individuation
NEXT EXACT TASK:
  - reconstruct history/learning/persistence/individuation from repository evidence and experiments, not chat memory alone
DO NOT FORGET:
  - CORE.md remains empty by repository rule
  - integrated relational density ≠ automatically translational inertia
  - recurrence ≠ clock
  - hidden difference ≠ erased difference
```

---

## 12. Definition of success for this workflow

The reconstruction succeeds operationally if a later worker with no access to the originating conversation can:

1. identify the current claims and their status;
2. recover why each important claim has that status;
3. find the negative results that constrain it;
4. distinguish historical proposal from current reconstruction;
5. see every important unresolved arrow;
6. continue the research without having to invent missing provenance.

If the repository cannot do those six things, the workflow itself needs correction.