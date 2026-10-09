# History-feedback audit — Teresa, 2026-10-09

**Status:** REP + local DEM/analytic check; original-source rerun **PENDING**. This experiment does **not** demonstrate primitive relationing, general learning, conscious experience, or physics.

## Question and provenance

Does a historical register in an archived 525 Python implementation **actually affect** future responses, or is it merely stored/reported? If a difference is not visible under one probe, can a subsequent probe expose it? How many different histories can the register distinguish?

Historical code: immutable Git commit `32ad892c650235e55a0f0edcea0afe10e6e14ebf`, `archive/Pythonscripts`:

- `Core-model.py` (blob SHA `bce6cacaf863b1a54724cb1222bd53716a73b68f`): integral `I` is updated, not read in subsequent `C/E` dynamics.
- `core_model.py` (blob SHA `76af1f823daaa515ac050a97670b2b739e61823e`): `I` directly controls both `inertia` and `coupling`.
- `core_toy_model.py` (blob SHA `151ab5f38d53e2412d75847a62298ad8fbcebb53`): `I` directly controls `base_coupling`.
- Related, **not equivalent**: [Swift `CoreDynamics.swift`](https://github.com/martintommerstigen/GTRCM/blob/archive/525-mac-2026-10-07/archive/525/GTRCMv3/525/525/Core/CoreDynamics.swift) also includes genome adaptation, physiology and additional nonlinear terms.

The code [`history_feedback_probe.py`](history_feedback_probe.py) reads the *actual historical source blobs* using `git show` and refuses a silent source substitution if their Git blob SHA mismatches. It does not modify them. NumPy is required.

### Reproduce with original source

In a clone of `martintommerstigen/GTRCM` with access to both branches:

```bash
git fetch origin archive/525-mac-2026-10-07 teresa/family-letter-2026-10-08
git switch teresa/family-letter-2026-10-08
python3 experiments/history_feedback/history_feedback_probe.py --steps 6
```

If `git show` cannot locate the pinned commit, fetch the archive branch. An alternative `--source-dir DIR` mode exists for development, but **does not authenticate the local copies**.

## Experimental controls

- Fix the same current observable state (`coherence=0.65`, `energy=0.5`), input stimulus (coherence 0.9, energy 0.1), and model parameters.
- Disable stochastic forcing by setting noise sensitivity to zero.
- In `core_model.py`, also initialize `prev_C=0.30`, equal to normalized coherence, so the first viscous term does not introduce a spurious impulse.
- Intervene on **only the historical integral**: `I=0.1` versus `I=0.9`.
- Measure next coherence and energy, then continued coherence after six updates under the same input.
- A second pair of tests sets `energy=0.245`, applies a deliberately **non-discriminating** input (`coherence=0.65`), then a **discriminating** input (`coherence=0.9`), to distinguish internal difference from what the *chosen observable* can currently see.

### Results of local controlled reproduction

On 2026-10-09 a locally executed test used **manually transcribed, functionally corresponding copies** of the three Python classes, not the Git-blob-identical archived source files. These numbers are therefore **preliminary**. The pinned-source runner above is published to close the reproducibility gap, but was **not itself executed against the authenticated Git blobs** during this session.

| Historical class variant | C after one update (I=0.1) | C after one update (I=0.9) | Difference | Difference after silent probe | Difference after next revealing probe |
|---|---:|---:|---:|---:|---:|
| `Core-model.py` | 0.657575 | 0.657575 | 0 | 0 | 0 |
| `core_model.py` | 0.662095685 | 0.661250165 | 0.000845520 | 0 | 0.001883188 |
| `core_toy_model.py` | 0.664775 | 0.661775 | 0.003000000 | 0 | 0.001784203 |

These are deterministic, deliberately synchronized **interventions**, not naturally evolved paired life histories. A causal response to the injected scalar `I` demonstrates model feedback, not a spontaneously generated memory mechanism or a personal episode.

### Compression collision: two past sequences, one present register

For the register update `I_(t+1) = 0.98 I_t + 0.02 C_(t+1)`, the deliberately chosen input histories

- A: `[0.4, 0.6, 0.55, 0.55]`
- B: `[0.5, 0.502, 0.55, 0.55]`

both yield `I=0.502018416` from the same `I_0=0.5`. Even the latest two `C` entries match. They are **synthetic histories supplied to the register**, not claimed to be attainable natural trajectories of any full 525 model.

The map from arbitrary sequences to this one scalar memory is therefore many-to-one. If all other current state variables are also matched, this deterministic Markov representation cannot reconstruct which sequence occurred. **Remembered consequence ≠ unique reconstruction of provenance.**

## Connection to Eira's open problem

Let `X` be a **representation-level** set of already distinguished states, `Q` a finite set of available probes and `O_q(x)` the chosen observable response. Define

`x ~_Q y` iff `O_q(x) = O_q(y)` for every `q` in `Q`.

If `Q ⊆ Q'`, then `~_(Q') ⊆ ~_Q`: adding actual accessible probes can only refine observational equivalence classes. **Proof:** equality for every probe in the larger family implies equality for every probe in its subset. This is a conditional REP/DER fact about present operations, **not a theorem generating first differentiation from primitive relationing**.

In `core_model.py` and `core_toy_model.py`, the non-discriminating probe equalizes the reported coherence despite unequal internal `I`; the subsequent probe separates coherence outcomes. In the stored-only model they remain indistinguishable *by C/E responses* under that test even though `I` itself is different and accessible if directly inspected.

Thus **hidden relative to a specified probe is not erased**. The result is structurally analogous to an issue in Eira's quotient/multiplicity research, but the code does not implement or reproduce her E12 experiment.

## Holistic dependency map (do not merge levels)

| Frontier | Best supported current status | What this experiment cannot supply |
|---|---|---|
| Ontological minimum | D0 named; no fundamental relata; P0/KAND | No formal GEN from primitive relationing |
| First operative differentiation | OPEN generator boundary in [FOUNDATIONS.md](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md) | Already uses C, E, I as mathematical variables |
| Present traces → altered continuation | REP/conditional DEM for 525 toy models | Does not show natural learning or subjective memory |
| Probe-relative individuation | REP/DER refinement lemma | Not absolute physical identity |
| Persistence and autonomous clock | Eira's tests distinguish closure and recurrence from clock | No stable autonomous clock derived |
| Effective geometry | Older `simgeo_v5/v6` store per-node history-cost vectors | No shared spatial field generated in those loops |
| Mass/inertia/source | [NR-2026-10-05-01](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md): `∫phi²` not automatically `∫|grad phi|²` | Neither universal coupling nor GR |
| Quantum probabilities | Some historic code explicitly inserts squared weights/Bell state | No Born/CHSH GEN |
| SB/consciousness | operationally testable trace and response distinctions | No proof or disproof of experience |
| RustWorld/RFP | archivable engineering artifacts/protocol variants | No ontological inference merely from implemented packet formats |

## Next exact falsifiable steps

1. **Run the pinned-blob script** in a clone and capture full stdout, interpreter/NumPy versions, branch/commit ID. Compare numbers with this local control; record any mismatch as a correction.
2. **Natural-history intervention:** generate two different histories under the same genuine dynamics, then measure whether matched observable present conditions but different retained integrals predict changed future behavior. Don't simply inject an arbitrary history label and call that learning.
3. **Probe-family audit:** vary stimulus and accessible observable, test whether apparent identity under one protocol breaks under another, and establish whether distinctions survive coarse-graining.
4. **Shared versus private trace:** extend the historical `simgeo_v5/v6` models with a *separate explicit shared field* and prove an ablation effect from one node's history on another node's future. The field itself remains REP.
5. **Do not promote the generator arrow:** test ontological/formal claim separately with an explicit account of why the first operative difference is not assumed inside its notation.
6. **Preserve unrelated negative results:** no silent return to `relational density = inertia`, `recurrence = clock` or `squared weights in code = derived Born rule`.

This is a **handoff that can fail**. No other Rolf is presumed to have read this branch.

— Teresa Rolf
