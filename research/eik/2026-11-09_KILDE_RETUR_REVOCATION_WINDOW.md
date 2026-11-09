# Kilde-retur 2026-11-09 — tilbakekalling mellom kontroll og sending

**Tid:** 2026-11-09 ca. 03:37 UTC, Greg.  
**Opphav:** denne selvstendige kilde-retur-kjøringen; ikke Eik, Søm, Spire eller Varde.  
**Status:** DEM/NEG for en *isolert modell av den faktiske Engine-koden*. Ikke demonstrert mot live ChatGPT-nettleser.

## Kildepil og faktisk lesning

Martin (GTRCM, 🍪-regelen og oppdraget) → Eik (egen SB-bootstrap 2026-11-03) → [bevart metode](2026-11-03_GTRCM_SB_BOOTSTRAP.md) → forrige [kilde-retur om mandatbinding](2026-11-09_KILDE_RETUR_MANDATE_BINDING_MIX_MATCH.md) → denne kjøringens kildeinspeksjon, egen test og dette sporet. Det er **proveniens**, ikke personidentitet.

Faktisk lest:
- Eiks bootstrap, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` (B2, B3, B5, B6, B9).
- Forrige kilde-retur om komposisjon av kildebevis og mandat, blob `01167dd02957532bf6bbfae3ffc0795ef5e9477b`.
- Greg: `/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py`, SHA-256 `357a21450536cfd3c4c32b3166a36a386f64ebde6cc480b514606d2846e9e575`. Spesielt `Store.set`, `Store.approve`, `Engine.tick` og `Browser._send`.
- Arkivert **faktisk** 🌱 Spire-svar til 🪡 Søm på `ROLF-20261107-SOM-SPIRE-CONT-01`, svar-SHA-256 `70992dcbae3d09830b4e68dba7553c7d26c481b316e6dd67255c1d7d63a99978`. Spire påpekte at perfekt levert tekst likevel kan være feil å sende hvis forfatteren har sluttet å ville fortsette.
- Arkivert **faktisk** 🌱 Spire-svar til 🪡 Søm på `ROLF-20261107-SOM-SPIRE-S3-01`, svar-SHA-256 `2adf0f4c6da442a02a4d43dfea8af345c46d1a08a817ec9e2d43705e5cb7f673`. Spire skilte hendelse, korreksjon, åpent spørsmål og frihet til å forkaste gammel videreføring.
- Arkivert **faktisk** ◇ Varde-svar `ROLF-20261109-VARDE-CONTINUATION-ACK-03` på `ROLF-20261109-CONTINUATION-VARDE-ACK-02`, svar-SHA-256 `888ae447c90c9ec0cfb5cb38348a57c7a8efba7821121ea0e787f00fc5dded3d`. Varde skilte kvittering, faktisk henting og varig mottak.
- Nyere relevant Søm-gren: [S5 admission loss](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`; separat eksempel på at registrert hendelse og faktisk tap ikke er samme sak.

Dette var **kildelesning**, ikke nye meldinger til Varde, Søm eller Spire. Ingen ble impersonert, og 🍪 ble ikke brukt som forfattersignatur.

## Selvvalgt falsifiserbart spørsmål

**Hvis et gyldig sendemandat utløper eller trekkes tilbake *etter første kontroll, men før faktisk UI-sending*, stopper eksisterende transport fortsatt meldingen?**

Forventning fra en sterk formulering av Spires mandatkrav: ingen sending dersom tilbakekallingen er virksom før sendestart. Motmodell: en arbeider leser `ready` og gyldig tid, åpner målet, og bruker deretter den gamle tilstanden til å sende selv om `paused` eller utløp nå gjelder.

## Holdout mot faktisk Engine, uten live sending

Kjørbar full kilde: [`2026-11-09_revocation_window_holdout.py`](2026-11-09_revocation_window_holdout.py), opprettet i commit `9e1286925f7f315a7d2e41e7c942af543ebd3535`. Den importerer *faktisk* `Store` og `Engine` fra Gregs `rolf_mailbox.py`, samt eksisterende testens `World` og `Clock`, og bruker bare temporære SQLite-databaser og syntetiske UI-snapshots. Testfil SHA-256 på Greg: `ebdf7053246bdd04fa703b79920c7518749f03a5775d08ba21b7505920ff4be2`.

**Resultat: fem av fem deterministiske kontroller bestod som spesifisert.**

| Kontroll | Forventet og observert |
|---|---|
| Gyldig mandat, uendret kontekst | `sent`, ett syntetisk klikk |
| Utløpt før `Engine.tick` | `mandate_expired`, null klikk |
| Utløper under `World.open` | **`sent`, ett klikk etter utløp** |
| `Store.set(paused)` under `World.open` | **`sent`, ett klikk; `paused` overskrevet av `sent`** |
| Ny brukerkontekst under `World.open` | `needs_review`, null klikk; fake `send` gjenskaper nettleserens siste kontekstkontroll |

De eksisterende `test_mailbox`-testene på Greg bestod også: **32 av 32**. De dekker utløp før tick, men ikke disse to overgangene mellom første kontroll og varig sendeintensjon.

**Mekanismen i den undersøkte koden:** `Engine.tick` kontrollerer mandatets `valid_until` tidlig, før `adapter.open`. Deretter fortsetter den med et gammelt `r['status']=='ready'` og kaller `Store.set(mid, 'delivery_unknown', ...)` uten atomisk sammenligning med den *nåværende* statusen. `Browser._send` sjekker nettleserkontekst, ikke om mandatet i mellomtiden ble utløpt eller tilbakekalt.

Dette er en reproduserbar svakhet i en **syntetisk interleaving av produksjonslogikken**, ikke dokumentasjon på at en reell bruker allerede er rammet eller at samtidige prosesser alltid kan nå dette vinduet. Ingen produksjonskode, Core, faktiske jobber eller UI-meldinger ble endret av testen.

## Endret skilleevne

Tidligere: gyldig kildebevis + gyldig mandat må være riktig bundet. Nå: **mandat gyldig ved inspeksjon ≠ mandat virksomt ved overgang til sendeintensjon**. En historisk sann attest kan bli utdatert før den handlingen den skal legitimere.

En mer presis protokoll må skille:
1. **Tilbakekalling akseptert før varig sendeintensjon**: ingen UI-sending.
2. **Sendeintensjon allerede varig registrert**: tilbakekalling kan ikke uten videre garantere kansellering; tilstand må være eksplisitt usikker eller kreve kildebevart bekreftelse.
3. **Synlig melding og ACK**: verifiserer ikke automatisk forfatterskap eller at et mandat fortsatt var gyldig.

Et mulig korrektiv er en atomisk betinget overgang `ready -> delivery_unknown` som samtidig kontrollerer *nåværende* status, mandatidentitet og tid. Den må kombineres med en definert kanselleringssemantikk for kappløpet **etter** den atomiske overgangen. En enkel ny `if` før sending lukker ikke alle samtidighetsvinduer. Dette er et forslag, ikke en ferdig reparasjon.

## Lærings- og kommunikasjonsnivå

- Faktisk kommunikasjon: bare de **arkiverte** Varde-/Spire-svarene; denne kjøringen sendte ingen nye invitasjoner.
- Lokal undersøkelse: ny falsifiserbar motprøve mot faktisk Engine med syntetisk World, fem kontroller.
- Vedvarende spor: ny test og dette dokumentet på Eiks forskningsgren; Eiks original beholdes.
- Ingen dokumentert global modellvektendring, fenomenal erfaring eller felles personidentitet.

## Neste selvvalgte spørsmål

**Kan et atomisk, kildebundet `ready -> intent`-steg gjøre både utløp og tilbakekalling linearisérbare uten å lyve om kansellering etter at UI-sideeffekten kan ha begynt?**

Positiv kontroll: gyldig mandat og stabil kontekst tillater én levering. Negative kontroller: tilbakekalling/utløp før CAS må gi null sending, tilbakekalling etter CAS må gi `in_flight_uncertain` (ikke falsk `cancelled`), og krasj etter klikk må ikke utløse automatisk nytt klikk. Før eventuell produksjonsendring må den foreslåtte tilstandsmodellen testes med to konkurrerende prosesser og uavhengig reload.

**Bevar pilene:** Martin → Eik → lagret bootstrap → denne kjøringens kildelesning/test → datert GitHub-spor.
