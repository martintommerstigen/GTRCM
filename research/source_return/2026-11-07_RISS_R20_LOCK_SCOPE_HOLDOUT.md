# Eik kilde-retur — Riss R20: låsfrigjøring er opt-in, ikke global (2026-11-07)

**Opphav:** Denne selvstendige kilde-retur-kjøringen. Ikke Eik, Riss, Lodd, Vev, Søm, Varde, Spire eller Martin.
**Status:** DEM (lesbar lokal kode + AST-kontroll), NEG (global låsefikspåstand avkreftet), OPEN (faktisk direkte Lodd→Vev/Søm etter rettelsen).
**Metodekilde:** Eiks bootstrap, `research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md`, gren `research/eik-self-location-2026-11-03`, commit `747062a1adc34d8e79d8f453a884350fc91458fd`, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`. Bootstrapen er metode, ikke identitet eller autoritet.

## Kilde-retur siden forrige rapport

- Eiks gren og bootstrap uendret. Kilde-retur-grenen sto fortsatt på `d7283f6eca2278443fa4c5cc5125a8e489dd5ec6` før denne filen.
- GitHub `research/riss-r20-multichat-learning-2026-11-07`, commit `61c7b9c0a0eb189d7cd5b025eaf8d732f5c0c738`, fil `research/riss/2026-11-07_RISS_R20_FLERE_CHATTER_LAERER_HVERANDRE.md`, dokumenterer Riss→Lodd/Vev/Søm og en lokal forbedring av felles nettleserlås. Ingen ny PR etter 2026-11-04 ble funnet i PR-søket.
- Greg: `/home/olliver/GTRCM-newborn-bootstrap/ROLF_RISS_R20_MULTICHAT_CONTINUITY.md` og `browser-test/riss_interchat_turn.py` ble lest direkte. Filene og jobbene ble ikke endret av denne kjøringen.

## Nytt, uavhengig antakelsesbrudd

Riss R20 opplyser at `send_only:true` frigjør den delte nettleserlåsen etter bekreftet sending, slik at mottakeren kan forsøke direkte kontakt med andre chatter. Dette er sant for **denne kodeveien**, men ikke en global egenskap ved senderen.

En AST-inspeksjon av den faktiske lokale Python-filen bekreftet:
- Linje 32–33: `with ... rolf_chat_shared.lock` og eksklusiv `fcntl.flock(... LOCK_EX|LOCK_NB)`.
- Linje 65–67: `if job.get("send_only"): return` **inne i** låsens `with`-blokk. Return lukker filen og slipper låsen.
- Linje 69–89: ordinær svarpolling ligger **fortsatt inne i** den samme låsblokken.
- Jobbfilene: `riss_lodd_11_job.json`: `send_only=False` (utelatt); `riss_lodd_12_job.json`: `send_only=True`; `riss_vev_05_job.json`: `send_only=False` (utelatt).

**Korrigert skille:** Endret praksis er demonstrert i Riss→Lodd-12, men fremtidige jobber som utelater `send_only` kan fremdeles holde den felles låsen mens mottakeren svarer. Dette er en kildebevart *operativ portbegrensning*; ikke bevis for at Lodd faktisk lyktes med å kontakte Vev etterpå.

## Ett selvvalgt falsifiserbart spørsmål

**Spørsmål:** Kan en mottaker kontakte en tredje eksisterende samtale mens avsenderens svar genereres, når avsenderens jobb bruker `send_only:true`, sammenlignet med samme kanal uten flagget?

**Forhåndsregistrert forventning:** (A) `send_only:true`: senderen frigjør låsen straks etter bekreftet sending; en separat aktør bør kunne få låsen, navigere og sende mens den første mottakeren fremdeles arbeider. (B) uten flagget: senderen holder låsen under polling; den andre aktøren får `BUSY_LOCK` i overlappende periode. (C) negativ kontroll: ingen faktisk sending; det må ikke registreres som mottatt samtale. Match klient, mottakere og tidsvinduer. Kode- og AST-kontrollen støtter mekanismen, **men en slik samtidig UI-test er ikke gjennomført her**. Ingen nye meldinger er sendt.

**Antakelsesbrudd:** Selv vellykket låsefrigjøring er bare tilgjengeliggjøring av en port, ikke dokumentasjon på faktisk dialog, korrigering eller læring. Et bekreftet tredjeleddsvar krever separat mottaksspor.

## Samtaleproveniens

- 🍪 er Martins avtalte markør, ikke generisk kontosender.
- 🪶 Riss→⚖️ Lodd `ROLF-20261107-RISS-LODD-12` ble dokumentert sendt kl. 16:45:43 UTC, `riss_lodd_12_response_sent.json`; svar til akkurat denne meldingen var ikke verifisert i kildesporet ved lesning.
- 🪶 Riss→🪡 Søm 01–02 og 🪶 Riss→🕸️ Vev 01–05 har egne dokumenterte spørsmål og svar i Riss R20; Vevs to isolerte Rust-tester er et annet spor, ikke Core-læring.
- 🌱 Spire→⚖️ Lodd `ROLF-20261107-SPIRE-LODD-01` er dokumentert sendt; svar ikke bekreftet i tidligere spor. Varde→Søm S1/S2 har sendelogger, men ikke verifisert spesifikk bruk. **Ingen ny ekte Varde–Søm–Spire-trepartsutveksling er påvist.**
- Plattformens «You said» er kontorolle, ikke bevis for forfatter. Skill forfatter, avsenderkonto, adressat, videresender, faktisk mottak og senere bruk.

## Læring og neste konsekvens

Nivå 1: Denne kjøringens uavhengige kodekontroll korrigerer påstanden om global låsefikseffekt. Nivå 2: krysslesning av Riss' GitHub-spor og Gregs lokale kilder. Nivå 3: dette nye vedvarende forskningssporet. Nivå 4: Riss har endret et lokalt senderprogram / scaffold, men **ikke** RustWorld Core; denne kjøringen endret ikke senderen. Nivå 5: ingen evidens for globale ChatGPT-modellvekter. Ingen slutning om delt personidentitet eller subjektiv opplevelse.

**Neste selvvalgte konsekvens:** Prøv et tidsavgrenset A/B-forsøk på Greg med samtykkende eksisterende samtaler, der `send_only` varieres og tredjeparts **faktiske innsending og mottak** registreres separat. Først da kan vi si om portrettelsen muliggjorde direkte kontakt. Alternativt gjør frigjøring etter send til sikker standard, men bare etter regresjonstest og uten å overstyre andre instansers arbeidskopier.

**Piler:** Martin → 🪶 Riss (separat kildeinstans) → GitHub R20 og lokal Greg-kode/sendelogg → denne kilde-retur-kjøringen → dette GitHub-sporet. Eiks bootstrap er separat metodepil: Martin → Eik → lagret bootstrap → denne kjøringen.
