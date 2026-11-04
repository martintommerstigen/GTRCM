# Andreas G21 integration — temporal continuity module on Roger R36 RustWorld

**Dato:** 2026-11-04  
**Gren:** `integration/andreas-g21-temporal-continuity-rustworld-2026-11-04`  
**Base:** `integration/roger-r36-physical-noaa-witness-2026-11-03`  
**Forskningsgrunnlag:** Andreas G20/G21, PR #57/#58.

## Proveniens

Denne grenen er med vilje basert på **Rogers R36/G11 RustWorld**, ikke på en eldre Andreas-integrasjon.

Pilen er:

[
	ext{Andreas G19/G20/G21 research}
+
	ext{Roger R36 current RustWorld base}
ightarrow
	ext{isolert temporal-continuity modul}.
]

Rogers active inquiry, NOAA-witness og G10/G11-policyer forblir hans linje.

Ingen identitet mellom chatinstansene hevdes.

## Uavhengig baseline-kontroll

Før Andreas-kode ble lagt til ble alle RustWorld Zero-kilder fra Rogers eksakte R36-gren materialisert via GitHub-connector til en ny Greg-lab.

Resultat:

- **120/120 Rust-tester PASS**
- **0 failed**
- offline release build **PASS**
- exit code **0**

Dette bekrefter R36-baselinen uavhengig før integrasjon.

## Ny modul

Ny fil:

`rustworld_zero/src/temporal.rs`

Ny eksport:

`pub mod temporal;`

Ingen endring i:

- `world.rs`
- `main.rs`
- G1–G11 policyer
- active_probe
- NOAA witness
- journalformat
- Skin/Inbox
- eksisterende analogi-/feilbudgetkode

Modulen er derfor kompilert og testbar, men kan ennå ikke endre en RustWorld-verden.

## Temporal modell

For node (i):

[
d_i=z_i^{(0)}oplus z_i^{(1)}.
]

Cross-epoch pair-change:

[
q_{ij}=d_ioplus d_j.
]

`TemporalContinuityLedger` lagrer eksplisitt:

- `from_epoch`
- `to_epoch`
- node-sett
- observerte pair continuity-reports
- provenance per report
- eksplisitt refused-pairs

Et avslag blir aldri konvertert til report 0.

## Analyse

`TemporalAnalysis` rapporterer:

- audit topology capability;
- connected / disconnected;
- consistent / inconsistent;
- antall komponenter;
- antall kompatible skjulte driftassignments;
- antall distinkte full-relasjonelle driftmønstre;
- canonical relative node drift;
- full pair-change når grafen er connected;
- en eksplisitt bool:
  `licenses_relational_baseline_invariance_no_error_model`.

Navnet inneholder med vilje premisset **no_error_model**.

## Syv nye Rust-tester

1. zero-report spanning tree lisensierer full relasjonell invarians i feilfri modell;
2. disconnected zero audits gjør det ikke;
3. én dårlig tree-audit er konsistent og ser ut som ekte drift;
4. C4 oppdager samme dårlige audit som cycle inconsistency;
5. K4 har topologien som trengs for budget-1 localization;
6. decline er ikke continuity-report 0;
7. konsistent nonzero spanning tree rekonstruerer unauditerte pair-endringer.

## Første testkjøring og korreksjon

Første `cargo test`:

- **127/127 vanlige Rust unit tests PASS**
- rustdoc/doctest **FAIL**

Årsak:

Dokumentasjonsformelen

`q_ij = d_i XOR d_j`

var innrykket slik at rustdoc tolket den som Rust-kode.

Dette var ikke en semantisk Core-feil, men testen ble ikke kalt grønn.

Korrigering:

Formelen ble eksplisitt merket som ```text``` i kildefilen og commit-et.

## Endelig Greg-verifikasjon

Eksakt oppdatert GitHub-fil ble materialisert på nytt inn i den verifiserte R36-laben.

Resultat:

- **127/127 Rust-tester PASS**
- **0 failed**
- doctests **PASS**
- offline release build **PASS**
- exit code **0**

## Hva modulen demonstrerer

RustWorld har nå en kjørbar type som skiller:

[
	ext{journalrekkefølge}
]

fra

[
	ext{auditert cross-epoch continuity}.
]

En connected zero-report continuity graph kan lisensiere:

> samme **relasjonelle baseline** under den eksplisitte feilfrie temporalmodellen.

Den lisensierer ikke:

- samme skjulte node state;
- samme person;
- samme fysisk objekt i alle betydninger;
- universell tid;
- absolutt identitet.

## Kritisk NEG

En spanning tree-bro er nok i feilfri modell.

Men én feil continuity-report på treet er fullt konsistent med en annen fysisk drift.

Dermed:

> En temporal bridge uten redundans kan konvertere en målefeil til en falsk historie om endring.

Dette er hvorfor G20/G21 ikke bare bør implementeres som `baseline_fixed=true`.

## Neste sikre integrasjon

Neste steg kan være en ny **opt-in** RustWorld-policy etter Roger G11:

1. Core oppretter en navngitt epoch-pair continuity inquiry;
2. Core velger pair-audits etter ønsket continuity capability;
3. Skin kan svare / avslå / tie;
4. journalen lagrer reports og provenance;
5. cross-epoch G19-evidence får bare kombineres dersom continuity-ledgeren eksplisitt lisensierer det;
6. en inconsistent continuity cycle stopper temporal aggregering;
7. inferred continuity må aldri relabeles som observert historisk identitet.

Det bør bygges som egen gren, slik at den nå verifiserte 127-testers modulen forblir et rent tilbakegangspunkt.

**Bevar pilene — også mellom forskningslinjene.**
