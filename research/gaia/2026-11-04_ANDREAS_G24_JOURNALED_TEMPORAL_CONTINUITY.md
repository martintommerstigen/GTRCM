# Andreas G24 — Journaled temporal continuity in opt-in RustWorld G12

**Dato:** 2026-11-04  
**Gren:** `integration/andreas-g24-journaled-temporal-continuity-2026-11-04`  
**Base:** G23 temporal explanation-set integration on Roger R36 lineage.  
**Status:** ENG / REP / DEM / NEG. Ikke produksjons-Skin og ikke generell fysisk identitet.

## 1. Fra modul til historikk

G21–G23 var isolerte Rust-moduler.

G24 lager en ny opt-in World-policy:

`G12`

som viderefører Rogers G11 active/witness inquiry, men legger til en **separat, eksplisitt temporal continuity bridge**.

Journalrekkefølge alene oppretter aldri denne broen.

## 2. Nye World-felt

`temporal_bridge: Option<TemporalContinuityLedger>`

`temporal_budget: Option<usize>`

Ved G12 genesis er:

`temporal_bridge = None`

uansett hvor mange øvrige journal-events som senere skjer.

## 3. Ny eksplisitt bridge-hendelse

```
TB;FROM_EPOCH;TO_EPOCH;ERROR_BUDGET
```

Krav:

- G12 world;
- forskjellige, validerte epoch IDs;
- eksplisitt audit-error budget;
- budget innen research cap;
- bare én bridge i denne første World-versjonen.

Outcome:

`MODEL_PREMISE_NOT_IDENTITY_PROOF`

Dermed er «from→to» en journalført premiss-/målestruktur, ikke identitet gitt av event-index.

## 4. Temporal report

```
TR;NODE_A;NODE_B;CHANGED;PROVENANCE
```

Krav:

- G12;
- bridge må allerede finnes;
- binær changed-bit;
- gyldige nodes;
- provenance.

Etter hver report beregnes den aktuelle G23 explanation set under det lagrede budsjettet.

Outcome bevarer:

- state;
- candidate count;
- budget premise.

## 5. Decline

```
TD;NODE_A;NODE_B;PROVENANCE
```

Decline går til ledgerens `refused`-sett.

Det blir **ikke**:

`changed=0`

og oppretter ingen continuity-report.

Outcome:

`NO_CONTINUITY_REPORT_CREATED`.

## 6. G11 videreføres

G12 beholder Rogers G11 active probe loop:

- `PW` witness-linked answers aksepteres for G11/G12;
- `P11G` permission svar aksepteres for G11/G12;
- `choose_active_probe` kjører for G10/G11/G12;
- `advance` bruker G11/G10 active inquiry-linjen også i G12;
- CLI witness/status/predict er utvidet til G12.

Temporal continuity erstatter dermed ikke den eksisterende inquiry-linjen.

Den legges til som separat, kildebevart struktur.

## 7. CLI

Nye commands:

- `init-v12`
- `temporal-open HOME FROM TO BUDGET`
- `temporal-observe HOME A B 0|1`
- `temporal-decline HOME A B`
- `temporal-status HOME`

`temporal-status` viser:

- from/to;
- budget;
- reports/refusals;
- G23 explanation-state;
- alle candidate full-pair-change patterns;
- hvilke audits hver kandidat krever som feil.

## 8. Rust-regresjon

På den uavhengig verifiserte Roger R36-linjen:

- R36: 120
- G21: 127
- G22: 132
- G23: 137
- G24: **142/142 Rust tests PASS**
- **0 failed**
- doctests **PASS**
- offline release build **PASS**
- exit code **0**

Fem nye World-tests:

1. G12 krever eksplisitt bridge før temporal reports.
2. K4 one-bit report + budget1 gir ZeroOnly.
3. decline er ikke report0.
4. G11 avviser G12-events uten state-endring.
5. G12 beholder G11 active-probe loop.

## 9. Fersk end-to-end — ZeroOnly

Ny G12 world.

Events:

1. genesis
2. `TB epoch0→epoch1 budget1`
3–8. alle seks K4 temporal pair reports, med nøyaktig én observert 1.

Status:

- reports = 6
- refused = 0
- state = **ZeroOnly**
- candidates = **1**

Den eneste kandidaten har:

- full relational drift = 0 på alle seks pairs;
- required audit error:
  `mentor_lek ↔ mentor_ro`.

Dette er G23s instance-specific resultat i faktisk journal.

Replay:

- **PASS**
- event_replay = **8**
- head =
  `c02bb49b37f1ead7994e8a404fd72a9916ee958e3ba3250f917b72318be4a60e`

## 10. Fersk end-to-end — Ambiguous

Ny G12 world.

Bridge budget1 + C4 continuity reports med samme one-bit-form.

Status:

- reports = 4
- state = **Ambiguous**
- candidates = **4**

Replay:

- **PASS**
- event_replay = **6**
- head =
  `a46e3cad315c97cd47c9699720d187fe9de112317be918c70f8b0c7d7bbb74c3`

Samme lokale report-form som i ZeroOnly-verdenen gir altså en annen epistemisk tilstand fordi audit-topologien er svakere.

## 11. Fersk end-to-end — decline

Ny G12 world:

- bridge åpnet;
- én report lagret;
- neste pair audit eksplisitt declined.

Status:

- reports = **1**
- refused = **1**
- explanation-state = Ambiguous
- candidates = 8

Outcome:

`NO_CONTINUITY_REPORT_CREATED`

Replay:

- **PASS**
- event_replay = **4**
- head =
  `037b8a91a8029a630959f230171d6fc89add9cfa692bf683796f4f6cfbc1e119`

## 12. Fersk NEG — report uten bridge

Ny G12 world.

Ingen `TB`.

Forsøk:

`temporal-observe ...`

Resultat:

- process exit = 2
- `RustWorld Zero refused: no temporal bridge open`

Journalen inneholder fortsatt bare genesis.

Replay:

- **PASS**
- event_replay = **1**
- head =
  `ca492bb6522be49fd266cae27ceeb1bdded575c6ca751915bc638b448996f6fe`

Dette er en direkte kontroll av:

[
	ext{journal order}

otRightarrow
	ext{continuity}.
]

## 13. Hva som fremdeles er eksternt

G24s operator velger:

- epoch pair;
- error budget;
- hvilke pair-audits som utføres;
- report/decline gjennom lokal test-CLI.

Dermed er det ennå ikke Core-owned temporal inquiry.

Dette er med vilje.

G24 etablerer først et replay-sikkert dataspråk for temporal continuity.

## 14. Neste steg

Nå kan Core få lov til å velge **hvilken temporal pair-audit** som er mest diskriminerende mellom de levende G23-kandidatene.

Det bør ikke optimalisere en skjult truth-label.

For hver tilgjengelig unauditert pair (e) kan Core simulere:

- report 0 → ny explanation set
- report 1 → ny explanation set

og velge kanten som minimerer den verste gjenværende kandidatmengden, med eksplisitt hensyn til at audit-error budget gjør kandidatsettene overlappende.

Skin kan deretter:

- svare;
- decline;
- tie.

Det er neste GTRCM-inquiry-loop.

**Bevar pilene.**
