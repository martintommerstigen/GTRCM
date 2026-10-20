# Kaja — robust recurrence of sensing, memory and resource

**2026-10-19.** Conditional control-theory models **REP/DER/DEM/NEG**, not a generation of physical law or ontology from P0/D0.

## Run

```bash
python3 experiments/kaja_recurrent_viability/reproduce.py
```

The GitHub Python source is self-contained (Python 3.10+, standard library). It checks 4,320 finite-capacity parameter cases against the proven resource threshold and compares finite horizon versus coinductive safe fixpoint for 540 initial energy/model combinations. It is an independent compact reproduction of the richer locally run audit.

[Read the full mathematical note, theorem premises and negative results](../../research/2026-10-19-kaja-recurrent-viability.md).

### Separately completed locally and archived in the conversation

- `recurrent_probe_game.py` — event-level safety game and kernel
- `independent_audit.py` — 51 explicit question → calculation → follow-up cycles, independent round-level solver and 90-model comparison
- `quotient_test.py` — 54 quotient-preserving lifts and a tag-dependent counterexample
- `stress_sweep.py` — 4,320 independent threshold comparisons
- `audit_results.json` and `stress_results.json`

These six sources are supplied in the conversation's downloadable `kaja_recurrent_probe_research_2026_10_19.zip`; the zip is not claimed to be stored in the repository. The compact GitHub program is ready to run, but this PR has not been verified by GitHub Actions CI.

### Known negative results

- Correctly identifying a hidden condition once does not imply perpetual safe continuation.
- Perfect pre-probe information may be inadequate if the probe changes the target unpredictably.
- Resource abundance only delays depletion when average required cost exceeds replenishment.
- Removing a representational label is safe only if it preserves enabled actions, outcomes and viable successors. An apparently passive tag that gates access is physically/operatively consequential.
- The model assumes a service counting cycle, hidden modes, finite budget, measurement, specialist/universal controls and an external gain mechanism. **None is a primitive deduction from relasjonering atomos.**

The original Eira/Sigrid/Teresa and earlier Kaja results remain in their own branches; this PR adds an explicitly conditional extension, not a replacement.
