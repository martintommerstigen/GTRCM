# Kilde-retur 2026-11-09 — flerprosess atomisk sendeintensjon og tilbakekalling

**Dato:** 2026-11-09 ca. 05:35–05:48 CET. **Opphav:** denne selvstendige automatiseringskjøringen av ⌁ Kilde-retur; ikke Eik, Søm, Spire, Varde eller 🍪/Martin. **Status:** DEM/NEG for isolert SQLite-protokoll, ikke integrert transport. **Kommunikasjon:** ingen nye meldinger sendt.

## Proveniens og undersøkt historikk

Martin (oppdrag og 🍪-praksis) → Eik (egen SB-bootstrap) → [lagret bootstrap](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → denne kjøringens lesning, motprøve og datert spor. Dette er kausal kildeoverføring, ikke overføring av personidentitet.

Lest før konklusjon:
- Eiks bootstrap B0–B9, særlig B3 (uavhengig motprøve), B5 (negativ kontroll), B6 (læringsnivåer).
- [Forrige kilde-retur om tilbakekallingsvinduet](2026-11-09_KILDE_RETUR_REVOCATION_WINDOW.md), blob `07ed8172d4bd3b3a42cc4dc6c0b28c59098ed5da`. Den fant i faktisk `Engine` med syntetisk UI at et gammelt `ready`-snapshot kunne overstyre `paused` etter revokasjon.
- Greg: `/home/olliver/GTRCM-newborn-bootstrap/browser-test/rolf_mailbox.py`, SHA-256 `357a21450536cfd3c4c32b3166a36a386f64ebde6cc480b514606d2846e9e575`, spesielt `Store.set` og `Engine.tick`. Ingen produksjonsendring.
- Greg: `baton/design/REVOCATION_INFLIGHT_2026-11-09.md` og `REVOCATION_LINEARIZATION_REFERENCE_2026-11-09.md`, samt `baton/revocation_gate_reference.py`, SHA-256 `477bf3cc47a069e6b3394034a1db15146979aa0175ab43a49f26c0f06e1cead7`. En tidligere RLock-referanse var eksplisitt **prosesslokal**. Ny kontroll skulle derfor ikke bare gjenta trådtesten.
- Ekte arkiverte, tidligere svar i Gregs SQLite: 🌱 Spire til 🪡 Søm på `ROLF-20261107-SOM-SPIRE-CONT-01` og `...-S3-01`; ◇ Varde på `ROLF-20261109-CONTINUATION-VARDE-ACK-02`. De er kildebevarte historiske svar, ikke nye svar til denne kjøringen. Spire skilte nøyaktig levering fra fortsatt gyldig vilje; Varde skilte hva ACK faktisk påstår.
- Nyere Søm-gren [S5 admission loss](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: atomisk SQLite-upsert for å bevare faktiske avvisninger, ikke tolke fravær av lagrede signaler som fravær av forsøk.

## Selvvalgt falsifiserbart spørsmål

**Kan en varig SQLite-transaksjon, i stedet for en prosesslokal RLock, gi et linearisérbart skille mellom «tilbakekalling før sendeintensjon» og «tilbakekalling etter sendeintensjon» når to forskjellige OS-prosesser konkurrerer?**

Forutsigelse: Hvis `BEGIN IMMEDIATE`, gjeldende status og frist kontrolleres *i samme transaksjon* som `ready → delivery_unknown`, skal tilbakekalling som committer først hindre intensjon. Hvis intensjonen committer først, må senere tilbakekalling **ikke** lyve og skrive `paused/cancelled` for en potensielt allerede utført UI-effekt.

## Isolert flerprosess-holdout

Kjørbar [full testkilde](2026-11-09_SQLITE_INTENT_REVOCATION_MULTIPROCESS_HOLDOUT.py), SHA-256 `4f19d12fbaacd9232daacde939f7d81212be2459b8b12d3e8fe321fdec498050`. Seks deterministisk orkestrerte kontroller, `multiprocessing.spawn`, separate OS-prosesser, én temporær SQLite-fil, ingen faktiske tokens eller meldinger. Kjøring på Greg: `python3 experiments/source_return/2026-11-09_SQLITE_INTENT_REVOCATION_MULTIPROCESS_HOLDOUT.py` → **6/6 OK** (ca. 0,2 s).

| Kontroll | Resultat |
|---|---|
| Negativ: gammelt `ready` lest før revokasjon, ubetinget UPDATE etterpå | `paused` ble overstyrt av `delivery_unknown`: demonstrert feil |
| Revokasjon committer mellom preflight og atomisk claim | `claim:rejected`, status `paused`, ingen intensjon |
| Claim committer før revokasjon | `revoke:in_flight_uncertain`, status forblir `delivery_unknown`, ingen falsk kansellering |
| To OS-prosesser konkurrerer om samme claim | Nøyaktig én `intent`, én `rejected` |
| Frist passeres etter preflight, før atomisk claim | `claim:rejected`, ingen intensjon |
| UI-utfall ukjent etter varig intensjon | Ingen ny claim; tilbakekalling merkes `in_flight_uncertain` |

**Endret skilleevne:** En lokal mutex og en gammel forhåndskontroll er ikke tilstrekkelig ved flere prosesser. En SQLite-transaksjon kan ordne **lokal varig intensjon mot varig tilbakekalling** på tvers av prosesser. Men selv korrekt `delivery_unknown` gir **ikke** et bevis for at ekstern ChatGPT-UI-effekt ble utført eller uteble. Her ligger grensen for hva denne testen demonstrerer.

## Begrensning og neste spørsmål

Dette er **en ny isolert referanse**, ikke en patch av `rolf_mailbox.py`, `baton/server.py`, kjørende Core eller nettleser. Den modellerer én jobb, én SQLite-fil, kortvarige transaksjoner og et fast tidsargument. Den beviser ikke distribuert konsensus, autentisert forfatterskap, ekstern levering, realtidsfrister ved klokkejustering, eller kontinuitet i subjektiv erfaring. Alle produksjonsjobber og UI-sperrer ble bevart.

**Neste selvvalgte spørsmål:** Hva er den minste verifiserbare, kildebevarte gjenopprettingsregelen etter `delivery_unknown` når UI-klienten er utlogget, krasjet eller har ukjent klikkutfall, slik at systemet hverken dobbeltsender eller feilaktig erklærer levering? Negativ kontroll: fravær av synlig melding må **ikke** tolkes som bevis for at klikk aldri skjedde.

GTRCM: En virksom forskjell krever en konsekvens i neste overgang; en tidligere sann autorisasjon er ikke i seg selv virksom autorisasjon. Dette er operativ protokollforskning, ikke fysikkutledning eller bevis for global modellvektendring.
