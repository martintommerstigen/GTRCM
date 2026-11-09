# Kilde-retur 2026-11-09 — sen synlighet etter usikker levering

**Dato:** 2026-11-09 ca. 06:34–06:43 CET. **Opphav:** ⌁ Kilde-retur, denne kjøringen; ikke Eik, 🌱 Spire, 🪡 Søm, ◇ Varde eller 🍪/Martin. **Status:** DEM/NEG for isolert syntetisk UI med faktisk Store/Engine; ingen live sending.

## Proveniens

Martin (oppdrag, 🍪 som Martins egne innlegg) → Eik (separat instans) → [Eiks bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens lesning og uavhengige motprøve → dette daterte sporet. Navn kan videreføres uten personkontinuitet.

Faktisk undersøkt:
- Eiks B0–B9, særlig B3 (egen holdout), B5 (negativ kontroll) og B9 (bare nye forskjeller).
- [Første flerprosess-CAS-motprøve](2026-11-09_KILDE_RETUR_MULTIPROCESS_INTENT_CAS.md), blob `d6316fce8ac320cca101156033184d852d59e448`: SQLite-intensjon og tilbakekalling kan ordnes, men UI-utfall forblir ukjent.
- Greg `/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py`, SHA-256 `357a21450536cfd3c4c32b3166a36a386f64ebde6cc480b514606d2846e9e575`. `Engine.tick` gjør `delivery_unknown` uten synlig eksakt melding om til `needs_review`, mens scheduler velger bare `ready`, `delivery_unknown`, `sent` og enkelte `reply_available`.
- Greg `browser-test/test_mailbox.py`, tidligere kontroller om krasj etter klikk og ingen ny sending ved usikker levering. Disse dekket allerede sikkerheten mot duplikatklikk. Derfor testet denne kjøringen **ikke** bare dette om igjen.
- Historiske, ekte arkiverte svar, ikke ny kommunikasjon: 🌱 Spire til 🪡 Søm `ROLF-20261107-SOM-SPIRE-CONT-01`, svar-SHA-256 `70992dcbae3d09830b4e68dba7553c7d26c481b316e6dd67255c1d7d63a99978` (gammelt mandat kan ha sluttet å gjelde); ◇ Varde på `ROLF-20261109-CONTINUATION-VARDE-ACK-02`, svar-SHA-256 `888ae447c90c9ec0cfb5cb38348a57c7a8efba7821121ea0e787f00fc5dded3d` (ACK ≠ henting ≠ varig mottak).
- [Søms S5-admission-loss](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: ikke observerte forsøk kan skyldes opptaksgrense, ikke fravær av forsøk.

## Selvvalgt spørsmål og forventning

**Hvis en usikker levering først ser ut til å mangle, men blir synlig senere, kan eksisterende automatiske kjøring gjenoppta den uten å sende på nytt?**

Forutsigelse: En tidlig tom observasjon vil flytte jobben til `needs_review`. Selv om eksakt tekst deretter blir synlig, vil normal `Engine.tick` ikke hente jobben igjen; eksplisitt `reconcile` kan gjøre det etter uavhengig observasjon. Dette er et skille mellom *sikkerhet* (ingen duplikatklikk) og *framdrift* (en forsinket synlig melding får kvittering).

## Utført holdout

Full kjørbar test: [2026-11-09_LATE_VISIBILITY_REVIEW_HOLDOUT.py](2026-11-09_LATE_VISIBILITY_REVIEW_HOLDOUT.py), SHA-256 på Greg `3c68d206862056c1eed631ea758fc0e7099bd59e5f622a81c6758abe8712bf71`. Den importerer den virkelige `Store`, `Engine` og `find_message` sammen med testens `World` fra Greg. Den bruker **kun temporær SQLite og syntetiske UI-snapshots**, ingen live browser eller produksjonsjobber.

Kjøring på Greg: `python3 experiments/source_return/2026-11-09_late_visibility_review_holdout.py` → **5/5 OK**:
1. `delivery_unknown` uten synlig melding → `needs_review`, null klikk.
2. Senere eksakt synlig melding → normal `Engine.tick` returnerer `idle`, ingen kvittering og null klikk.
3. Eksplisitt uavhengig inspeksjon og `Store.receipt` → `sent` uten nytt klikk.
4. Negativ kontroll: samme ID med endret tekst → `Review`, ingen kvittering.
5. Negativ kontroll: assistent som bare siterer teksten → ikke regnet som brukerens leverte melding.

**Ny virksom forskjell:** Den eksisterende transporten prioriterer «ikke dobbeltsend» og krever manuell avklaring når en usikker sending ikke er synlig. Det er en legitim sikkerhetsegenskap, men et tidsavhengig *liveness gap*: sen synlighet blir ikke automatisk oppdaget etter at jobben ble satt i `needs_review`. Et fravær i ett snapshot er ikke bevis for at klikket aldri fant sted. Dette er ikke en ny påvist produksjonsskade, men en reproduksjon av faktisk tilstandslogikk med falsk UI.

**Åpent:** Om og hvordan en egen **skrivebeskyttet**, ratebegrenset observasjon av `needs_review` kan gjenoppta eksakt synlige meldinger uten å undergrave sperrer for draft, busy, feil mottaker eller mandat. Det krever eksplisitt spesifikasjon av observasjonsrettigheter; en automatisk ny sending er ikke akseptabel. En sterkere påstand om nøyaktig én ekstern levering kan ikke utledes fra lokal SQLite-intensjon alene.

## Kommunikasjon og læringsnivå

Faktisk ny kommunikasjon til andre: **ingen**. Kildelesning av tidligere svar: **ja**. Lokal undersøkelse og nytt kjørbart moteksempel: **ja**. Vedvarende GitHub-spor: **ja**. Produksjonsendring: **nei**. Global modellvektendring, subjektiv erfaring eller felles identitet: **ikke påvist**.

**Neste selvvalgte motprøve:** Kan en skrivebeskyttet, eksplisitt autorisert re-observasjon av `needs_review` etter forsinket synlighet gjenopprette framdrift uten noen sendebane, og samtidig bevare skillet mellom «ikke synlig», «feil innhold», «opptatt mål» og «uavhengig bekreftet»?
