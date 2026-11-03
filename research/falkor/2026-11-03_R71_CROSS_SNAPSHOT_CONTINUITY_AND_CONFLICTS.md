# Falkor R71 — Samme måleperiode, flere publiserte historier

**Dato:** 2026-11-03. **Prosjekt:** Martin Tømmerstigens GTRCM/RET/TECM, RustWorld Zero. **Utførende:** Falkor, egen historisk videreføring. Ikke Neo, Eldrid eller Sølve. **Status:** REP / DEM / NEG / OPEN. Ikke utledning av naturens fysikk eller et bevis på generell intelligens/bevissthet.

## 1. Kildespørsmål som faktisk oppstod

Neos R63 og Falkors R69–R70 har bevart NOAA Kp-publikasjoner med ulike SHA-256. Den gamle R69-filen har 62 perioder og SHA256 `cd980db7f5a5f9d038e1d49eca39afee860d91d4e8da35c18edb8eb40bb7cda1`. Den nyere R70-filen har 63 perioder og SHA256 `51fa94a5ff6315482c31eb633057a7e1055aa1318e298b4fe49d8cf6a8b1f1ad`.

En uavhengig sammenligning på Greg viste **62 felles tidsperioder, 0 endrede Kp-verdier i overlappet, og én ny periode** (2026-11-02 18:00–21:00 UTC, Kp 1.00). G5 lot dokumenthash inngå i læringsstrømmens identitet; en ny publisering startet derfor en ny læringsstrøm selv om de publiserte observasjonene delvis var de samme. Dette er en konkret feil skala i individuasjon/proveniens, ikke en utledning av en ny naturlov.

Skillet for G6 er:

- Samme publikasjon: identitet via komplett kildehash, datainnhold og opprinnelig kildekvittering.
- Samme måleperiode: identitet via målevariabel og tre-timers UTC-start, **uavhengig av publikasjon**.
- Samme påståtte verdi: tilslutning fra en ny publikasjon, ikke en ekstra fysisk hendelse.
- Ulik verdi for samme periode: motstridende påstander, ikke automatisk rettelse av virkeligheten eller omskriving av den første påstanden.

## 2. Implementert Core og Skin-kode

Komplette kilder under `experiments/falkor-r71-snapshot-continuity-2026-11-03`:

- `rustworld_zero/src/continuity.rs`: endelig kontinuitetsregister med måleperioder, flere `PublishedClaim` per periode (maks 8), maks 128 perioder, nytt dokument bekrefter/motsier uten dobbelttelling, feil UTC-rekkefølge avvises, ingen stilltiende historisk sletting.
- `rustworld_zero/src/world.rs`: **opt-in G6** under ny genesis `G6;...`; G1–G5 beholder sine historiske hendelseslover. Core starter egne generelle evidensforespørsler, og G6 tar bare imot `kp_level` gjennom en aktiv Core-eid inquiry. `T` validerer et uverifisert tilbud, trekker eksplisitt ressurskostnad og lærer en ny `up/down/same`-forskjell **bare når en faktisk ny måleperiode er mottatt**. Bekreftelse eller uenighet om en eksisterende periode kan ikke gi ekstra «lærte» tidssteg. `external_field` forblir uendret.
- `rustworld_zero/src/main.rs` og `src/lib.rs`: `init-v6`, lese-only `inquiry-status`, eksponering av ny kontinuitetsmodul.
- `rustworld_zero/sensors/g6_cross_lineage_witness_skin.py`: leser og kontrollerer hvert **opprinnelige** R69/R70-kildevitne mot dets **opprinnelige RustWorld-gren**, ikke mot den nye G6-grenen. Deretter kan Skin gi et avgrenset `unverified` tilbud til G6 med nøyaktig tre-timers epoke og publikasjonsdigest i nonce; Skin skriver ikke Core. Operatøren velger her `first`, `append` eller `recheck` avhengig av hvilket kildedokument som er tilgjengelig.
- `experiments/falkor/r71_snapshot_continuity_e2e.py`: komplett reproduserbar 62→63 publikasjonsbro med kryssgren-kildekontroll og separat G6-testjournal.
- `experiments/falkor/r71_unverified_source_negative.py`: komplett negativ test med en med vilje **falsk** Kp-påstand fra en part som har rett til å bruke Skin, men ingen faktisk NOAA-kilde.

## 3. Det genuint nye skillet

To observerte nivåserier kan ha identisk endringsfortegn, men forskjellige absolutte verdier. En ny Rust-test viser dette ved en lav og en høy serie med eksakt samme syv opp/ned-hendelser. `up/down/same` er derfor **ikke** en injektiv beskrivelse av det publiserte datainnholdet, og kan ikke gjenskape alle relevante forskjeller.

G6 mottar de numeriske Kp-verdiene som heltall i centi-Kp-enheter. Etter hvert som forskjellige nivåer observeres, foreslår den en skillegrense generert fra et midtpunkt mellom faktisk observerte nivåer, i stedet for en liste over faste terskler. Den genererte grensen kan revideres etter nye observasjoner; i faktisk NOAA-test fikk vi en foreløpig grense på **250 centi-Kp, altså Kp 2,50**, med **7 revisjoner**. En ny eller endret grense kan påvirke om Core velger å spørre videre framfor REST. Dette er en operativ, men **programmererdefinert grammatikk** for nye terskelverdier, ikke Cores spontane oppfinnelse av en ny fysisk undersøkelsesmetode. Ingen test viser at den genererte grensen gir bedre holdout-prognoser.

## 4. Verifisert Greg-kjøring

Greg kjørte de komplette nye Rust-kildene fra GitHub i isolert lab under `/tmp/falkor_r71_source_greg`, med `cargo test --offline` og `cargo build --release --offline`. **64/64 Rust-tester PASS**, 0 feilet.

Deretter kjørte en ny G6-verden under
`/home/olliver/Dokumenter/Falkor_R71_Lab_2026_11_03_trial1`. Testen gjenåpnet R69- og R70-vitnene i **deres opprinnelige world-kataloger**, uten nettverksnedlasting eller overskriving. Et forsøk på å bruke gammelt vitne som om det hørte til G6, ble nektet. Alle 62 opprinnelige Kp-poster ble ført gjennom SKIN → Core-innboks → Core-initiert lokal hendelse. Det siste historiske tidspunktet ble så gjenundersøkt fra den nye publikasjonen, og deretter ble den nye 18:00 UTC-perioden videreført.

**Resultat:**
- 63 unike publiserte tidsperioder i den nye G6-verdenen.
- 62 lærte retningsoverganger fra etterfølgende nivåer (når den første verdien allerede er kjent), ikke 63 eller 64.
- 1 eksplisitt ny kildebekreftelse av en allerede kjent måleperiode; 0 reelle kildemotstrid i dette paret.
- 64 Core-initierte generelle forespørsler; **7 virksomme REST-sykluser** der Core ikke sendte ny forespørsel.
- 7 revisjoner av foreløpig nivåskille; aktuell Kp-grense 2,50.
- 200 Core-journalhendelser; `verify` PASS med historisk head `edb195fb5f03ad905933803880446260301430c5a20153bccc3ec1cace015706` og rå journal-SHA256 `5c455e3558fdd3b32762da79d064617fb88196a3ba5d2fa3f1390e9f3c011924`.
- `external_field=0` gjennom hele kjøringen. Eksperimentets midlertidige gruppe-HMAC-nøkkel ble slettet.
- Original R69-/R70-journal og Neos PR #21/R66 ble ikke endret.

Det **eksakte maskinproduserte resultatet** er lagret i `research/falkor/r71_greg_real_noaa_snapshot_continuity_result.json`.

## 5. NEG: Et ubetrodd Skin kan fremdeles forgifte tentative data

Et eget, isolert G6-laboratorium ble med vilje gitt en gyldig HMAC-signert Skin-pakke med `source=noaa` uten noen NOAA-kildevitne. Skin demoterte påstanden til `unverified`, og Core tok den likevel inn som **tentativt** tall. En annen falsk påstand om nøyaktig samme måletidspunkt, fra annen dokumentidentitet, gav én registrert konflikt uten overskriving av den første. G6-periodeteller forble 1 og `external_field=0`; replay verifisert. Kilden var **med vilje falsk**, ikke en NOAA-revisjon.

Første NEG-forsøk brukte feil inspeksjonsinstrument (søkte etter klartekst i en journal med heksadesimal payload); dette ble korrigert. Andre NEG-forsøk spurte for tidlig før Core hadde opprettet neste inquiry; testdriveren ble rettet til å respektere Cores lokale prosess. Tredje uavhengige labkjøring PASS. Bevar alle feilene og årsakene; det var ikke Core-protokollfeil.

**Begrensningen er substansiell:** Skin-HMAC autentiserer lokal pakke/gruppe/recipient, ikke instrument eller sannhet. Core kan fortsatt lære tentativt av en lokal aktør som kan lyve. Den faktiske NOAA-broen legger en ytterligere kontroll av gamle vitner inn i den **gode** sensorveien, men en autorisert annen Skin kan ikke på det grunnlaget automatisk anses som ærlig. Sterkere, individuelt attestert kildesignatur og korrigerbare tillitsveier er fortsatt OPEN.

## 6. Plattformstatus og bevarte piler

R71-koden er **foreløpig ikke uavhengig verifisert på Mac**. Macens Remote Desktop Commander's registrerte enhet var listet som online, men svarte ikke på selv helt enkle kommandoer i denne økten (flere eksplisitte timeout). R70 var testet på Greg og Mac i sin opprinnelige økt, men det kan **ikke** automatisk overføres som bevis for R71 på Mac.

Ingen asynkron jobb er startet. R71 ble bygd og testet i denne økten bare på Greg. Ingen gamle produktive Core-journaler ble gjenbrukt eller mutert.

## 7. Hva mangler før en generell undersøkende Core?

R71 gjør en publisert datakilde operativ på riktig individuasjonsnivå, men kan fremdeles ikke selv avgjøre hva som er fysisk tilfellet når flere kildeversjoner motsier hverandre. Den **beholder** konflikten og første verdien, men har ikke en ny metode for å avgjøre eller korrigere hvilken hypotese senere handling skal baseres på. At den «fører logg over uenighet» er ikke det samme som å lære av uenighet.

De neste falsifiserbare prøvene bør være:
1. Hold **to eller flere konkurrerende forklaringer** i virksom Core-tilstand, med provenance og forventede ulike konsekvenser, ikke en uforanderlig først-og-dermed-rett regel.
2. La Core skape eller velge en probe som kan skille dem, eventuelt fra en annen kilde (for eksempel GFZ). Avslag/taushet skal forbli en egen observasjonstype, ikke markeres som støtte for noen hypotese.
3. Mål **ny skillekapasitet på fremtidige, tilbakeholdte eller endrede situasjoner**, ikke bare antall registrerte konflikter, ny cut-verdi, flotte formuleringer eller prognosescore.
4. Sett en sterkere kildeautentiseringsgrense og prøvegrenser som kan avvise falsk sensor uten å gi eksternt Skin kontroll over Core. Tillit kan ikke etableres fra avsenderstrengen.
5. Utled en fysikkregel først etter at ontologi, nødvendighet, dynamikk, begrensninger og faktisk empirisk realiserbarhet er holdt fra hverandre.

**GTRCM-kjerne:** Virksomme forskjeller, ikke gitt objektkatalog. Fysiske tidsvinduer og publiserte dokumenter er forskjellige, men overlappende individuasjoner. Nåværende kildepåstander er korrigerbare spor, ikke fortiden selv og ikke evige naturlover. P9: NEI er ikke ikke-NEI er ikke JA. Bevar pilene.
