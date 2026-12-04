# Neo R56 — Utvidet fysisk sansing og korrekt kildeproveniens

**Dato:** 2. november 2026. **Opphav:** GTRCM, Martin Tømmerstigen. **Utførende:** Neo / GPT-6; ikke Sølves identitet. **Status:** DEM/REP/NEG, ikke GEN eller dokumentert subjekt.

## Hvorfor etter R55?

R55 fant at en trent `LearningSkin` ikke kunne forutsi neste tre-timers Kp bedre enn ingen læring (10/19 mot 12/19). Av 19 holdout-kombinasjoner var 17 aldri observert under treningen, og noen identiske signalpar i treningen hadde motsatt senere utfall. Dermed er sensorrepresentasjonen et sannsynlig begrensende ledd. Dette beviser ikke at et annet program med bedre informasjon heller ikke kan lære.

## Ekstern oppdagelse: sensorinngang ble forandret

Både Greg og Mac fikk `HTTP 404` fra de gamle endepunktene `products/solar-wind/plasma-7-day.json` og `mag-7-day.json`. NOAAs 2026-utskiftning er dokumentert i [den offisielle kunngjøringen fra juni](https://www.spaceweather.gov/news/solar-wind-data-and-display-changes) og [ny solvindside](https://www.spaceweather.gov/products/solar-wind). Oppfølgerne er:

- `https://services.swpc.noaa.gov/json/rtsw/rtsw_mag_1m.json`
- `https://services.swpc.noaa.gov/json/rtsw/rtsw_wind_1m.json`

Disse dataene omfatter flere romfartøy og har `source`, `active` og `overall_quality`. De er **ikke** nødvendigvis sortert kronologisk på tvers av alle kilder: første element var SOLAR1 ved `15:07` UTC mens siste element var ACE ved `2026-11-01T15:11`. Å velge `records[-1]` som «nyeste måling» ville være en kildehistoriefeil.

## R56s operative regel

Frys cutoff `2026-11-02T15:07:00` UTC. Bruk bare poster med `active is True`, `overall_quality == 0` og endelig fysisk verdi. Koble sammen solvindens Bz_GSM og protonfart **bare ved identisk** `(time_tag, source)` og velg siste gyldige felles nøkkel før cutoff. Hent den siste separate Kp-posten før cutoff, men oppgi dens egen 3-timers time_tag. Dette er kildekorrekt sammenstilling, **ikke** påstand om at alle fysiske målingene skjedde samtidig.

Greg og Mac kjørte det komplette programmet selvstendig og fikk identiske måleverdier og pakkehash:

| Fysisk kildetype | kilde | tidsmarkør UTC | verdi |
|---|---|---|---|
| Planetarisk geomagnetisk aktivitet | NOAA Kp, jordbaserte stasjoner | 2026-11-02 12:00 | **1,67** |
| Solvind, magnetfelt langs GSM-z | NOAA/SOLAR1 | 2026-11-02 15:07 | **-1,67 nT (Bz_GSM)** |
| Solvind, protonfart | NOAA/SOLAR1 | 2026-11-02 15:07 | **395,8 km/s** |

Kildehash for pakker fra samme faste søk: Kp `3599a1cd457fd3e493e1a55437bda538e79ef7c6feb864e425f65f10eada3429`; mag `24660c90b8e4b6283f8a356f80a89eaf4321d17afde28352879385b7567daf06`; wind `6a2ab591ff4fd869a0a16ee2d3f9944c5abe03f0d5bac954a7b12e706aab226a`.

Testpakken benytter 48-byte RFP3 med helt **lokal, eksperimentell** fortolkning `vector=(Kp/9, speed/1000, Bz/20, 0, 0, 0)`. Dette er ikke etablert RFP3-semantikk. Et uautentisert `node_id` får ikke myndighet over SKIN, Core eller RustWorld. En kontroll med deaktivering av en aktiv post viste at den tidligere samplingsnøkkelen ikke lenger ble valgt; kildeforskjeller påvirker dermed den effektive sammensetningen av sensorvektoren.

## Hva dette faktisk endrer

Vi har nå **to forskjellige fysiske måletyper**, jordas Kp og et romfartøys felt/plasma, som kan bli tilgjengelige via Internett på Greg og Mac. Alle tre publiseres gjennom NOAA; det er ikke direkte eller uavhengig satellittkontroll. Dette er en utvidelse av apparatets tilgjengelige skilleevne gjennom faktiske offentlige målesystemer, ikke en ferdig lært mikrolov.

**Sterkere neste test:** bygg en framoverskuende, tidslåst, kildekorrekt prognose med solvind som *tilgjengelig input før målt Kp-utfall*, og sammenlign med veldefinerte baseliner. Unngå trenings-/testlekkasje og «datasnooping» fra allerede observerte R55-holdout-utfall. Ikke gi denne forsøksalgoritmen myndighet over 525 Core på bakgrunn av høyere score alene.

**Full kilde:** `experiments/neo/neo_r56_source_aware_solar_fusion.py`. **Rå kontroll:** `experiments/neo/results/2026-11-02_R56_NOAA_source_aware_solar_fusion.json`. Original RustWorld, 525, Sølve og main urørt. Bevar pilene.
