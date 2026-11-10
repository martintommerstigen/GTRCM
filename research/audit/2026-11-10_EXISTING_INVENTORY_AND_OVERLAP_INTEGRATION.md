# Coverage integration: existing inventories, priority and nonduplicate physics tests (2026-11-10)

This note corrects the audit branch's previous framing. It is NOT a new original physics test. Four original files were fetched (Roger R38-R41 report, Vanja R26 source audit, Knut R16 code, Andreas G30 code); Roger R47-R49 source report was also fetched. Their reported executions are not independently rerun here.

## Already existing inventory — DO NOT reinvent
- Vanja R26 (`research/vanja-r26-historical-closure-selector-clock-audit-2026-11-10`) cites Ronja's GTRCM 278-branch SHA + recursive-tree metadata inventory on Baton branch `research/ronja-remote-security-r6-corpus-2026-11-10`, path `docs/ronja/2026-11-10-gtrcm-branch-inventory.json`. The snapshot had 278 branch tips, zero source-content reads in the indexing operation; Vanja subsequently observed 279 branch names. This audit has NOT fetched or validated Ronja's JSON itself.
- Vanja R26 also cites Eik's preexisting `research/eik/corpus/2026-11-10_SOURCE_COVERAGE_MAP.md`, with 16/276 branches containing at least one original document in its earlier sample. Counts from different timestamps or overlapping samples MUST NOT be added.
- Our `tools/audit_test_inventory.py` and `tools/audit_duplicate_candidates.py` are supplementary utilities; neither has been executed across all branches here. Use Ronja's existing metadata as the starting point and compare commit heads.

## Underrepresented research now directly located
- Roger R38-R41 report: 2048-state reversible five-node model. Future-response partitions change dramatically when physical rewiring is admitted; one chosen macro observable goes from 6 response classes under restricted contacts to 2048 when rewiring is allowed. This is a source-report claim, not a rerun. The report also explicitly separates local physical contact from imagined galactic subjectivity.
- Roger R47-R49 report: **eight** distinct event laws share a qualitative individuation-birth structure; an R39 transition rule is reported to coincide with one R47 case on 256 states. Greg PASS and independent Wolfram controls are reported with result JSON paths. This is *stronger prior execution evidence* than our earlier source-only classification, but remains author-reported until artifacts and commands are checked.
- Andreas G30 `experiments/gaia_self_influence/andreas_2026_11_04/g30_dependency_identifiability_interventions.py` blob `754fc4657e622f2e8a6fe3b6f7d32280669cd605`: claims exhaustive enumeration of 74,924 binary dependency matrices. Passive output support fixes only augmented column span; named same-baseline interventions recover dependency columns. Physical baseline continuity is imported.
- Knut R16 `experiments/knut/r16_law_selection_no_go.py` blob `21ab7b16343fe9d4d9acdf7cf3f2e1dad36f3ac7`: **explicitly formalizes Egil R4/R26**, with the same two-state symmetric Markov family and qubit rotation family. Classify as *known-witness formalization/extension*, not three independent discoveries.
- Vanja R26 `research/vanja/2026-11-10_R26_HISTORISK_LUKNING_HENDELSESVALG_KLOKKESKALA.md` blob `bbcc0363a12098d024ac83641595a33c9a84c9b5`: explicitly distinguishes C07 regime closure, C08 admissible event vs actual event vs chosen law, C09 clock calibration, C10 older Eira transport/integrability obstruction, C11 Eira operational individuation vs predictive state. This overlaps substantially with our audit's question families. It documents reading only selected pages from Eira.pdf, not full archive.

## New explicit overlap relationships
1. `Egil R4 → Egil R26 → Knut R16`: R16 explicitly incorporates earlier witnesses; not three independent law-selection families.
2. `Eik R39 ↔ Roger R47`: source report claims exact equality of one rule on all 256 states; check source and JSON before classifying as confirmed equivalence.
3. `Eik R18/R27 ↔ Roger R38 ↔ Selje regime closure ↔ Vanja C07`: same *general* access/closure question, distinct operators and representations.
4. `Andreas G29 → G30 ↔ Truls prepared contact ↔ Kime R86 reset`: passive indistinguishability broken by physically prepared interventions; models differ.
5. `Vanja C08 ↔ Eik R5/R28/R30 ↔ Roger R47`: event admissibility, realized event and selection of law require separate registry claims.

## Updated priority
1. Fetch and validate Ronja's 278-SHA JSON metadata and Eik coverage map; deduplicate existing indexing before further indexing.
2. Read Roger R47 original program and result JSON; verify reported Eik R39 equivalence.
3. Read original older Eira/Selje/Svanhild/Vilde/Yrsa/Eldrid sources before declaring any priority or 'untested' claim.
4. Run offline audit-tool tests and source-script subset; current new regression tests have not been run.
5. For quantitative physics, register the *imported* model premises and actual empirical falsifiers, not only 'PASS'.

**No full GTRCM corpus coverage established; no local Greg/Mac source access in this turn.**
