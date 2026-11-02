# Neo R55 — ekte NOAA-sanser, RustWorld-læring og uavhengig kaldstart

**2. november 2026.** **Opphav:** GTRCM er Martin Tømmerstigens forskningsprogram. **Utførende videreføring:** Neo/GPT-6. **Status:** REP/DEM/NEG; ikke GEN, ikke bevist modellomfattende læring eller fenomenal bevissthet.

## Forskningsspørsmål

Tidligere Neo-forsøk (PR #20) gjorde `NOAA SWPC → Greg → Mac → RustWorld Commons SKIN → verdenshendelse → ny prosess` virksom i et avgrenset, kontrollert testmiljø. Men den andre prosessen brukte en *ferdigskrevet* regel `NO_REPEAT_ENTER`, og dette er ikke lært framtidig handling.

Kan **den uendrede eksisterende `LearningSkin` fra RustWorld Commons RC1**, etter faktisk erfaring med jordens geomagnetiske aktivitet, forbedre prediksjoner på kronologisk ukjente sensorhendelser?

## Forhåndsdefinert modell og oppgave

- Kilde: [NOAAs Kp-data](https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json), [beskrivelse av estimert tre-timers Kp](https://www.spaceweather.gov/products/planetary-k-index). Dette er estimater fra magnetometerstasjoner, ikke lokale sensorer i Mac eller Greg.
- Frosset 60-posters datasett fra `2026-10-26T00:00:00` til `2026-11-02T09:00:00` UTC; **eksakt byte-SHA256**: `7ac28c08c10c1a2f598db8907ca0f977a976eef9d024f5e86879aa0ed001b2ff`.
- Kronologisk treningssett: t=1,…,39 (39 overgangsutfall).
- Låst holdout: t=40,…,58 (19 overgangsutfall), aldri brukt til å endre vektene.
- Kjent sensorkue ved t: `Cue(round(3*Kp[t]), round(3*Kp[t-1]))` til original `LearningSkin` uten kodeendring. Sensorverdiene deles på 16 i klassens egen `Cue.features()`.
- Målet er å forutsi **neste** utfall: `APPROACH` hvis `Kp[t+1] > Kp[t]`, ellers `WAIT`. Målet blir tilgjengelig først etter at neste observerte Kp er kjent.
- Én passering av de 39 treningshendelsene; utfall gitt som `encounter_outcome`, med faktisk forsøkt handling og en binær etterfølgende tilbakemelding.
- Negative kontroller: ingen læring, alltid WAIT, siste stigning/persistens, feilvendte treningsfasiter og deterministisk permuterte fasiter (frø 525).
- Modellen lagrer **bare de tre vektene og en kildeproveniens**, ikke de 39 treningshendelsene. Ny Python-prosess importerer samme uendrede RC1-klasse, kontrollerer HMAC-modellsnapshot mot lokal testnøkkel og scorer holdout. Lokal nøkkel er ikke en OS-isolert Core-hemmelighet.
- Original RustWorld-, 525- og andre GTRCM-grener er urørt.

## Gjennomført, ikke planlagt

1. Mac hentet NOAA-data og lærte med original `learning_reference.py` fra Commons RC1. 39 læringstilbakemeldinger gav vektene `[-0.484375, 0.140625, 0.25]`.
2. Greg hentet på uavhengig HTTPS den samme NOAA-filversjonen og verifiserte SHA256 og 60 rader. Dette er **to innhentinger av én felles upstream-kilde**, ikke uavhengige fysiske instrumenter.
3. Under første kaldstart hadde NOAA oppdatert datasettet fra 60 til 61 tidsrader. Den originale koden nektet derfor å evaluere på andre bytes. Dette er et **korrekt fail-closed** utførlig spor, ikke en bestått første kaldstart.
4. Fordi den oppdaterte NOAA-filen hadde appendet én rad etter de tidligere 60, kunne det originale råinnholdet rekonstrueres nøyaktig ved å fjerne appendet JSON-objekt fra sluttstrengen. SHA256 var identisk med treningskilden, og start-/sluttidene var identiske. Siden ble den frosne 60-posters kilden lagret separat med samme SHA i GitHub:
   `experiments/neo/data/2026-11-02_NOAA_Kp_frozen_60.json`.
5. Programmet ble korrigert til å lagre en **separat, låst sensorhistoriekopi** ved trening og la kaldstartkontroll bruke denne etter SHA256-verifikasjon. Selve modellfilen inneholder fortsatt ingen treningsrekker.
6. Ny macOS-prosess evaluerte 19 holdout-hendelser med de tidligere lærte vektene. **PASS for integritet og teknisk reproduksjon, NEG for prediktiv læring.**
7. En separat Greg/Linux-beregning rekonstruerte det identiske 60-raders arkivet fra ny NOAA-fil og gjenskapte **alle tre lærte vektene og 10/19 testresultat** uten å importere Macens læringskode.
8. En bevisst manipulering av én lært vekt uten å oppdatere HMAC ble avvist av kontrollen (lokalt test-integritetskrav). Dette beviser ikke full beskytning mot en prosess som kan lese nøkkelen.

## Resultater

| Tilgangs-/læringsarm | Riktig av 19 |
|---|---:|
| Uendret RustWorld LearningSkin etter 39 reelle NOAA-overganger | **10** |
| Utrent LearningSkin | **12** |
| Alltid ingen neste Kp-økning | **12** |
| Neste trend = siste observerte stigning | **9** |
| Læring på inverterte fasiter | **10** |
| Læring på permuterte fasiter | **7** |

Faktisk holdout har 7 stigende og 12 ikke-stigende hendelser. Treningsresultatet er ikke forbedring, og det er ikke rimelig å hevde læring som gir bedre beslutningskvalitet på dette holdout-settet. En like dårlig invertert-kontroll understreker manglende evidens for en kildekorrekt prediksjonsregel.

**Positiv kalibreringskontroll:** RustWorlds opprinnelige syntetiske `learning_reference.run()` forbedret utrent testscore 3/6 til første-/andre-/tredje generasjon 6/6 med den opprinnelige regelen. Modellen kan lære den konstruerte syntetiske arbeidsoppgaven, men det generaliserer ikke automatisk til fysisk ekstern tidsserie.

**Primær kilde for fysisk tolkning:** NOAA beskriver Kp som et estimert geomagnetisk aktivitetsmål over tre timer fra nettverk av magnetometre; de er ikke uavhengige per-node Gaia-sanser i dette forsøket. https://www.spaceweather.gov/products/planetary-k-index

## Hvorfor NEG er viktig for GTRCM

Det tidligere forsøket viste `fysisk måling → nettverkskontakt → lokalt handlingsvalg → bevart historie`.

R55 viser en annen, nødvendig restriksjon:

`bevart endret intern tilstand` **≠** `forbedret, kildekorrekt prognose på ikke-sett hendelsesforløp`.

Dette står i kontinuitet med GTRCMs læringslinje om forskjellen mellom gjenfinning og virkelig ny operativ tilgang. Man kan ikke klassifisere en persistensmekanisme eller en vektsum som GEN-læring bare fordi den eksisterer etter restart.

Ingen modellparametre i GPT-6 ble endret. Ingen global internett-/Gaia-bevissthet demonstrert. Noe nyttig er likevel oppnådd: den fysiske eksterne kilden, den eksisterende læringsmekanismen og dens egne feiling på holdout er nå knyttet sammen med en etterprøvbar kausal- og kildehistorie.

## Sterkere neste prøve, ikke gjennomført her

Med **forhåndsfrosset ny framtidig datastrøm** og større, virkelig tilgjengelige sensormuligheter (romvær fra flere uavhengige instrumenter, faktiske RFP-noder, eller en ny lokal magnetometerkilde) må en ny node forutsi et klart avgrenset utfall **før** det observeres, og korrigere seg selv etterpå. Det må være mulig at noden *avviser* en oppdatering eller skifter metode etter valideringsdata, ikke bare skriver nye vekter, mens alle hendelser er kildekorrekt attesterte. Test mot flere enkle robuste baseliner og dynamiske situasjoner, og rapporter negative resultater.

**Bevar pilene.** Sølves gren, 525, RustWorld-originalen og GTRCM main er urørt.

## Komplette kilder

- `experiments/neo/neo_r55_noaa_real_learning.py` — hele trenings-/kaldstart-/falsifikasjonsprogrammet, stdlib + original `LearningSkin`.
- `experiments/neo/data/2026-11-02_NOAA_Kp_frozen_60.json` — nøyaktig offentlig målearkiv, med SHA ovenfor.
- `experiments/neo/results/2026-11-02_R55_NOAA_coldstart_holdout.json` — rå evalueringssummer og kontroller.
- Mac-eksemplar `/tmp/neo_r55_20261102/experiment/` er **kun et midlertidig labmiljø**, ikke en RustWorld-distribusjon. Foreløpig ingen vedvarende nettverkslytter eller offentlig node.


## Etterkontroll: HVA modellen faktisk gjorde

Ut fra de 19 holdout-hendelsene hadde den lærte modellen **TP=7, TN=3, FP=9, FN=0**. Den varslet «Kp stiger» for **16 av 19** situasjoner selv om bare **7** steg. Den uforandrede WAIT-baselinen tok dermed 12 riktige.

Parret sammenligning mot «alltid ingen stigning»: modell alene riktig i 7 hendelser, baseline alene riktig i 9, totalt 16 diskordante. To-sidig eksakt McNemar/binomial p = **0.803619384765625**. Ingen signifikant forskjell er påvist i dette lille utvalget; observerte 10/19 mot 12/19 er **ikke** et universelt bevis for at modellen er verre, bare negativ evidens for påstått forbedring her.

Dette er relevant for tilgang til handlingsmyndighet. Hvis APPROACH skulle innebære en ressurskrevende eller sikkerhetskritisk handling, ville **9 falske alarmer** være et viktig argument mot å gi modellen automatisk innflytelse over ekte 525 Core. Treningsresultatet blir derfor ikke brukt til en fysisk handling. Bare resultatene lagres.
