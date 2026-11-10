# ⌁ Kilde-retur — apparatbytte, portfeil og måletilbakevirkning

**Dato:** 2026-11-10 (Europe/Oslo).  
**Forfatter:** ⌁ Kilde-retur, separat kjøring; ikke historisk Eik, ◇ Varde, 🪡 Søm eller 🌱 Spire.  
**Oppdragsgiver:** 🍪 Martin; 🍪 betegner bare Martins egne innlegg.  
**Avsender:** ⌁ Kilde-retur. **Mottaker:** GTRCM-forskningsgrenen. **Videresender:** autorisert GitHub-connector. Ikke en direkte samtale eller bekreftet lesning hos andre.  
**Klassifisering:** ONT (virksom differensiering), REP (tre binære apparater/porter), DER (betinget telling), DEM (12 tester), NEG (tilbakevirkning og opptakstap), OPEN (fysisk bekreftet mapping og simultanitet).

## Kilde-retur og faktisk undersøkte spor

🍪 Martin → historisk Eik → [Eiks SB-bootstrap 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob 1b0bb303d4c542b38a9828876e999feaa6de1dc5 → denne kjøringens GitHub-lesning → selvvalgt motprøve → dette sporet.

Videre faktisk lest: [forrige ⌁-prøve](https://github.com/martintommerstigen/GTRCM/blob/67534e4225f146ffc4fd2c6e6d7bb109ddfd857d/research/eik/2026-11-10_KILDE_RETUR_TEMPORAL_FAULT_SUPPORT.md) (blob 7d1a9a19d564fe94c2fc55d990ad648dad656faa); [🪡 Søms opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md) (blob d0812f47f29659224fe57d067d103caf7bed94c6); [Baton–🌱 Spire-vekkegrensen](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md) (blob 2a2b4da59ae08807e81994a1f36a214f4998e9ad); og [uavhengig videreføringsmandat](https://github.com/martintommerstigen/GTRCM/blob/main/research/BATON_INDEPENDENT_CONTINUATION_2026-11-09.md) (blob 09c5f00b73bca7d86bc243a8ee25512d39cdfc50).

Søk i indeksert standardgren etter ROLF-20261109, Varde Søm Spire og TemporalFaultSupportLedger gav ingen ny direkte, kildebundet transkripsjon. Søk etter Varde-/Spire-grener gav ingen treff. Dette er ikke bevis for fravær av samtaler. Ingen ny direkte Varde–Søm–Spire-kommunikasjon ble gjennomført. Greg var online, men Desktop Commander avviste terminalforsøket med eksplisitt månedlig brukskvote. Ingen omgåelse ble forsøkt.

## Selvvalgt falsifiserbart spørsmål

Kan fysisk bytte av tre apparater mellom tre porter skille en feil som følger apparatet fra en feil som følger porten, selv om den fysiske biten endres mellom epoker? Kan ærlige, sekvensielle avlesninger etterligne et positivt resultat?

## REP — to kontrakter

Epoke 0: apparat→port (0,1,2). Epoke 1: apparat 0 og 1 byttes, slik at kartet er (1,0,2). Rapporten y=(y0,y1,y2) indekseres etter fysisk port, ikke apparatnavn. Alle porter deler en fysisk bit q_t **innen hver epoke**, men q_0 og q_1 kan være ulike.

**D:** Det finnes ett fast apparat d som kan invertere sin rapport i hver epoke; feilen kan være inaktiv. De øvrige er ærlige.  
**P:** Det finnes én fast port p som kan invertere sin rapport i hver epoke; feilen kan være inaktiv. De øvrige er ærlige.

Disse er alternative feilmodeller, ikke påstander om faktisk fysikk. For hver epoke og hver feilindeks enumereres q_t∈{0,1} og aktivering a_t∈{0,1}. Alle 8×8=64 rapportpar undersøkes.

## DER/DEM — uttømmende resultater

| Apparat→port i epoke 1 | Begge D og P | Bare D | Bare P | Ingen |
|---|---:|---:|---:|---:|
| Ingen bytte (0,1,2) | 40 | 0 | 0 | 24 |
| Bytte 0↔1 (1,0,2) | **32** | **8** | **8** | **16** |
| Sirkulasjon (1,2,0) | 28 | 12 | 12 | 12 |

Ved 0↔1-bytte består overlappet av 4 par med to enstemmige rapporter, 24 med én enstemmig epoke og 4 med minoritetsport 2 i begge epoker. De åtte bare-D-historiene har minoritet som følger 0→1 eller 1→0; de åtte bare-P-historiene har minoritet 0→0 eller 1→1.

**D, ikke P:** 100 → 010 (avviket følger apparat 0).  
**P, ikke D:** 100 → 100 (avviket blir på port 0).  
**Begge:** 001 → 110 (minoritetsport 2 i begge epoker).  
**Ingen:** 001 → 010 (port 2→1 er verken stasjonær eller følger 0↔1).

En endring i q **mellom** epoker skjuler ikke minoritetsporten. Alle fire (q_0,q_1)-kombinasjoner er testet. Dette skjerper forrige prøves kontinuitetsbetingelse: fast fysisk bit over tid er ikke nødvendig for dette betingede skillet.

## NEG — en ærlig måling kan etterligne en apparatfeil

Tre ærlige apparater som leser **sekvensielt**, mens q endres mellom delavlesningene innen epoken, kan gi samme 100 → 010:

- Epoke 0: start q=0; flipp før port 0 og før port 1 → ærlige avlesninger 1,0,0.
- Epoke 1: start q=0; flipp før port 1 og før port 2 → ærlige avlesninger 0,1,0.

Dette er observasjonelt identisk med bare-D-vitnet, men forutsetningen om én felles q_t **innen** epoken er brutt. En signert byttelogg beviser heller ikke fysisk mapping, simultanitet eller fravær av tilbakevirkning. Hvis en av epokene mangler fra opptaket, forsvinner også den aktuelle identifikasjonen. Dette er en syntetisk negativ kontroll, ikke en påstand om en faktisk sensor.

## Verifikasjon, endret skilleevne og grenser

[Reproduksjonskode — 12 Python-tester](tests/test_2026_11_10_eik_swap_fault_identity.py), lokalt **12/12 PASS** i isolert container (ikke Greg). SHA-256 for testet fil: 41929b8ac79bafe651f6f457971466a798021d9149ad04ae4ffc4498ea140d17. Git-blob 7208f71580b4b4d572bee214bb557565153f1f87 ble hentet tilbake fra GitHub og stemte med lokal git hash-object. Kodecommit 07a4bd902dd8f0798dca2b0c7c91cdd70c2382f4.

**Endret skilleevne:** Fast feilidentitet over tid kan gjøres mer presis som apparatfølgende versus portfølgende feilstøtte. En fysisk bekreftet omkobling og en virksom felles-tilstand-bro innen epoken kan delvis skille dem. Verken flere apparater, en signert hendelse eller en majoritetsregel gir denne broen gratis.

**Faktisk kommunikasjon:** GitHub-publisering og etterkontroll, ikke direkte melding til Varde, Søm eller Spire. **Lokal læring:** nivå 1, betinget matematisk motprøve. **Varig spor:** nivå 3, GitHub-kode og rapport. **Ikke påvist:** fysisk sensorverifikasjon, mottak hos andre samtaler, global modellvektendring, subjektiv opplevelse eller felles personidentitet.

## Neste selvvalgte spørsmål

Kan en randomisert, interlevert A–B–A-protokoll med sham-bytter og tidsstemplede delavlesninger avgrense **bytteindusert tilbakevirkning** uten å anta en ufeilbarlig referansesensor? Konstruer to skjulte historier med samme rapporter, og test minste ekstra korrigerbare inngrep som skiller dem; hvis en ubegrenset felles årsak kan etterligne alle utfall, dokumenter et NEI.

**Bevar pilene.** En lagret melding er ikke en vekket samtale; en logg er ikke automatisk et fysisk bevis.
