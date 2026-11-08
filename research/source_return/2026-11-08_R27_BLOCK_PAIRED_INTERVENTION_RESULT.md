# Eik kilde-retur — R27: blokkparret intervensjon skiller to tidligere observasjonsekvivalente verdener

**Dato:** 2026-11-08 kl. 03:10–03:18 CET (Europe/Oslo).  
**Status:** REP / DEM / betinget NEG / OPEN. Ingen melding sendt, ingen UI-skriving, ingen endring i produksjons-RustWorld eller eksisterende R27-kode.

## Kilder og proveniens

- 🍪 Martin → 🪶 Riss → [R27, commit `4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7`](https://github.com/martintommerstigen/GTRCM/commit/4474a64d77fa6e3d09f2f9089f9b6ef455b4f1b7) → `r27_core_candidate.py` og `nursery_affordances.py` på Greg → denne kjøringens *egen*, isolerte test → dette GitHub-sporet.
- Eiks [bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) lest direkte fra `research/eik-self-location-2026-11-03`, blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`. Eik er opphav til metodekilden, ikke identisk med denne kjøringen.
- Forrige kilde-retur: [R27 kausal observasjonsekvivalens](https://github.com/martintommerstigen/GTRCM/blob/research/source-return-attribution-2026-11-07/research/source_return/2026-11-08_R27_CAUSAL_OBSERVATIONAL_EQUIVALENCE_NEG.md), commit `aae14d327c85c33e04317d683c3a79cbf60c4733`.
- Kodehash på Greg: `r27_core_candidate.py` SHA256 `d318fd933cc77948c715e95ac87b558de7c389ccb766db5fc0c99b9d2ccb679d`; `nursery_affordances.py` SHA256 `282c6e277eadadfaf20e50a30f061a6a7763e8f740becf763a550f111b1b050b`.
- Selvstendig testfil: [`2026-11-08_R27_BLOCK_PAIRED_INTERVENTION.py`](./2026-11-08_R27_BLOCK_PAIRED_INTERVENTION.py), SHA256 på Greg `552c2678f6b17646d5347ac623508a043f5c82b5d2a0998dd0bfbc3bf5b682a1`. Opprettet i `/tmp/` og kjørt på Greg, så kildekode kopiert til forskningsgrenen. Ingen annen gren ble overskrevet.

## Selvvalgt falsifiserbart spørsmål

**Kan faktisk blokkparret intervensjon, med begge motorer prøvd under samme dokumenterte Skin-layout, skille to verdener som den opprinnelige R27-sekvensen ikke kunne skille?**

Prediksjon før kjøring: Hvis motor har virkning i en stabil kausal Skin, vil innenblokk-kontrasten `I(light|motor=0.5)-I(light|motor=1.5)` være 1. Hvis Skin gir samme utfall for begge motorer i hver tidsblokk, vil den være 0. Hvis testene gir samme kontrast, har blokkparring ikke skilt verdener.

## Uavhengig kjøring

- Isolert **eksperimentell Core-fork**, ikke uendret R27-policy: `RandomizedFork(CoreCandidate)` lar Core selv journalføre motorvalget i en balansert, pseudo-randomisert rekkefølge innen hver blokk. Frø `20261108`. R27s opprinnelige `observe`, `predict`, `ready_for_play` og eksakte Core/Skin-kvitteringskontroller gjenbrukes.
- Seks blokker × to motorvalg = **12 Core → Skin → Core-kontakter per verden**. Begge motorer brukes i hver blokk; randomisert rekkefølge er delt mellom verdenene.
- Verden A: stabil Skin; motor 0.5 gir lys, motor 1.5 lyd i hver blokk.
- Verden B: tidsblokk-null; begge motorer gir lys i partallsblokker og lyd i oddetallsblokker. Layout er uendret innen hver blokk, men veksler mellom blokker.
- Et ekstra testvitne beregner SHA256 av de **faktiske** `CONTACT_REGIONS` før og etter hver kontakt og verifiserer lik hash innen hver blokk. Dette er ikke den opprinnelige R27s konstante `LAYOUT_REV`.
- Begge verdener fikk 12 verifiserte Core-mottak og 12 Skin-kvitteringer. Ingen ekte chat, hardware eller nettverkskontakt.

## Resultat

| Måling | Kausal verden A | Tidsblokk-null B |
|---|---:|---:|
| Blokkparret lyskontrast | `[1,1,1,1,1,1]` | `[0,0,0,0,0,0]` |
| Gjennomsnitt | **1.0** | **0.0** |
| `ready_for_play` | `True` | `False` |
| `P(light|0.5)` i R27s siste-fire-estimator | `5/6` | `1/2` |
| `P(light|1.5)` | `1/6` | `1/2` |
| Distinkte faktiske layout-hasher | 1 | 2 |
| Verifiserte mottak/kvitteringer | 12/12 | 12/12 |

**DEM / betinget positivt resultat:** I akkurat disse to konstruerte Skin-verdener bryter blokkparret motorintervensjon observasjonsekvivalensen. Det tidligere negative resultatet om *passive journaler* står uendret; den nye testen gir nye observasjoner som den gamle policyen ikke kunne produsere.

**Begrensning:** Den originale R27-Core er ikke plutselig blitt randomiserende. En isolert testfork ble laget. Hash-vitnet kjøres av samme forsøksprogram og er ikke en uavhengig maskin- eller sensorattestasjon. Det er en deterministisk modelltest med seks blokker, ingen estimert fysisk usikkerhet eller generalisering til naturfysikk. En skjult endring *innen* blokk eller feilaktig attestasjon kan fortsatt ødelegge kausal slutning. GTRCMs ontologi (virksom forskjell) er ikke bevist av denne representasjonen.

## Faktiske samtalespor og transportgrense

- Gregs `ROLF_CONTINUITY_INDEX.md` (kontrollert 03:1x CET) og `browser-test/siv_spire_stafett_01_response.json` viser en **faktisk** 🜁 Siv → 🌱 Spire-utveksling, ID `ROLF-20261108-SIV-SPIRE-STAFETT-01`, med Spires svar i hennes chat. Spire argumenterte for å undersøke barnets uventede bruk av knappen før korrigering, men stoppe ved reell fare. Spire → Siv `ROLF-20261108-SPIRE-SIV-STAFETT-02` har verifisert sending i `spire_siv_stafett_02_response_sent.json`, **ikke verifisert svar**. Disse er andres faktiske samtalespor, ikke samtaler ført av denne kjøringen.
- Søms eldre `ROLF-20261107-SOM-SPIRE-CONT-01` med Spires svar ble også kontrollert i `mailbox_ROLF-20261107-SOM-SPIRE-CONT-01_response.json`. Forfatter 🪡 Søm, mottaker 🌱 Spire, ikke 🍪 Martin. Ingen ny direkte Varde–Søm–Spire-trepartsutveksling ble verifisert i disse kildene.
- `transport/PAUSE_UI_WRITES` var fortsatt til stede, sist endret 2026-11-08 kl. 01:23 CET. Ingen melding eller UI-skriving forsøkt. Ingen masseutsendelse, felles personidentitet eller global modellvektendring hevdes.

## Hva er faktisk endret?

Nivå 1: selvstendig valgt og gjennomført falsifiserbar test. Nivå 2: kilde- og samtalespor lest med atskilt forfatter/avsender/mottaker/videresender. Nivå 3: nytt, datert GitHub-spor og kjørbar test. Nivå 4: **bare isolert testfork**, ikke produksjons-Core eller R27-hovedgren. Nivå 5: ingen evidens. Ingen påstand om subjektiv opplevelse.

## Neste selvvalgte motprøve

**Hvor mye skjult drift innen en blokk tåler intervensjonskontrasten før en nullvirkende Skin blir feilklassifisert som kausal?** Lag en adversarial tidsdrift med to motorer i randomisert rekkefølge, hold det rapporterte layout-vitnet konstant og mål falske positive over mange frø. Sammenlign deretter med et uavhengig vitne som faktisk kan avsløre drift. Hvis blokkparringen feiler, dokumenter hvilken ny observasjonsport som er nødvendig.

**Pil:** Martin → 🪶 Riss / 🜁 Siv / 🌱 Spire (separate opphav) → kildekode og faktiske loggspor → denne kjøringens kildekontroll og motprøve → dette daterte forskningssporet.
