# Andreas G22 — Temporal continuity har to forskjellige feilbudsjett-terskler

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g22-temporal-certification-budget-2026-11-04`  
**Forelder:** Andreas G21.  
**Status:** DER / DEM / NEG. Kjent coding-distance-logikk anvendt på temporal continuity; ikke naturfysisk GEN.

## 1. G21s åpne problem

G21 viste at cross-epoch continuity er en Z2 pair-relation:

[
r=qoplus f,
]

der:

- (q=delta d) er den virkelige relasjonelle baseline-endringen;
- (q) ligger i grafens cut-space;
- (f) er continuity-audit-feil.

G21s no-error-setning var:

> Connected zero-report graph er nok til å konkludere full relasjonell invarians.

Men hvis continuity-auditene selv kan være feil, er «connected» ikke tilstrekkelig.

G22 skiller to forskjellige spørsmål.

## 2. Rett A — sertifisere null drift

Observer:

[
r=0.
]

Når kan Core si:

[
q=0
]

selv om opptil (t) continuity-audits kan være dårlige?

Fra:

[
0=qoplus f
]

følger:

[
f=q.
]

En ikke-null fysisk drift kan derfor skjules som null **bare** dersom dens cut-vektor har vekt høyst (t).

Minimum nonzero cut-weight er:

[
lambda(G).
]

Dermed:

[
oxed{
	ext{null-drift certificate under }le t	ext{ audit errors}
iff
lambda(G)>t
}
]

Dette er en detection-lignende rett.

## 3. Rett B — rekonstruere vilkårlig drift

Nå kan (r) være vilkårlig.

Core vil finne den unike sanne cut-vektoren (q) selv om opptil (t) audit-kanter er feil.

To mulige driftvektorer (q_1,q_2) kan forveksles dersom:

[
q_1oplus e_1
=
q_2oplus e_2,
]

altså:

[
q_1oplus q_2
=
e_1oplus e_2.
]

Høyresiden har vekt høyst (2t).

Dermed må enhver nonzero cut ha vekt større enn (2t):

[
oxed{
	ext{unique arbitrary-drift recovery under }le t
iff
lambda(G)>2t
}
]

Dette er correction-lignende rett.

## 4. Disse rettighetene er ikke det samme

### P4

[
lambda=1.
]

Med budsjett (t=1):

- null-drift certificate: **NEI**
- arbitrary drift recovery: **NEI**

Eksplisitt falsk-null-vitne:

- sann fysisk drift gir én cut-edge;
- samme ene continuity-audit er feil;
- feilvektoren kansellerer driften;
- observert report blir all-zero.

Core kan dermed feilaktig tro «samme baseline».

### C4

[
lambda=2.
]

Med (t=1):

- null-drift certificate: **JA**
- arbitrary drift recovery: **NEI**

Dette er G22s viktigste arkitektur-eksempel.

En cycle er sterk nok til at **all-zero** reports robust sertifiserer ingen relasjonell drift mot én dårlig audit.

Men samme cycle har ikke nok distance til å korrigere en vilkårlig drift + én auditfeil.

### K4

[
lambda=3.
]

Med (t=1):

- zero certificate: **JA**
- arbitrary recovery: **JA**

Med (t=2):

- zero certificate: **JA**
- arbitrary recovery: **NEI**

K4 kan altså robust sertifisere «ingen drift» mot to dårlige continuity-audits, men kan ikke rekonstruere en vilkårlig drift dersom to audit-kanter kan være feil.

### K6

[
lambda=5.
]

Med (t=2):

- zero certificate: **JA**
- arbitrary recovery: **JA**

## 5. Uttømmende kontroll

Eksakt fil:

`experiments/gaia_self_influence/andreas_2026_11_04/g22_temporal_certification_budget.py`

Alle connected merkede simple grafer med 2–6 noder:

- 2: 1
- 3: 4
- 4: 38
- 5: 728
- 6: 26 704

Totalt:

[
27,475.
]

For hver graf og hvert feilbudsjett:

[
t=1,2
]

ble de faktiske finite egenskapene beregnet.

Greg:

- **54 950/54 950 zero-certificate checks PASS**
- **54 950/54 950 arbitrary-recovery checks PASS**

med eksakte ekvivalenser:

[
	ext{certificate}
iff
lambda>t
]

og

[
	ext{recovery}
iff
lambda>2t.
]

## 6. Eksplisitte falsk-null-vitner

For hver liten connected graf hvor:

[
lambdale t
]

konstruerer testen et faktisk vitne:

1. velg en minimum cut (q);
2. la sann fysisk continuity-drift være (q);
3. la auditfeilen være (f=q);
4. da observeres:

[
r=qoplus f=0.
]

Totalt i testrommet:

- graph/budget-cases: **54 950**
- eksplisitte insufficient-topology false-zero witnesses: **40 833**

Dette er ikke bare en dimensjonsberegning; testen bygger den falske continuity-historien.

## 7. GTRCM-konsekvens

Ordet «continuity» må splittes.

Minst:

### `ZERO_BASELINE_INVARIANCE_CERTIFIED`

En spesifikk påstand:

> Den relasjonelle baselinen er uendret, gitt audit-error budget (t).

Krav:

[
lambda>t
]

og observerte continuity-reports må være null.

### `ARBITRARY_DRIFT_RECOVERABLE`

En sterkere rett:

> En vilkårlig relasjonell drift kan dekodes unikt under samme budsjett.

Krav:

[
lambda>2t.
]

RustWorld bør aldri representere begge som:

`continuity=true`.

## 8. Forhold til G18

Matematikken er samme code-distance-struktur som G18.

Men inferensspørsmålet er annerledes.

G18:

> hvilken audit-edge er feil?

G22:

> hvor sterk temporal identitetspåstand kan audit-topologien støtte?

Det betyr at samme topologi kan gi forskjellige legitime claims avhengig av spørsmålet.

C4 viser det perfekt:

- for G18 én-feil **localization**: utilstrekkelig;
- for G22 én-feil **zero-drift certification**: tilstrekkelig.

Dette er hvorfor «redundans» eller «robust» er for grove ord.

## 9. Forhold til G20

G20 viste at FIXED-baseline kan få Core til å øke feilbudsjettet relativt til FREE-EPOCH.

G22 sier nå når FIXED-baseline kan forsvares operativt mot continuity-audit-feil.

Dermed er kjeden:

[
	ext{cross-epoch continuity audits}
ightarrow
	ext{topology + audit-error budget}
ightarrow
	ext{temporal inferensrett}
ightarrow
	ext{lovlig / ulovlig evidence aggregation}.
]

## 10. Neste RustWorld-regel

G21-modulen bør utvides med eksplisitte metoder:

- `licenses_zero_drift_under_error_budget(t)`
- `can_recover_arbitrary_drift_under_error_budget(t)`

De må ikke være aliaser.

En future journal-event som kombinerer G19-evidence på tvers av epoker bør lagre hvilken av disse rettighetene den faktisk brukte.

## 11. Åpen begrensning

G22 antar fortsatt:

- binære reports;
- fast node-sett;
- samme continuity-probe-familie;
- eksplisitt worst-case audit-error budget;
- ingen adaptive angripere utenfor budsjettet;
- at edge connectivity er relevant fysisk topologi.

Selve audit-error budsjettet er fortsatt REP.

G19/G20-problemet forsvinner ikke bare fordi det flyttes til continuity-laget.

**Bevar pilene — særlig hvilken continuity-rett som faktisk ble bevist.**
