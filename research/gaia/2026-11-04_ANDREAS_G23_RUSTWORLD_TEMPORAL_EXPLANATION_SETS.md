# Andreas G23 integration — temporal list decoding on Roger R36 RustWorld

**Dato:** 2026-11-04  
**Gren:** `integration/andreas-g23-temporal-explanation-sets-rustworld-2026-11-04`  
**Base:** G22 temporal-budget-rights integration.  
**Forskningsgrunnlag:** G23, PR #62.

## Ny kontrakt

G22 kunne svare hvilke temporal continuity-rettigheter topologien garanterer i verste fall.

G23 legger til den konkrete, report-spesifikke forklaringsmengden.

For observerte continuity-reports (r) og eksplisitt audit-error budget (t):

[
Q_t(r)={qin C(G):d_H(r,q)le t}.
]

Rust representerer dette som:

`TemporalExplanationSet`

med:

- `assumed_bad_audit_budget`
- `state`
- `candidates`

`TemporalExplanationState`:

- `Contradiction`
- `ZeroOnly`
- `UniqueNonzero`
- `Ambiguous`

## Kandidater bevarer pilene

En `TemporalDriftCandidate` inneholder ikke en intern bitmask som eneste identitet.

Den bevarer:

- gauge-fiksert `canonical_node_drift`;
- predikert change på faktisk auditerte pairs;
- `full_pair_change` på alle nodepar;
- `required_audit_errors`: nøyaktig hvilke observerte audits som må være feil for kandidaten.

Dermed er kandidaten lesbar og reviderbar uten å kjenne intern edge-rekkefølge.

Global complement er eksplisitt kvotientert ved å feste første nodes driftbit til 0.

## Forskningsgrenser

List-decoderen er bevisst avgrenset:

- maks 16 noder;
- maks audit-error budget 8.

Dette er laboratoriekode, ikke produksjonsdecoder.

## Fem nye Rust-tester

1. K4 med én observert 1 og budget1 gir `ZeroOnly`; den ene edge-en står som nødvendig auditfeil.
2. C4 med samme one-bit-form og budget1 gir `Ambiguous` med fire kandidater.
3. K4: å øke budget1→budget2 kan gjøre `ZeroOnly` om til `Ambiguous` uten at observasjonen endres.
4. K4 exact-two-only syndrome under budget1 gir `Contradiction`, ikke force-fit; budget2 gjør det forklarbart.
5. Kandidatrepresentasjonen bruker navngitte nodepar og canonical node-drift, ikke edge-index som epistemisk identitet.

## Greg-verifikasjon

På den tidligere uavhengig verifiserte Roger R36-basen:

- R36 baseline: **120/120 PASS**
- G21 temporal module: **127/127 PASS**
- G22 budget rights: **132/132 PASS**
- G23 explanation sets: **137/137 Rust tests PASS**
- **0 failed**
- doctests **PASS**
- offline release build **PASS**
- exit code **0**

## Viktigste nye software-egenskap

RustWorld kan nå skille:

> Topologien er sterk nok til å garantere en type inferens i verste fall.

fra:

> Denne konkrete report-vektoren har faktisk én / flere / ingen kompatible temporal driftforklaringer under budsjettet.

Det er nødvendig for neste journalsteg.

For eksempel:

- K4 + t=1 + én report-bit=1:
  `ZeroOnly`.
- C4 + t=1 + samme lokale report-form:
  `Ambiguous`.

Å bruke bare `edge_connectivity` ville slettet denne forskjellen.

## Neste sikre steg

En ny opt-in World-policy kan nå journalføre:

1. eksplisitt `from_epoch → to_epoch`;
2. audit-error budget som REP;
3. pair continuity-report + provenance;
4. decline / silence separat;
5. hele explanation-state etter replay.

Cross-epoch evidence må ikke aggregeres under fixed baseline med mindre den konkrete explanation-state faktisk lisensierer det.

**Bevar hele forklaringsmengden.**
