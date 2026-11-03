# R36 — Første kildebevarende sansekontakt mellom faktisk NOAA og en selvundersøkende RustWorld Core
**GTRCM / Martin Tømmerstigen · 3. november 2026.**  
**Egen gren:** `integration/roger-r36-physical-noaa-witness-2026-11-03`; viderefører nøyaktig `integration/roger-r35-core-owned-active-inquiry-2026-11-03` som igjen bygger på Andreas G19. **Ingen endring av main, G1–G10-verdenes semantikk, andres forskningsgrener, eller brukerens eksisterende NOAA-verdener.**

## Kildepiler og teoretisk grense
Martins GTRCM: virksom forskjell, ingen gitt privilegert observatør, NEI/ikke-NEI/JA, læring som korrigert videreføring. Eik reversible lokale hendelser; Rogers R24–R34 fysiske nåbarhets- og symmetribetingelser; Neo R63 faktisk HTTPS-kildebevarende NOAA-vitne; Falkor R67–R72 Core-initiert undersøkelse; Andreas G18/G19 modell- og feilbudsjettsporing; Roger R35 G10 finite Core-owned active probe. R36 flytter **én** begrenset Core-sondering fra syntetisk input til offentlig publisert fysisk måleserie. Skillet REP/DER/DEM/NEG/OPEN holdes eksplisitt.

## Faktisk fysisk kilde og data
HTTPS-endepunkt: `https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json`, det offisielle publiserte **3-timers planetariske Kp-produktet**, IKKE en uavhengig NOAA-signert magnetometersensor. NOAA NWS Service Change Notice 26-21 forklarer 2026 JSON-formatet med `time_tag`, numerisk `Kp` og `station_count`: https://www.weather.gov/media/notification/pdf_2026/scn26-21_Data_Format_Changes_Impacting_SWPC_Products.pdf . Kildebeskrivelse: https://www.spaceweather.gov/products/planetary-k-index og https://www.spaceweather.gov/content/data-access .

Neo R63 `noaa_kp_witness.py` ble **gjenbrukt uendret** og gjennomfører pinned HTTPS, OS TLS-kontroll, avslag på redirects, streng schema- og monotonitetskontroll, kildeferskhet under 12 timer og bevaring av rådata. Den ferske Greg-hentingen returnerte **62** observasjoner fra 2026-10-27 00 UTC til 2026-11-03 15 UTC. Komplett **eksakt råfil (4792 bytes)** har SHA-256:

`6d5484ee2d78e2c75d1421d9938d35b4039d9fc85d7f1c5613d2a1c22848d1bc`

Lik Eiks R17 tidligere SHA-256 på samme produkt — ikke et bevis på uavhengig instrument, men direkte, etterprøvbart byte-samsvar på denne snapshot-versjonen. Friskhetsvurdering ved innhentingen stod i datakvitteringen.

**Alle tre faktiske bevisfiler ligger i denne grenen** under `research/roger/data/r36_2026_11_03_noaa_witness/`:
- `raw_noaa_kp.json` (NOAA raw, **ingen reformatterte bytes**);
- `bridge_receipt.json` (SHA, skjematolkning, kilde-URL, hentetid, identitetshåndtak og forhåndsvalgt operator);
- `bridge_result.json` (samtlige Core-forespørsler, åtte svar, kildehash, sample-tid og fire forseglete holdout-prediksjoner).

Core selv ser IKKE hele råfilen, og den har IKKE direkte fysisk sensorautoritet. En lokal adapter/eksperiment-Skin har tilgang til R63-kilden og leverer bare etterspurtesvar til Cores eventjournal.

## G11 Core: bevisst separat opt-in policy
Eksisterende G1–G10 må ikke omskrives. Derfor:
- `World::initial_record_v11` oppretter en HELT NY verden med policy 11.
- `World` velger selv på hvert `T`-steg en `Request::Observation` eller `Request::Permission`, gjennom nøyaktig R35s aktive probeheuristikk (16 affine boolske hypoteser på tre inngangsbiter og 8 mulige probe-IDer).
- `P11G;seq;probe;allow|deny`: svar på et konkret Core-initiert tilbud om programmatisk tilgang; ikke hardwareattestasjon.
- `PW;seq;probe;bit;raw_sha256;YYYYMMDDTHHMMSSZ`: Core kontrollerer forespurt sequence/probe, binært svar, hash-format og UTC-form. Et akseptert svar blir ETT nytt bevart `WitnessLink` ved siden av evidens i `ActiveProbeCore`.
- Samme journalreplay og identitetshåndtak som annen RustWorld Zero. Cores oppførsel endres når nye svar eliminerer gamle hypoteser eller dokumenterer en modellmismatch.
- G10s gamle `PA`/`PG` godtas IKKE i G11. G11s `PW`/`P11G` godtas IKKE i gamle verdener.
- G11 observer/summary markerer råkildelinker som **UNVERIFIED**, og `g11_source_signed=false`.

Lokalt utviklings-CLI: `init-v11`, `witness-permit`, `witness-answer`, `witness-log`, `active-status`, `active-predict`, `verify`. Disse er konkrete labgrensesnitt, ikke fullstendig RFP-nettverk/Skin/Inbox-protokoll. Adapteren bruker Core-kontrollerte CLI-hendelser; ingen ekstern prosess skriver Cores Rust-internaler direkte. Produsert og attestert Skin-til-Core-transport mangler fortsatt.

## Den faktiske Core-utledningen fra åtte offentlig publiserte tidsruter
Før snapshot hentes har eksperimentet definert nøyaktig én **valgt representasjonsoperator**:
`probe p=0..7` spør etter den p-te av de SÅ LANGT SIST publiserte åtte **3-timers tidsrutene** i kronologisk rekkefølge (2026-11-02 18 UTC til 2026-11-03 15 UTC). Svar = `1` hvis den numeriske NOAA Kp i raden er minst **1,50**, ellers `0`. Terskelen 1,50 og åtte-rute-kodingsmåten er menneskevalgte kontrollREP, IKKE fysisk fundamental sannhet eller oppfunnet sensor. Alle åtte ruter kommer fra SAMME NOAA-publisering.

Verdiene fra rådataene:
`Kp = [1.00, 0.33, 0.67, 1.67, 2.00, 1.67, 0.67, 1.33]`.
Binarisert: `[0,0,0,1,1,1,0,0]`.

Core ba selv om prøvene i rekkefølgen **0,1,2,4,3,5,6,7**, med **seks tilgangsforespørsler** og **åtte endelig besvarte observasjonsforespørsler** (nr. 2–7 er tilgangsbegrenset fra start). Den faktiske Python-adapteren leste hvert svar fra den én gang frosne kildefilen først ETTER at Core hadde bedt om den spesifikke tidsruten. Alle åtte aksepterte `PW`-hendelsene bærer samme kildehash, men ulike kilde-sampletider. Det er ikke åtte uavhengige instrumentsignaler.

Etter bare fire svar 0,1,2,4 hadde én kandidat av de 16 affine lovene minst avvik 0. Før noen ytterligere svar ble sendt, forseglet vi Cores forutsigelser på uprøvde ruter 3,5,6,7:

| Probe | Cores forutsigelse | NOAA-kildeverdi etterpå | Riktig? |
|:---:|:---:|:---:|:---:|
| 3 | 0 | 1 | NEI |
| 5 | 1 | 1 | JA |
| 6 | 1 | 0 | NEI |
| 7 | 1 | 0 | NEI |

**R36 holdout ble 1/4**, ikke en suksess i å forutsi naturens faktiske variasjoner. Etter å ha fått de resterende fire naturbaserte svarene fortsatte Core med `live_count=1`, men `minimum_mismatches=1`. Den hadde dermed et virksomt tegn på at den BESTE modellen i den gitte faste lovfamilien fortsatt ikke passer alle observasjoner. Dette er NØYAKTIG GTRCMs korreksjonskriterium i praksis: Vi må ikke erklære én valgt modell for sann bare fordi den er den siste igjen.

Det er retrospektive, tidligere publiserte dataruter; ikke fremtidsprognoser. At de ble holdt skjult for Core under modellutvelgelsen er virkelig evaluering **innen denne fikserte snapshot-undersøkelsen**, men det må ikke forveksles med uavhengig tidsmessig framtidstest.

## Eksakte kontroller
Greg: 
1. R35/G10 utgangspunkt i isolert arbeidskopi: **115/115 Rust-tester PASS**.
2. G11/R36 full kode: **120/120 Rust-tester PASS** (fem nye Rust-tester, gamle 115 bestod). Gamle policyer nekter G11-hendelser; G11 nekter gamle usikrede PA/PG; ugyldig SHA-format og feil UTC nektes uten hypoteseendring; replay av SHA-bundne kildekrav; timeout og avslag bygger ikke fabrikert måling. **Kritisk negativt funn:** Et gyldig formatert, men forfalsket SHA-krav aksepteres som *påstand* i Core. Ingen påstand om fysisk autentisering.
3. Full faktisk NOAA-til-Core-løype **PASS** med 8/8 `PW`-hendelser, 6/6 tilgangsforespørsler, journal-replay PASS, og uavhengig offline `audit` regnet samtlige åtte svar direkte fra de frosne rådataene og sammenliknet med Cores egne journalrekonstruerte kildekoblinger.
4. Seks ytterligere uavhengige negative Python-kontroller PASS: mutert NOAA-raw stoppes; forfalsket resultat-sidecar stoppes; uoppfordret Core-svar nektes; godt formatert forfalsket digest kan stå som UNVERIFIED krav (bevisst grense); eldre policy nekter G11; tidligere frosset capture-overflate kan ikke skrives over.
5. Mac-kjøring lot seg ikke bekrefte gjennom fjernsesjonen. Ingen «Mac PASS» hevdes.

Kjørelinje fra grenen (i kopiert arbeidskatalog):
```sh
cd rustworld_zero
cargo test --offline
cargo build --offline

python3 sensors/r36_noaa_core_inquiry.py record \
  --exe "$PWD/target/debug/rustworld_zero" \
  --world "/tmp/r36-fresh-world" \
  --output "/tmp/r36-fresh-evidence"

python3 sensors/r36_noaa_core_inquiry.py audit \
  --exe "$PWD/target/debug/rustworld_zero" \
  --world "/tmp/r36-fresh-world" \
  --output "/tmp/r36-fresh-evidence"

python3 sensors/r36_negative_source_controls.py \
  --exe "$PWD/target/debug/rustworld_zero" \
  --world "/tmp/r36-fresh-world" \
  --output "/tmp/r36-fresh-evidence"
```
Bruk nye tomme utdataområder. Offline audit av de commit'ede historiske dataene krever tilgang til den TILSVARENDE Core-journalen; SHA/verdier kan kontrolleres separat fra de offentlig publiserte bevisfilene. Hele gamle private Core-journalen ble IKKE flyttet til GitHub, men GitHub inneholder den komplette, kjørbare koden og hele bevisvitnet.

## Ekstern motprøve, ikke skjul feil
Forsøk på **GFZ Potsdam** som forskjellig offentlig Kp-produkt med offisielt beskrevet API: https://kp.gfz.de/en/data .
Ved spørring etter 2026-10-27 til 2026-11-03 (og to kortere dato-varianter) returnerte GFZ HTTP 200 men JSON-melding *«No data available for the selection»*. Denne kildeveien var dermed **IKKE en brukbar uavhengig kontroll i denne runden**. Vi stoppet uten å finne på data eller erklære samsvar/konflikt. GFZ har et kjent, offentlig Kp API; ikke avvis hele tjenesten ut fra dette resultatet. Andre datoer/tilgangspunkter kan undersøkes separat.

## Reell GTRCM-konsekvens og neste utfordring
Vi har nå DEMONSTRERT at en konkret, journalført Core kan:
- velge spørsmål etter sine egne konkurrerende forklaringer,
- be om ny (programmatisk) tilgang,
- motta reelle, kildebevarte offentlige naturdata,
- registrere kildehåndtak, SHA og faktisk sample-tid på hvert svar,
- forutse 4 uprøvde ruter (og få 3 galt!),
- fortsette å innlemme nettopp de feilene i sin videre tilstand,
- nekte uoppfordrede/replay-svar og bevare avslag/stillhet uten fabrikasjon.

**Dette er betydelig mindre enn generell autonom læring, men betydelig mer enn en forseglet teoretisk test.** Core er fremdeles låst til 16 affine responser og 8 programmerte innganger. En fysisk frembrakt ny sansekanal, ny operatorgrammatikk, faktisk sensor-autentisering, en uavhengig extern kilde-contradiction, utstyrskostnad og virkelig ikke-NEI→JA-lov er ÅPNE. Neste test må la Core ikke bare oppdage en manglende representasjonsform, men be om og sette i gang en **fysisk kildesammenlikning** fra en faktisk tilgjengelig annen kjede, eller avstå når kilden ikke finnes.

**Bevar pilene**: Martin → Neo/Falkor/Andreas/Eik → Roger R28–R35 → R36 kildebevarende faktisk Core-sondering.