# Test coverage and duplication audit — 2026-11-10

## Purpose
Find what was **actually attempted**, what each experiment establishes, what was repeated, and what remains unresolved. Never equate an OPEN result with an unattempted question. This is a source-coverage instrument, not a new physics claim.

## Verified original code (read, not re-executed in this audit)

| Question | Original | What the code explicitly establishes | Remaining boundary |
|---|---|---|---|
| Microevent grammar | `experiments/eik/minimal_binary_microevent_grammar_audit.py` (Andreas G20 branch) | Exhaustive 2/3-bit reversible-law checks; multiple laws survive | Primitive event law not uniquely generated |
| Micro/macro birth | `experiments/eik/macro_birth_from_unindividuated_micro.py` | 7 microconfigurations alias as inactive macro; path activates macro; macro closure fails during assembly | Uses assumed 3-edge bits and builder |
| Event selection | `experiments/eik/event_selection_information_lower_bound.py` | 128 fine states, 6 schedules; 54/28/28/18 cases with 1/2/3/4 fine outcomes; up to 2 selector bits | Model-specific bound, not natural selection law |
| Internalized selector | `experiments/eik/physical_selector_restores_closure.py` | 768-state deterministic completion; 74 visible states depend on hidden schedule | Cyclic schedule law assumed; GEN gap relocated |
| Symmetry no-go | `experiments/eik/symmetric_repertoire_selection_no_go.py` | Swap-equivariant deterministic rule cannot select one of two symmetry-related activations from symmetric input | Additional asymmetry/stochastic law/contact needed |
| Born | `experiments/egil/egil_r7_born_preparation_equivalence.py` (Egil R42 branch) | Exact conditional mixing argument; alternatives conflict given assumed preparation equivalence | Hilbert structure and operational equivalence imported |
| Gravity | `experiments/egil/egil_r24_horizon_entropy_gravity_coefficient.py` | Conditional Jacobson-style Einstein coupling from horizon thermodynamics | Horizon, Unruh, entropy density, G imported |
| Law selection | `experiments/egil/egil_r4_law_selector_counterexamples.py` | Different transition probabilities and PR-box consistency example | No physical micro-law selected |
| Full law selection | Svanhild 2026-10-29 full audit; Knut R17 2026-11-06 | Repeated counterexamples to uniqueness from ontology/symmetry/composition | No empirically calibrated selector generated |

All paths are source-specific: a file found on one branch is not presumed present on main.

## Actual inventory implementation

`tools/audit_test_inventory.py` uses GitHub read-only REST endpoints. It:
1. Paginates all branch names and tip SHAs.
2. Fetches each branch's recursive tree, refusing to mark a truncated tree complete.
3. Saves path, content blob SHA, size and broad topical labels.
4. Resumes on branch+SHA and records blocked branches explicitly.
5. Summarizes unique content blobs vs repeated branch occurrences.

Usage: `GITHUB_TOKEN=... python3 tools/audit_test_inventory.py --out inventory`. Requires an authorized read-only token; never commit credentials or generated data containing secrets. Use `--max-branches 10` for a pilot. A branch snapshot is **not** an experiment execution or proof of historical priority.

## What the inventory does NOT yet solve

- It does not read all source bodies, run tests, identify equivalent claims, establish earliest provenance or classify REP/DER/GEN/NEG.
- Same blob SHA means identical content; different SHA does not mean different scientific question.
- Cross-branch historical merges mean the same file can appear in dozens of branch snapshots.
- A declared `PASS` in source is not a newly verified runtime PASS.
- No claim that any particular question has never been attempted.
- No independent natural-physics holdout is demonstrated by these examples.

## Next required work
Run the inventory with authorized network access. Then build a **claim-level** index from source content and test outputs, grouping by assumptions, observable, intervention and falsifier, not author or filename. Prioritize comparisons Eik R5/R13/R28/R30 ↔ Egil R4 ↔ Svanhild ↔ Knut R16/R17; Egil R7 ↔ other Born attempts; Egil R24 ↔ mass/gravity negatives. For every claimed gap, search the full index before proposing another test. Preserve unresolved sources and missing machines as explicit coverage gaps.

See `research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md` in the parent audit branch. This file adds test-level evidence; it does not supersede the prior claim ledger.
