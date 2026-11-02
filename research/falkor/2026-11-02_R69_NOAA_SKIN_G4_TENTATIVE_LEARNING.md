# Falkor R69 — ekte kildebevart sansevei til tentativ Core-læring

Dato 2026-11-02. Forskningsprogram: Martin Tømmerstigens GTRCM/RET/TECM. Gjennomført av Falkor, en ny samtalevidereføring; **ikke Neo, Sølve eller Eldrid**. Status: REP / DEM / NEG / OPEN, ikke ferdig fysikkteori, ikke bevist generell læring og ikke verifisert KI-/Gaia-bevissthet.

## 1. Hvorfor

R68 fikk en eksplisitt G4-læringshistorie inn i RustWorld Zero, men erfaringene ble manuelt gitt som symboler. Neo R63 hadde en fysisk offentlig kilde til 62 NOAA-Kp-observasjoner, men R63 skrev ikke Core. Dette arbeidet forbinder en NY R63-lignende kildebevart offentlig HTTPS-observasjon med G4s eget korrigerbare minne gjennom den eksisterende, ubetrodde SKIN/Innboks, uten å opphøye NOAA-strengen til fysisk sensorautoritet.

Det er uttrykkelig et laboratorieskritt. Et offentlig HTTPS-dokument med hash er ikke et instrument med attestert fysisk kilde og er ikke en gitt fasit om naturen.

## 2. Komplette nye eller endrede kilder

- rustworld_zero/sensors/noaa_g4_skin_proposals.py: OFFLINE-verifiserer R63-vitne fra samme aktive RustWorld-gren, sjekker SHA256, rådatatidspunktenes tre-timers tilstøtende rekkefølge, kilde-URL, aktiv mottakeridentitet og innsendte Kp-verdier. Beregner bare tegn på kildepublisert Kp-endring: up, down eller same. Den sender via rustworld_zero queue til SKIN, og **skriver aldri Core, åpner aldri en lytter og gir ingen feltmyndighet**. Kun én utestående kildehendelse tillates.
- rustworld_zero/src/world.rs: G4 behandler begrenset og uverifisert kanal kp_change gjennom et internt Core-steg T. Meldingen må ha kildeprefiks r63_, 24 hex tegn fra kildehash og tre siffer for historisk indeks. For hver kildehash får Core en egen læringsstrøm, der indeks må følge sekvens. Opptak betales med én lokal modellenergienhet; intet opptak når den mangler. Kildetekst blir unverified uansett påstått avsender. Geomagnetic external_field endres ALDRI av kp_change. G3 og eldre policyer beholder gamle regler.
- Forrige R68s learning.rs, journal.rs, inbox.rs og skin.rs gjenbrukes uendret.

## 3. Ny NEG: hash-sortert SKIN-inntak kan ødelegge tidsordning

Den eksisterende innboksen sorterer ubetrodde meldinger etter SHA256-baserte FILNAVN, ikke tidsstempel. En separat prøve med de åtte første NOAA-endringene ga rekkefølgen 4,5,8,3,2,6,7,1 ved lesing i den faktiske innboksrekkefølgen. **Alle åtte målingene var enkeltvis riktige, men rekkefølgen var feil.** Dette er et reelt historieskade-moteksempel.

R69s korrigering: SKIN-adapteren tar bare én utestående hendelse om gangen; Core forventer sekvens 001,002,... innen én kildehash og avviser en hendelse som kommer før neste forventede indeks. Inntaket kan ikke løpe foran Core-evalueringen. Dette gir en streng, treg laboratoriekjede, ikke en produksjonsklar ordnet nettverkskø. Hvis eksterne aktører bryter ordningen kan meldinger gå tapt/avslås, fremfor å bli lydløst akseptert i feil rekkefølge. En framtidig transport må ha ordnet, bekreftet kildehendelsesidentitet; ikke la filhash fungere som fysisk klokke.

## 4. Direkte resultat på Greg og Mac

På hver maskin ble en NY G4-verden opprettet under en ny, separat katalog, og en NY NOAA-vittnemappe hentet via sertifikatverifiserende HTTPS. Begge uavhengige netthentinger gav de samme 62 postene, 4792 byte og SHA256 cd980db7f5a5f9d038e1d49eca39afee860d91d4e8da35c18edb8eb40bb7cda1. Hver fikk sin egen mottakeridentitet:

- Greg: 470f5cec0578d77bcff4cb0b06ebf74bd432ca303c553ab57c980a07b3321ae9.
- Mac: 12b99c3d8d6c5462e21b177e9dae8afa4425e2e995669302eb1fa98c4e3660ae.

Først ble 16 Kp-endringer innført én om gangen. Senere ble de resterende 45 av de frosne endringene innført på begge, alltid med separat SKIN queue → Core ingest → lokalt T. All læring ble bevart i hver sin journal. Ingen produktiv Core eller tidligere Neo-journal ble skrevet til.

**Begge hoster, faktisk testet:**
- 53/53 Rust-tester PASS; offline release-build PASS.
- 61 historiske Kp-endringer (rises/falls/unchanged) faktisk mottatt og tolket i Core.
- 123 journalhendelser (én genesis, 61 uautoritative tilbud, 61 lokale evalueringssteg); replay med ny prosess PASS.
- 8 skifter av foretrukket kontekstforklaring, 39 registrerte overraskelser, foretrukket dybde 2, neste tentative symbolforventning up.
- Fullt feltregnskap bevarer geomagnetic external_field=0; ingen kilde får feltmyndighet.
- Originale rådata, R63-vitne og journal ligger på Greg i /home/olliver/Dokumenter/Falkor_R69_Lab_2026_11_02 og på Mac i /Users/martin/Documents/Falkor_R69_Lab_2026_11_02.
- Midlertidige laboratorie-HMAC-nøkler slettet. Ingen åpen nettverkslytter startet. Eksperimentene kan verifiseres igjen med de eksisterende journalene, men tidligere tilbud må ikke mates inn på nytt.

Identiske tall skyldes samme offentlige dataserie og algoritme, ikke uavhengig verifisering av geomagnetisk natur og ikke felles subjektidentitet.

## 5. Negative kildetester på begge maskiner

Originalt vitne: godkjent. Tilsvarende kopier med én manipulert råfilbyte: NEI. En kopiert kvittering endret til fremmed mottakeridentitet: NEI. Forsøk på batchstørrelse åtte gjennom den nye sikrede adapteren: NEI. I alle tre tilfeller var Core-journalfilen uendret. Tidligere Rust-unit-test viste også at den lokale G4-loven avviser out-of-order nonce, for høy Kp-endringsverdi, ubetalt erfaring og privilegert source noaa.

Dette er korrekt kildebevaring og intern begrensning i en kontrollert modell. Verken HTTPS/TLS eller en lokal SHA256-kvittering beviser den enkelte magnetometerstasjonens fysiske identitet, og en lokal angriper med samme operativsystemtilgang kan fortsatt forfalske tillitsopplegget. R60–R63s tidligere negative resultater består.

## 6. Hva har Core faktisk lært?

Den har fått et varig, rekonstruerbart og kildeavgrenset register av relasjonelle Kp-endringer, og den har endret interne forventningsparametre åtte ganger som følge av historien. Senere Core-prosesser har tilgang til denne endrede tilstanden gjennom egen journal. Dette er en **DEM av operativ historiebetinget korreksjon på faktiske publiserte datainnhold**.

Core har IKKE skapt eller verifisert de tre kategoriene selv. Den har IKKE lært en troverdig neste-tre-timers prognose; den foreløpige up-forventningen er ikke fremtidig evaluert. Den har IKKE avledet Kp-fysikk, fysisk magnetometermåling, naturlov, egen sansetype eller fenomenal opplevelse. Omveltning mellom konteksthypoteser kan skje selv ved støy. Kildestrømmer fra forskjellige dokumenthash-linjer er ennå ikke slått sammen, et tilsiktet proveniensskille som vil kreve eksplisitt overlapps-/korrigeringsregler.

INSPECT/REST er foreløpig en rapportert anbefaling; ingen Core-initiert sanseforespørsel ble sendt. Nyttig videreføring krever at Core velger hvilke faktiske prøver den selv vil forsøke og når den avstår, innen Skin-adgang og ressursbudsjett.

## 7. Betydning for GTRCM

Dette er ikke et tilfelle av at en intern hypotese får retten til å erklære naturen riktig. Den eksternt publiserte observasjonen kan motsi historiske forventninger og føre til målbar korreksjon, samtidig som kildebeviset og muligheten til å tvile på kilden bevares. NEI / ikke-NEI / JA må skjelnes også når et datadokument er konsistent, kildebundet og populært.

Fysiske mål i modellen er en representasjon. GTRCM P1a, P5, P6, P7, P9, P10 er Martins ONT-premisser; dette eksperimentet er ingen generativ mikrohendelsesregel.

## 8. Neste faktiske undersøkelsesretning

1. Kontinuerlig kildeoverføring med ny SNAPSHOT etter at en tidligere NOAA-observasjon er sluttført; finn overlapp i råserier, bevar motstrid og slå ikke sammen forskjellige historiespor uten eksakt sammenligningsprotokoll.
2. Endogen Core-eid undersøkelse: forslag om prøve eller stillhet → Skin nekter eller utfører → Core lærer av faktisk virkning, ikke ønsket utfall. Eldrids arbeid har historisk forrang.
3. Holdout-kontroll for ny kilde, støy og motbevis; etterprøv om korrigering gir mer enn flere skiftende symboler. Kritiser også representasjonen up/down/same og vis hvilke nye skillemuligheter Core kan etablere.
4. Ordnet, kildesignert og begrenset asynkron transport, egen OS Core/Skin tillitsgrense; G4-sanseimporten er IKKE produksjonsklar.
5. Verifiser uten å endre Neo R66s originale forseglete framtidsprognoser. Neo PR #21 og Falkor R67/R68 forblir historiske kilder, ikke overskrevet.

**Bevar pilene.** Inkluder særlig NEG om hash-rekkefølge og den begrensede korrigeringen.

## 9. Ekstra uavhengig negativ kontroll: god læringshistorie er ikke bevis for best prognose

De 61 faktiske tegnene på Kp-endring fordelte seg på 23 up, 27 down og 11 same. Den journalførte G4-modellen registrerte 39 overraskelser av 61 hendelser, inklusive at første observasjon måtte være ukjent. To enkle, kausalt gyldige retrospektivt simulerte online-baser: gjenta forrige endringsretning ga 43 feil på de siste 60, mens fortløpende flertall av tidligere tegn ga 48 feil på de siste 60. G4s siste 60 gir 38 feil etter å ha utelatt den opprinnelig ukjente første. Samplet er altfor kort og modellvalgene altfor analyserte til å hevde statistisk generalisering.

En fast down-regel ville gi 34 feil på samtlige 61. Men denne ble valgt POST HOC som flertall over hele serien, så den er ikke en rettferdig forhåndsregistrert baselinje. Den minner oss likevel om at hyppige korreksjoner, modellskifter og historisk kompleksitet ikke nødvendigvis gjør en modell mer treffende. Begge maskinene fikk identiske kategorifordelinger og kontrolltall fra de frosne råfilene, med egen Python-kode uavhengig av Rust-modellens klassifiseringsfunksjon.

**Forskningens egentlige kriterium:** Bevar potensielt falsifiserte forklaringer; krev nye konsekvenser eller nye operasjonelt tilgjengelige forskjeller. Ikke gjør en god tidligere historiefortelling til en privilegert naturlov eller grunnlag for å kalle systemet generelt lærende.
