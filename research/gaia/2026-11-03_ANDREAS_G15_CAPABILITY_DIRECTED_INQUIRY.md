# Andreas G15 — Capability-directed inquiry: spør etter den inferensretten som faktisk mangler

**Dato:** 2026-11-03  
**Gren:** `experiments/andreas-g15-capability-directed-inquiry-2026-11-03`  
**Forelder:** Andreas G14.  
**Status:** REP/DEM. Eksakt liten grafplanner; ikke produksjonsoptimalisering.

## 1. Fra «mest informasjon» til eksplisitt ønsket rett

G14 skilte:

- TRANSFER: nettverket kan transportere relative relasjoner;
- DETECT: det kan oppdage enhver enkelt korrupt relasjon;
- LOCALIZE: det kan identifisere hvilken enkelt relasjon som er korrupt.

G15 lar derfor Core velge nye pair-audits ut fra **hvilken av disse rettighetene som mangler**, ikke en generell «informasjonsgevinst».

## 2. Eksakt planner

For (nle5) enumereres alle manglende kanter.

For ønsket target prøves tillegg i stigende kardinalitet:

[
k=1,2,ldots
]

og første plan som når target er derfor eksakt minimum i antall nye pair-audits.

Ingen hidden node truth eller framtidig rapport brukes i edge-valget.

Topologien alene bestemmer hva spørsmålet kan gjøre før svaret finnes.

## 3. Named examples

### P4 → DETECT

Utgangspunkt:

[
A-B-C-D.
]

Én kant er nok:

[
A-D.
]

Da blir grafen en C4 og alle enkeltfeil blir detekterbare.

### P4 → LOCALIZE

Tre nye kanter kreves; sluttgrafen må bli K4.

### C4 → LOCALIZE

Begge diagonaler kreves:

[
A-C,quad B-D.
]

### K4 → LOCALIZE

Ingen nye audits.

## 4. Skin-avslag er topologisk virkning

Hvis Skin avviser den optimale P4→DETECT-kanten (A-D), får Core ikke late som den finnes.

Ny eksakt minimumsplan blir:

[
A-C,quad B-D.
]

Altså:

[
1	ext{ probe}
	o
2	ext{ probes}
]

som direkte konsekvens av avslaget.

Dette er en faktisk lærings-/handlingsforskjell selv om ingen måleverdi ble mottatt.

## 5. Uttømmende planner-kontroll

Alle 771 sammenhengende merkede grafer med 2–5 noder og to targets:

[
771	imes2=1542
]

graf–mål-par.

Greg:

**1542/1542 minimumsplaner kontrollert.**

Planfordeling:

### DETECT

- allerede oppnådd: 264
- +1 edge: 437
- +2 edges: 69

### LOCALIZE

- allerede oppnådd: 27
- +1: 126
- +2: 250
- +3: 238
- +4: 125
- umulig i aktuell enkel-graf nodeantall: inngår i de separate umulige tilfellene

Maks ekstra edges i testrommet:

- DETECT: 2
- LOCALIZE: 4

Totalt **6** target-tilfeller var strukturelt umulige, hovedsakelig små nodeantall hvor enkel graf aldri kan nå edge connectivity 3.

## 6. 1 245 avslag

For hver ikke-tom optimalplan i smågrafrommet ble første foreslåtte kant gjort utilgjengelig som Skin-avslag.

Planner ble kjørt på nytt med den kanten eksplisitt forbudt.

Resultat:

- **1 245** avslag kontrollert;
- **890**: alternativ med samme kostnad;
- **315**: ny minimumsplan ble dyrere;
- **40**: target ble umulig.

Ingen plan inneholdt den avslåtte kanten.

Dette er en ren operativ betydning av «rett til å si nei».

## 7. RustWorld-integrasjon

G13/G14-modulen på integrasjonsgrenen er utvidet med:

`AuditTarget`

- `Transfer`
- `DetectOneBadRelation`
- `LocalizeOneBadRelation`

og

`minimal_audit_upgrade_plan(...)`.

Eksakt planner er med vilje begrenset til maksimalt 8 noder i Rust.

Dette er en eksplisitt sikkerhets-/ytelsesgrense; søket er kombinatorisk og påstås ikke produksjonsskalerbart.

Fire nye Rust-tester:

1. P4→DETECT foreslår A-D;
2. avvist A-D gir A-C + B-D;
3. C4→LOCALIZE gir begge diagonaler;
4. tre noder kan ikke oppnå LOCALIZE i enkel graf.

Greg etter integrasjon:

- **82/82 Rust-tester PASS**
- offline release-build **PASS**

## 8. Forhold til Yrsa/Eldrid/Falkor

Yrsa og Eldrid hadde allerede vist at «aktiv sondering» ikke automatisk er bedre enn stillhet og at probe-repertoar/avslag må inngå i testen.

Falkor R72 valgte konflikter med en fast heuristikk og fant selv NEG-resultatet at største numeriske konflikt kan manipuleres.

G15 endrer derfor **hva som optimaliseres**:

ikke størst avvik,

ikke flest spørsmål,

ikke høyest forventet fasitscore,

men:

> den minste tillatte strukturendringen som gir den eksplisitt ønskede inferensretten under den nåværende analogimodellen.

## 9. Begrensning

Dette er fortsatt topologisk inquiry.

Det vet ikke:

- om audit-kostnader er ulike;
- om kilder er autentiserte;
- om nodepar kan fysisk samprobes;
- om edge-relasjonen er stabil under probingen;
- om GF(2)-modellen holder;
- om target selv er verdt ressursen.

Neste praktiske versjon må ha kostnad og faktisk Skin-tilgang.

Men G15 har gitt et konkret grensesnitt for Core-eid forespørsel:

[
(	ext{nåværende auditgraf},	ext{ønsket rett},	ext{forbudte kanter})
mapsto
	ext{minste tillatte auditplan}.
]

**Bevar pilene.**
