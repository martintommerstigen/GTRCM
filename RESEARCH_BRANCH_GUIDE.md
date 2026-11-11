# GTRCM — research branch discovery and provenance guide

> This file is a navigation entrypoint, not a claim that every branch has been read or that the theory is complete.

## Start here

- [All branches (live GitHub view)](https://github.com/martintommerstigen/GTRCM/branches)
- [All branches filtered by research](https://github.com/martintommerstigen/GTRCM/branches/all?query=research)
- [Canonical premises](GTRCM_KANONISK_GRUNNPROGRAM.md)
- [Research method](METHOD.md)
- [Negative results](NEGATIVE_RESULTS.md)
- [Open problems](OPEN_PROBLEMS.md)

**Do not work from `main` alone.** Much original research is isolated in unmerged branches. The branch list changes; a snapshot is not complete historical coverage.


## Verified prior-work handoff — check before proposing experiments

**[11 November 2026: previously investigated physical discriminators, original sources, correction chain, and evidence status](research/audit/2026-11-11_VERIFIED_PRIOR_WORK_HANDOFF.md).** This answers whether blind physical discriminator protocols were already investigated (**yes**), and distinguishes them from an independently verified prospective GTRCM numerical prediction (**not verified in checked sources**). Start there rather than repeating Roger R47, Eira B129/B130, Egil R27/R31/R33, or Vanja R27b. Future investigators should append source-verified corrections, not erase earlier provenance.

## Existing cross-branch audits — read BEFORE proposing new research

The branch `audit/test-coverage-index-2026-11-10` contains these source-grounded reports:

- [Existing inventories and overlap](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_EXISTING_INVENTORY_AND_OVERLAP_INTEGRATION.md)
- [Repeated question map](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_REPEATED_QUESTION_MAP.md)
- [Test coverage starter](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_TEST_COVERAGE_STARTER.md)
- [Cross-branch claim ledger](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_CROSS_BRANCH_CLAIM_LEDGER.md)
- [Negative result dependencies](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_NEGATIVE_RESULTS_DEPENDENCY_SYNTHESIS.md)
- [Meta-audit: limitations of the audits](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_META_AUDIT_OF_MAPPING.md)
- [Historical empirical holdouts and preregistration](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_PREREG_HOLDOUT_HISTORICAL_VERIFICATION.md)

Other important branch entrypoints:

- [Cross-branch ledger branch](https://github.com/martintommerstigen/GTRCM/tree/audit/cross-branch-claim-ledger-2026-11-10)
- [Interface physics](https://github.com/martintommerstigen/GTRCM/tree/research/current-r1-interface-physics-2026-11-06)
- [Knut law-selection no-go](https://github.com/martintommerstigen/GTRCM/tree/research/knut-r16-law-selection-no-go-and-completion-2026-11-06)
- [Egil coinductive individuation](https://github.com/martintommerstigen/GTRCM/tree/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05)
- [Eik source coverage work](https://github.com/martintommerstigen/GTRCM/tree/research/eik-kilde-retur-corpus-audit-2026-11-10)

## Minimum protocol for a new investigator

1. Read canonical premises and method, then negative results.
2. Enumerate **all current branch names and head SHAs** (paginated); inspect full trees, noting truncated trees and unavailable branches.
3. Read the existing audits before duplicating an index. Prior audit snapshots counted 276–279 branches; a new enumeration on 2026-11-11 returned **312**. These are different snapshots, not contradictory counts.
4. Before calling a question new, search original source bodies, experiments, result artifacts, relevant older branches and earlier claim/correction chains. Search by *assumptions, intervention, observable and falsifier*, not only terminology.
5. Distinguish exact duplicate blobs, reused mathematical witnesses, extensions, corrections, conceptual analogies, independent counterexamples and independently reproduced physical results.
6. Mark evidence precisely: filename-only / source read / execution reported / independently executed / raw-data verified / prospective prediction tested. Never treat a source-code `PASS` string as independent verification.
7. Record imported physics and representation assumptions; distinguish ONT/REP/DER/GEN/NEG/OPEN. Preserve negative results and provenance; **bevar pilene**.
8. If local Greg/Mac files or prior conversations are unavailable, explicitly report missing coverage; do not infer absence.

## Known research themes (not a completeness claim)

- Law selection: Egil R4/R26, Eik R13/R46, Svanhild, Knut R16/R17, Roger R47.
- Event selection: Eik R5/R28/R30 and Andreas AB6.
- Conditional Born arguments: Egil R7, Eik R58/R64, Kime R67.
- Clock calibration and rate: Egil R27/R31, Knut R17, Selje, Vega.
- Mass, inertia and source: main negative results, Kime R60, Vanja mass studies, Egil R24.
- Access, individuation and predictive closure: Kaja, Eik, Roger R38–R41, Selje, Svanhild.
- Prepared causal intervention: Andreas G29/G30 and related work.
- Empirical contacts: Egil R15c/R25/R27/R31/R33, Vanja R24c/R25c; provenance and actual data execution must be checked.

## Scope warning

This guide was assembled from branch enumeration, comparisons and selected audit originals, **not** a read of every source file in every branch. The existing audits explicitly reject claims of full corpus coverage. Branch names and reports are navigation, not proof. New investigators must verify originals.
