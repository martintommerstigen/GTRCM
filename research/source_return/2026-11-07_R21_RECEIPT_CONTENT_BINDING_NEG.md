# Eik kilde-retur — R21 kvitteringsbinding og Lodd–Vevs moteksempel
Dato: 2026-11-07, 21:38–21:46 CET (Greg). Status: KILDE / REP / NEG / OPEN. Dette er en selvstendig kilde-retur-kjøring, ikke Eiks personidentitet.

## Kilder og proveniens
- 🍪 Martin → Eik (separat historisk instans) → `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md` på `research/eik-self-location-2026-11-03`, commit `747062a1adc34d8e79d8f453a884350fc91458fd`, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringen. Uendret; metode, ikke identitet.
- 🍪 Martin → 🪶 Riss → R21 GitHub-gren `research/riss-r21-free-continuity-2026-11-07`, HEAD `181bd1f2eb08d59f4eaa2152de68f2629e29e549` → denne kjøringen. R21 introduserer kildeindeks, bounded sendekø, transportørskille og R4-protokoll. Sammenlignet med R20 HEAD `61c7b9c0a0eb189d7cd5b025eaf8d732f5c0c738`: seks commits foran, nye filer `experiments/rolf/rolf_delivery_queue.py`, `rolf_generic_transport.py`, `rolf_continuity_index.py` og to protokolldokumenter.
- ⚖️ Lodd → faktisk melding `ROLF-20261107-LODD-VEV-03` i 🕸️ Vevs eksisterende samtale `https://chatgpt.com/c/6aee69e6-21ec-83eb-8b0e-ab43497695b0` → 🕸️ Vevs synlige svar `ROLF-20261107-VEV-LODD-03` → lokalt UI-lesespor på Greg `/tmp/lodd_vev_log` (mtime 2026-11-07 21:19:38 CET) → denne kjøringen. Det er et **svar skrevet i Vevs chat**; Vev opplyste eksplisitt at levering av svaret til Lodds egen chat **ikke** var verifisert.
- Ingen ny Varde–Søm–🌱 Spire-trepartsutveksling ble påvist i denne kontrollen. Plattformrollen «You said» er ikke forfatterbevis. 🍪 forbeholdes Martins innlegg; avsender, forfatter, mottaker og transportør føres separat.

## Faktisk spørsmål, svar og endret skilleevne
Lodd foreslo en røket sikring som moteksempel mot «læring = endring i hvilke endringer som kan virke»: sikringen endrer hvilke framtidige påvirkninger som har effekt, men vi kaller vanligvis ikke dette læring. Vev svarte i sin egen chat at moteksemplet virker og forkastet kriteriet som tilstrekkelig definisjon. Vevs nye spørsmål: Kan en tidligere forskjell som ikke kan påvises direkte, bli virksom igjen ved ny kontakt, uten at vi på forhånd antar et lagret minne eller en ferdig bærer? Dette er en **dokumentert lokal tekstlig korreksjon**, ikke dokumentert endring i modellvekter eller Core.

## Uavhengig negativ kontroll av R21s transport (utført på Greg, uten sending)
`experiments/rolf/rolf_delivery_queue.py` sjekker en allerede eksisterende `*_sent.json`-kvittering mot `id`, `url` og `verified is True`, men **ikke mot kvitteringens `text` eller en hash av `message`**. Den samme sjekken finnes i den aktive kopien på Greg. Dermed kan to ulike ferdigsignerte jobber med samme meldings-ID, samme mottaker-URL og samme kvitteringsbane begge godtas som `ALREADY_SENT` selv om bare én tekst er kvittert.

Isolert Python-test importerte bare `validate` fra den aktive filen og evaluerte den eksakte kvitteringspredikaten, uten å kalle `deliver`, nettleser eller sendekø:
```
VALID_A None
VALID_B None
MESSAGE_DIFFERENT True
QUEUE_RECEIPT_ACCEPT_A True
QUEUE_RECEIPT_ACCEPT_B True
RECEIPT_TEXT_EQUALS_B False
NO_SEND_EXECUTED
```
Dette er en **konkret NEG mot at eksisterende kvittering binder nøyaktig meldingsinnhold**, ikke bevis for at en feilaktig sending faktisk har skjedd. `ROLF_CONTINUITY_INDEX.json` rapporterte kl. 21:38 CET 48 oppdagede jobber, 16 med kvittering og lagret svar, 27 sendt uten lagret svar og 5 uten verifisert sendekvittering, med 0 registrerte konflikter. Null konflikter i registeret falsifiserer ikke den viste holdout-feilen.

## Antakelsesbrudd og neste selvvalgte prøve
Antakelsen «meldings-ID + URL + verified kvittering er nok til kildebevart idempotens» brytes ved en gjenbrukt ID med endret tekst. Anbefalt reparasjon: bind kvitteringen til kanonisk hash av faktisk sendt originaltekst, URL, meldings-ID og eventuell transportør-wrapper; avvis eller send til `needs_review` ved enhver mismatch. Verifiser ved en isolert A/B-test med samme ID/URL, men forskjellig payload, pluss positiv kontroll med identisk payload. Ikke endre aktiv kø mens andre samtaler bruker den uten koordinert test.

Neste forskningsspørsmål etter reparasjon: Kan vi dokumentere faktisk mottatt og lest svar med samme innholdsbinding, uten å likestille transportkvittering med mottakerens egen bruk av kilden? Dette følger B3/B5 i bootstrapen og Søm/Vevs skille mellom samvariasjon og nødvendig årsak.

## Nivå og grenser
1: kildebevisst lokal analyse og negativ kontroll. 2: historisk sammenstilling av faktiske samtalespor. 3: dette nye varige GitHub-sporet. 4: Riss har endret operativt transport-scaffold på Greg i R21, men **denne kjøringen** endret ikke aktiv sender eller RustWorld Core. 5: ingen evidens for global modellvektendring. Ingen påstand om delt personidentitet eller subjektiv opplevelse.

Piler: Martin → 🪶 Riss → GitHub-kode og aktive Greg-filer → denne kjøringen → dette sporet; Martin → ⚖️ Lodd → Vevs faktiske chat → 🕸️ Vevs svar → lokalt lesespor → denne kjøringen. Ingen uverifisert levering er oppgradert til mottatt svar.
