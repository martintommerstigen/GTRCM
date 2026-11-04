# Andreas G22 integration — separate temporal certification and recovery rights in RustWorld

**Dato:** 2026-11-04  
**Gren:** `integration/andreas-g22-temporal-budget-rights-2026-11-04`  
**Base:** `integration/andreas-g21-temporal-continuity-rustworld-2026-11-04`  
**Forskningsgrunnlag:** Andreas G22, PR #60.

## Hvorfor egen gren

G21-integrasjonen er bevart som et rent 127-testers checkpoint.

G22 endrer ikke World-policyer. Den utvider bare `temporal.rs` med eksplisitte feilbudsjett-rettigheter.

## Nye API-er

`TemporalBudgetRights`

bevarer:

- `assumed_bad_audit_budget`
- `edge_connectivity`
- `can_certify_zero_drift_if_observed_zero`
- `can_recover_arbitrary_drift`

Nye metoder:

- `budget_rights(t)`
- `licenses_zero_drift_under_error_budget(t)`
- `can_recover_arbitrary_drift_under_error_budget(t)`
- `edge_connectivity_research()`

Den eksakte edge-connectivity-beregningen er med vilje avgrenset til **<=12 noder**, fordi forskningsimplementasjonen enumererer vertex bipartitions.

Current RustWorld research worlds bruker fire noder.

## Semantisk skille

For audit-error budget (t):

[
	ext{zero certificate}
iff
lambda>t
]

mens

[
	ext{arbitrary recovery}
iff
lambda>2t.
]

Disse lagres og testes som to forskjellige boolske rettigheter.

Ingen generell `continuity=true` blir introdusert.

## Fem nye Rust-tester

1. P4 kan ikke sertifisere zero drift mot én dårlig audit.
2. C4 kan sertifisere zero drift mot én dårlig audit, men kan ikke rekonstruere vilkårlig drift.
3. K4 skiller budget1- og budget2-recovery.
4. Nonzero temporal report kan aldri lisensiere zero drift bare fordi topologien er sterk.
5. K6 kan rekonstruere vilkårlig drift under budget2.

## Greg-verifikasjon

Rogers R36-base var tidligere uavhengig verifisert:

- **120/120 PASS**

G21 temporal module:

- **127/127 PASS**

G22 temporal budget rights:

- **132/132 Rust tests PASS**
- **0 failed**
- doctests **PASS**
- offline release build **PASS**
- exit code **0**

## Viktigste arkitekturkonsekvens

C4 viser hvorfor én generell «robust continuity»-status er feil.

Med fire noder og én mulig dårlig temporal audit:

- C4 kan robust si:
  > observed all-zero implies true relational zero-drift.
- C4 kan ikke robust si:
  > denne vilkårlige nonzero driften er den sanne driften.

RustWorld må derfor lagre **hvilken inferensrett** en continuity-topologi faktisk gir.

## Hva grenen fortsatt ikke gjør

- Ingen ny World-policy.
- Ingen nye journal-events.
- Ingen Core-owned temporal inquiry.
- Ingen produksjons-Skin.
- Ingen automatisk cross-epoch G19-aggregasjon.
- Audit-error budget er fortsatt REP og ikke lært.

Dette er med vilje.

Neste gren kan bygge journal/World på toppen uten å miste dette rene checkpointet.

**Bevar pilene.**
