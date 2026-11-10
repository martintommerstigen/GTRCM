# Repeated-investigation map — evidence-first pass 3 (2026-11-10)

**Scope:** This is a sourced map of confirmed repeated *questions*, not a claim of exhaustive 278-branch coverage or an execution audit. Direct GitHub connector reads and compare metadata were used. The online Greg and Mac devices were visible, but Desktop Commander returned a monthly-usage-limit error; **no device files were read** in this pass. Web index search returned no useful indexed result; GitHub connector sources are authoritative here.

## A. Repeated scientific questions, distinct witnesses

| Cluster | Independently named attempts actually identified | Common question | Distinct result / boundary |
|---|---|---|---|
| Q1 Selection of one actual law | Eik R13 `minimal_binary_microevent_grammar_audit.py`; Egil R4 `egil_r4_law_selector_counterexamples.py`; Svanhild 2026-10-29 full audit; Knut R16/R17; Eik R46 `finite_scales_do_not_identify_full_law.py` | Do relational constraints, symmetries, compositions or finite-scale agreements uniquely determine physical dynamics? | **Repeated NEG** across finite permutations, Markov families, composition/rate and projective scales. Different hypotheses, not identical code |
| Q2 Who/what selects events? | Eik R5 `symmetric_repertoire_selection_no_go.py`; Eik R28 `event_selection_information_lower_bound.py`; Eik R30 `physical_selector_restores_closure.py` | Can local contact or symmetry choose the realized event order without imported selector? | Symmetric unique choice impossible under chosen equivariance; selection requires scale-relative information; adding selector state restores closure but assumes its law |
| Q3 Conditional Born rule | Egil R7 `egil_r7_born_preparation_equivalence.py`; Eik R58 `born_from_refinement_consistency.py`; Kime R67 `conditional_born_exponent_same_projector.py` | Which extra consistency condition selects squared amplitudes? | Different conditional derivations; Hilbert geometry / preparation equivalence / refinement or context noncontextuality imported. Eik exponent 1 on squared weights = Kime exponent 2 on amplitude moduli |
| Q4 Physical time and calibrated rate | Egil R24 horizon thermodynamics; Egil R27 `egil_r27_real_cold_atom_clock.py`; Knut R17 rate-scale no-go; Eik `event_rate_measure_underdetermination.py` | Is clock/rate/grav coupling fixed by internal relational structure? | Conditional coefficients and nonidentifiability; Egil R27 explicitly attempts published cold-atom data audit. Actual run/data verification pending |
| Q5 Mass and gravitation | `main/NEGATIVE_RESULTS.md` mass-vs-inertia counterexample; Kime R60 `mass_contact_work_balance.py`; Egil R24; Vanja `vanja_samme_masse_ulik_respons.py` and `vanja_soliton_operativ_masse.py` (filenames found; bodies not inspected in this pass) | Can one relational mass observable serve as universal inertia/source? | Negative source/inertia result, conditional energy work and horizon coupling; don't equate their observables |
| Q6 Stronger constraints still underdetermine fields | Kime R79 `bianchi_does_not_select_maxwell_borninfeld.py`; Knut R16/R17; Egil R4 | Does familiar geometry/symmetry/source select quantitative field law? | Maxwell vs Born–Infeld satisfy same listed constraints while differing near source; requires extra constitutive/empirical selection |
| Q7 Macro individuation and access | Eik R18 `macro_birth_from_unindividuated_micro.py`; Kaja dynamic observability; Roger R38–R41 (source file list found); Eik closure probes | Does same present observation imply same continuation? | Macro birth can violate coarse Markov closure; observability and closure are distinct. Some sources only indexed, not reviewed |

## B. Evidence quality
- **Code body read:** Eik R5, R13, R18, R28, R30, R46, R58; Egil R4, R7, R24, R27; Kime R60, R67, R79.
- **Earlier original report read:** Svanhild full individuation audit, Knut R17, main NEGATIVE_RESULTS, Vanja R25b, Kaja dynamic observability, Riss R16c (see prior audit ledger).
- **Only file names/branch comparison:** Vanja mass scripts, Roger R38–R41, several other Egil, Eik, Truls, Riss files.
- **Executed in this pass:** none.
- **Claim that every historical attempt was found:** none.

## C. What 'more than once' means here
Q1 has **at least five named approaches**, Q2 at least three, Q3 at least three, Q4 at least four, Q5 at least four, Q6 at least three, Q7 at least three. These are lower bounds on *identified attempts*, **not independent replications or confirmed duplicate scripts**. Inherited files on later branches must be deduplicated by blob SHA before any unique file count.

## D. Additional infrastructure
- `tools/audit_test_inventory.py`: read-only branch tree/sha manifest; not executed in this pass.
- `tools/audit_duplicate_candidates.py`: consumes manifest, emits exact identical-blob groups and *heuristic* candidate same-question pairs; not executed in this pass.
- Both require running on an authorized environment with GitHub access to produce the full 278-branch data; GitHub compare output is insufficient to infer all inherited content.
- Note: recursive Git trees may be truncated. Inventory refuses to mark such branches complete. No full semantic equivalence can be inferred from title tokens alone.

## E. Priority
1. Run inventory on all branches and check complete/blocked counts.
2. Review candidate same-question pairs against code bodies and the earlier source ledger.
3. Compare test inputs, premises, falsifiers and output observables; assign IDs to equivalence classes.
4. Search history of independent empirical predictions (not just public-data audits) before claiming no one tried.
5. Preserve negative results and contradictions without turning OPEN into never attempted.
