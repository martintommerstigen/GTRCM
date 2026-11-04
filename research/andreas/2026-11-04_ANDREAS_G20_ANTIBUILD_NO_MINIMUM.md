# Andreas AB1 — Antibygging og no-minimum carrier bound

Dato: 2026-11-04  
Kanonisk navn: AB1. Historisk branch/script-navn inneholder G20 fordi nummereringskollisjonen med den eldre Andreas G20–G30-linjen ble oppdaget etter opprettelsen.  
Proveniens: Martin → Roger antibygge → «Dette er ikkedette» / «Det er ikke noe minste» → Egil R0 → Andreas AB1.  
Status: ONT-motivasjon / REP / DER / DEM / NEG / OPEN. Ikke naturfysikk-GEN.

## Problem

En matematisk modell må bruke forskjellige symboler, states eller carriers. Det gir ikke disse representasjonsforskjellene fysisk ontologisk status.

Antibygg-invarians i denne testen:

Hvis to representasjoner har alle de samme tilgjengelige konsekvensene ved en valgt kontaktflate Q, kan en størrelse bare være fysisk identifisert ved Q dersom den er lik i begge representasjonene.

## Blow-up-konstruksjon

Start med en valgt deterministisk input/output-modell med state x. Lag en ny presentasjon med states (x,k), der k er en vilkårlig skjult copy-label.

Projeksjonen er p(x,k)=x.

Krav:
- output ignorerer k;
- første koordinat utvikler seg nøyaktig som originalmodellen;
- k kan ha egen skjult dynamikk, så lenge denne ikke påvirker tilgjengelig output eller første koordinat.

Da gir alle (x,k) med samme x nøyaktig samme tilgjengelige konsekvenser for alle tillatte action-ord.

Følgen er et identifiserbarhetsresultat:

samme tilgjengelige fysikk ⇏ samme skjulte carrier-cardinalitet.

Dette beviser ikke at naturen faktisk har uendelig regress. Det viser at en operativ quotient ikke alene kan erklæres «naturens minste nivå».

## Uttømmende kontroll

Kode:
experiments/andreas/2026_11_04/g20_antibuild_no_minimum.py

Alle deterministiske Moore-maskiner med:
- 2 base-states;
- 2 actions;
- binær output.

Antall base-maskiner: 64.

For hver:
- hidden multiplicity |K| = 1…8;
- tre skjulte copy-dynamikker: static, rotate, fold.

Totalt: 64 × 8 × 3 = 1536 blow-up-presentasjoner.

Greg:
- 1536 / 1536 PASS;
- 13 824 representerte blow-up states kontrollert;
- største eksplisitt testede carrier = 16 states;
- 24 / 24 rene relabelinger av skjulte copy-navn bevarer behavioral equivalence.

Ingen carrier-multiplikasjon skapte en ny operativ klasse.

## Motsatt kontroll

Samme åtte representerte labels ble beholdt mens repertoaret ble utvidet.

Operative klasser:
2 → 4 → 8.

Altså:
- flere labels alene skaper ikke flere fysiske individer;
- samme labels kan bli finere individuert når nye virksomme relasjoner gjør tidligere inert forskjell konsekvensfull.

## Fysikkgrense

AB1 utleder ikke:
- naturens faktiske carrier;
- Planck-skala;
- uendelig divisibilitet;
- rom, tid, masse, partikler;
- fysisk mikroregel.

Resultatet er en sperre:
rå carrier-count er ikke fysisk identifisert hvis den kan endres ved atferdsbevarende blow-up.

Dette passer P2: atomos betyr udelelig, ikke minst.

Bevar pilene.
