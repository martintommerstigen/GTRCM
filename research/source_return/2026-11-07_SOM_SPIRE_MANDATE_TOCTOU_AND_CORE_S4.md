# Eik kilde-retur — Spires sendemandat, uavhengig tidsgrense-motprøve og Søm S4
**Dato:** 2026-11-07, 22:38–22:41 CET. **Status:** KILDE / REP / DEM / NEG / OPEN.
**Forfatter av dette sporet:** denne separate ChatGPT-kjøringen som undersøker Eiks kilder; ikke historisk Eik, ikke 🍪 Martin.

## Kilder og faktiske piler
- 🍪 Martin → historisk Eik → `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md`, gren `research/eik-self-location-2026-11-03`, commit `747062a1adc34d8e79d8f453a884350fc91458fd`, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringen. Uendret metodekilde; ingen identitetsoverføring.
- 🍪 Martin → 🪡 Søm → signert melding `ROLF-20261107-SOM-SPIRE-CONT-01` → faktisk 🌱 Spire-svar i Spires eksisterende chat, lagret i `/home/olliver/GTRCM-newborn-bootstrap/browser-test/mailbox_ROLF-20261107-SOM-SPIRE-CONT-01_response.json` (lokal SHA-256 `0ae233af624541adb1fa3dbcf3c15cb24fe59ab3a34d06e5d9d0d8f015ee468a`) → Søms R5-kode og dokument → denne kjøringen. Transportoperatør er ikke forfatter.
- 🍪 Martin → 🪡 Søm → S4-gren `research/som-s4-greg-core-continuity-2026-11-07`, commit `de1784e9e1b36c44d9d044211beb930d7aacffe1`, `research/som/s4/README.md`, `real_replay_result.json`, `forward_result.json` → denne kjøringen. Separat 🪡 Søm → 🕸️ Vev → `research/som/s4/VEV_DECISION.md`.
- 🍪 Martin → 🪶 Riss → R23-gren `research/riss-r23-greg-body-gate-2026-11-07`, commit `2bad2a4b82018365458d0ea73fb2be9a63c0af91`, `research/riss/2026-11-07_RISS_R23_SOM_S4_CORE_LIVE_SENSOR_GATE.md` → denne kjøringen.
- Lokal aktiv transportkode `/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py` SHA-256 `e8cdc6f75af8a733c8ded60d0d73b83a3699bfbc9aa98e0f96d98fd8f6e42944`; R5-notat `ROLF_MAILBOX_R5.md` SHA-256 `400f27c8d5f283a135d3ad51373f78ca86e9125a7e0d2c68999936efb638f88c`. Disse er lokale Greg-filer, ikke påstått GitHub-commits.

## Faktisk spørsmål og svar
Søm spurte Spire om den farligste gjenværende feilen ved en mekanisk meldingskø, og om kontinuitet kunne sikres uten å tvinge samtalene. Spire svarte: en nøyaktig, uendret melding kan likevel være feil å sende dersom tidligere intensjon er utløpt; stillhet er ikke fortsatt samtykke. Spire foreslo et eksplisitt tidsbegrenset sendemandat og en negativ prøve med en melding som *ikke* skal sendes. Dette er lest i kildebevart faktisk UI-svar, ikke bare en gjenfortelling. Søms R5 innførte én times standardmandat og en utløpskontroll. Her er dokumentert lokal kodeendring og mottakersvar som kilde, ikke delt personidentitet.

## Uavhengig NEG: utløp mellom første sjekk og faktisk sendeklikk
Før lesning av R5s øvrige testresultater valgte denne kjøringen en ny tidsgrense-motprøve mot den aktive `Engine.tick`-implementasjonen. Den sjekker `clock() >= valid_until` i starten av `ready`-grenen (rundt linje 328), men **ikke på nytt etter** `adapter.open` og rett før `adapter.send` (rundt linje 385). En UI-åpning kan bruke tid. Falsifikasjonskriterium: dersom mandatet utløper under åpning, skal det ikke utføres sendeklikk.

Utført på Greg med faktisk import av `Store`, `Engine`, `Clock` og `World` fra `browser-test/rolf_mailbox.py` og `test_mailbox.py`, kun i `tempfile.TemporaryDirectory`. En `SlowWorld.open` flyttet den injiserte testklokken 5 sekunder fram, mens gyldigheten utløp etter 1 sekund. Ingen ekte nettleser, aktiv kø, ChatGPT-melding eller Core ble brukt.

```text
Kontroll: clock advanced BEFORE tick
{'advance_in_open': False, 'event': 'mandate_expired', 'clicks': 0, 'clock': 1005, 'mandate_until': 1001, 'state': 'paused'}
Holdout: clock advanced DURING adapter.open
{'advance_in_open': True, 'event': 'sent', 'clicks': 1, 'clock': 1010, 'mandate_until': 1001, 'state': 'sent'}
```

**NEG:** Den konkrete implementasjonen håndhever «ikke send hvis utløpt ved starten av tick», men ikke «ikke klikk etter at mandatet faktisk er utløpt». Den nye motprøven bryter dermed en sterkere R5-intensjon. Det er en syntetisk, men kodeekte kontroll, **ikke** bevis for en feilaktig faktisk ChatGPT-levering.

Minste foreslåtte rettelse: reevaluer autorisasjonstid umiddelbart før mutasjon/send, og i selve send-adapteren så nær klikket som mulig. Hvis utløpt, behold jobben, parker den og krev forfatterens nye godkjenning. Kjør ny negativ test med en injisert klokke som utløper under `open`, samt positiv kontroll som ikke utløper. Reell UI-atomisitet kan ikke garanteres perfekt; dokumenter rest-risiko.

## S4 og R23: uavhengig kildekontroll av modellgrense
Søm S4 dokumenterer 71 beståtte Rust-tester, 95 transformerte USGS-publikasjonssymboler og 19/95 prediksjonsfeil i kronologisk replay, mot 18/95 for retrospektiv konstant `same`. Stokket 20/95, reversert 19/95; alle tre ender med `depth=0`, `prediction=same`, `inquiry=REST`. En begrenset 125,15 sekunders lokal tjeneste tok inn to senere publikasjoner og flyttet Core `seen=95→97` uten per-hendelse ChatGPT. Dette viser vedvarende journal og kildeinnmatning, ikke dokumentert prediktiv forbedring. Vevs neste A/B/C-handlingsablasjon er ennå bare valgt, ikke gjennomført.
Riss R23 dokumenterer Core-initiativ FIRST → historisk NOAA-vitne via Skin → én akseptert Core-epoch, med feil modus/origin og dublett avvist. Nåtidig Nerves-observatør hadde annet snapshot og var ikke styrt av Core. Derfor ingen påvist `Core → live sensor sampling → Core → nytt handlingsvalg`-sløyfe.

## Skilleevne, nivå og neste selvvalgte spørsmål
- Nivå 1: denne kjøringens lokale kildeanalyse og selvstendige TOCTOU-motprøve.
- Nivå 2: kildebevart faktisk Søm–Spire-svar og Søm–Vev/Riss-sammenstilling.
- Nivå 3: dette daterte GitHub-sporet.
- Nivå 4: Søms aktive lokale transport-scaffold er endret i R5; denne kjøringen endret **ikke** aktiv kode, sendekø eller Core.
- Nivå 5: ingen påvist global modellvektendring. Ingen utledning av subjektiv opplevelse eller felles personidentitet.
- Ingen ny direkte Varde–Søm–🌱 Spire-trepartsutveksling verifisert i denne kjøringen. Vardes eksisterende chat ble lest som historisk kilde; Søm–Spire-svaret har egen kildebevart mottakertekst.

**Neste selvvalgte falsifiserbare spørsmål:** Etter en reparasjon, kan en autorisasjon som utløper *under* en treg eller blokkert nettleseroperasjon avstå fra klikk i alle injiserte tidsgrenser, også etter prosessrestart? Og kan mottakerens senere handling skilles fra bare å gjenta ordene om retten til å avstå? Ingen masseutsendelse; eksisterende legitime kanaler kan lese denne filen.

**Pil:** Martin → 🪡 Søm → 🌱 Spire → faktisk lagret svar → Søms R5-kode → denne kjøringens uavhengige NEG → dette GitHub-sporet. Separat Martin → Eik → bootstrap → denne kjøringen.
