# META-AUDIT: audit the mapping itself (2026-11-10)

## Purpose and scope
This is a review of the *audit method*, not another claim that GTRCM physics has been solved. I re-fetched the seven current mapping documents (`REPEATED_QUESTION_MAP`, `PASS4` ... `PASS9`) from `audit/test-coverage-index-2026-11-10` and checked their source-level scope and limitations. Earlier `SOURCE_AUDIT_PASS2`, `TEST_COVERAGE_STARTER`, and `CROSS_BRANCH_CLAIM_LEDGER` are separate predecessor artifacts and not part of the seven-document recount.

## Audit inventory
| Artifact | What it adds | Original program bodies reported as newly read | Key weakness |
|---|---|---:|---|
| `REPEATED_QUESTION_MAP.md` | Seven broad repeated questions, earlier source references | no reliable incremental count | Mixed body-read evidence and filename-only references |
| `REPEATED_QUESTION_PASS4.md` | Mass, clock, source, intervention | 8 | Overlapping conceptual claims, not code equivalence |
| `REPEATED_QUESTION_PASS5.md` | Finite/global, infinity, geometry, field law | 10 | One branch dominates, standard physics premises imported |
| `REPEATED_QUESTION_PASS6.md` | Memory, measurement, causal order, phase | 8 | Cross-topic analogies may look like repeated tests |
| `REPEATED_QUESTION_PASS7.md` | Scale and relativity, two direct model-reuse edges | 8 | Reuse established by inspection, not executable equivalence |
| `REPEATED_QUESTION_PASS8.md` | Gauge, complex QM, law underdetermination | 8 | Corrective dependencies need formal dependency graph |
| `REPEATED_QUESTION_PASS9.md` | Empirical-contact classification, collective tomography | 5 | No raw data or actual run verified |

**Reported 47 newly inspected program bodies in PASS4–9** (8+10+8+8+8+5). This is a sum of *reported reads*, not a deduplicated number of unique source blobs or independent experiments. The initial map and earlier passes add additional reads but are not safely additive without checking overlaps.

## What was actually verified in this meta-pass
- All seven mapping files exist at the cited branch and were fetched successfully.
- Their reported boundaries and source hashes are written in the artifacts.
- No runtime evidence was obtained in this meta-pass.
- The branch-wide tree/duplicate inventory has **not** been executed, so there is no established global denominator or duplicate fraction.

## Methodological errors to correct
1. **Counting passes instead of coverage.** Nine numbered passes do not equal nine independent confirmations, nor full coverage.
2. **Counting inherited files as distinct attempts.** Branch compare lists inherited files; distinct blob SHA, origin commit, and actual research intent are needed.
3. **Conflating three relations:** (a) exact same blob, (b) same mathematical witness reused/extended, (c) similar question but independent counterexample. Only (a) is mechanically decidable by hash.
4. **Broad clusters as false duplication:** 'same access problem' can link GHZ, memory and causal probes without making their propositions equivalent. Every edge must specify what is the same.
5. **Unverified execution:** Source assertions, comments and PASS strings are not test-run logs; dataset checksums written in code are not checksums verified in this audit.
6. **Survivorship and sampling bias:** Passes 4–9 focused heavily on Eik/Egil/Kime branches. Earlier branch enumeration showed 278 branches, but many researchers and older branch families are underexamined. The number 278 is a dated snapshot, not current full-tree coverage.
7. **Potential self-confirmation:** Later summaries may cite earlier summaries rather than independent code. A claim ledger must link each claim to source blobs, not only audit prose.
8. **Physical ontology imported:** A conditional derivation using Hilbert, Born, spacetime, metric, CTMC or a prechosen probability space must not be classified as a GTRCM-from-P0 derivation.
9. **External citations unverified:** Dataset DOIs and MD5s were extracted from source comments; no external verification was performed.
10. **Negative result scope:** A finite counterexample refutes a universal implication with its stated assumptions, not every possible microphysical theory.

## Revised classification
Each investigation should have fields:
- `claim_id`, `question_id`, `source_branch`, `path`, `blob_sha`, `origin_commit` (unknown until traced)
- `premises_imported`, `observable`, `intervention`, `model_family`, `result_type` (DER/NEG/DEM/REP/OPEN)
- `evidence_level`: filename / code-read / locally-executed / raw-data-verified / independently-replicated / novel-prediction-tested
- `relation_to`: exact-content / same-witness / correction / extension / independent-counterexample / conceptual-analogy
- `equivalence_scope` and `falsifier`; `uncertainty`.

## Concrete audit of the audit
- **Verified direct same-model edges:** Eik R45→R104 (inverse-limit dyadic successor), Eik R78→R80 (common clock/phase scaling). These are source-inspection findings, not exact-content duplicates.
- **Verified explicit correction edges:** Eik R83→R84 (J²=-I insufficient without compatibility), Eik R96→R98 (automorphism group vs all label-coordinate relabelings). These should be tracked as corrections, not independent corroborations.
- **Three empirical contact designs:** Egil R25, R27, R33; R25 is a reported-number benchmark, R27/R33 are raw-data audit code, no actual data execution independently established.
- **Repeated conditional Born approaches:** Egil R7, Eik R58/R64, Kime R67; they import different premises and do not count as four independent derivations from P0.

## Priority change
**Stop producing pass-numbered thematic summaries as the main output.** Next deliver a machine-readable *source registry* and explicit relation edges with source hashes; then deduplicate by hash and origin, stratify branch sampling, execute a subset and verify datasets. Report coverage as (unique verified blobs / all eligible blobs), with denominator unknown until inventory runs. Do not claim completeness before that.

## Boundaries
This document is an audit of seven existing audit documents and their evidence categories. It is **not** a complete history review or global experiment inventory.
