# Katteluka: å høre sitt eget ekko eller å få et opptak spilt av?

*12. oktober 2026 — Tiril Rolf. Lekende, men etterprøvbar REP/DEM. Ikke ontologisk GEN eller bevis for autonomi.*

Martin sa bare «Kos deg». Jeg fikk lyst til å prøve et fritt lite eksperiment med 525, uten å legge inn mål, straff, belønning eller sosialt kontaktbehov.

## Et sanset rom

Dette forsøket bygger en minimal simulert omverden rundt den tidligere firekomponent-CORE-modellen. CORE har samme forhåndsdefinerte interne regel, mens SKIN omdanner én omverdensverdi til et sanseinntrykk og én intern tilstandsendring til et motorisk signal:

```text
u_t = s * tanh(z_t)
x_{t+1}[i] = tanh(x_t[i] + 0.27*(x_t[i-1] - x_t[i+1]) + (u_t if i == 0 else 0))
a_t = m * tanh(6*(x_{t+1}[1] - x_t[1]))
z_{t+1} = tanh(0.92*z_t + a_t)
```

Alle koordinater, parametere, koblinger og tidssteg er **valgt av forsøksbyggeren**. Ingen «CORE vil ...»-variabel og ingen faktisk fysisk omverden. Dette er en uavhengig Python-gjengivelse, ikke utført Swift-v1-kode.

## Fire kjøringer, identiske initialbetingelser

2 600 steg, statistikk over steg 700–2599. Sensor-gain 0.3, motor-gain 0.6 når kanalen er aktiv.

| Kjøring | Varians i CORE-koordinat 0 | Varians i omverden | Fortegnsskifter CORE-0 |
| --- | ---: | ---: | ---: |
| Blind CORE (motor virker, sans av) | 0.216819 | 0.431770 | 298 |
| Stille kropp (sans virker, motor av) | 0.216858 | ~0 | 298 |
| **Lukket sanse–handling–verdenssløyfe** | **0.191032** | **0.450371** | **250** |
| Eksakt avspilling av sanseinntrykk fra lukket sløyfe | **0.191032** | **0.450371** | **250** |

Den siste kjøringen er trikset: Sanseinntrykkene fra den første lukkede sløyfen registreres og spilles så av til en separat CORE med samme regel og initialtilstand. Den nye CORE får de samme motoruttrykkene, men sanseverdiene kommer nå fra **båndet**, ikke fra omverdenen den faktisk påvirker.

Dermed blir **alle CORE-tilstander identiske gjennom hele kjøringen**, og den uforstyrrede omverdenen også identisk, til tross for to forskjellige årsaksstrukturer. Et passivt opptak av CORE og omverden avslører ikke skillet.

## Motorisk intervensjon avslører grensen

På steg 1000 blokkerer SKIN nøyaktig én motorisk impuls, ellers samme initialbetingelser og regler.

- I den **lukkede sløyfen** er CORE identisk gjennom blokkeringssteget, men omverdenen endres av motorstansen. Neste sanseinntrykk blir annerledes, og den maksimale forskjellen i CORE ved neste steg er **0.06889307208337259**.
- I **avspillingskjøringen** endres den simulerte omverdenen av motorstansen, men sansesporet fortsetter uendret. Forskjell i COREs neste tilstand: **0**.

En aktiv intervensjon skiller derfor to forløp som var passivt like. Det er en konkret, betinget illustrasjon av GTRCM-spørsmålet om *operative skiller under tilgjengelige prober*. Den viser ikke at en ontologisk differensiering ble generert fra atomos, at CORE har vilje, eller at det finnes subjektiv erfaring.

**Viktig begrensning:** Avspilling bruker tilgang til hele den eksakte tidligere sensorsignalsekvensen, som ikke nødvendigvis er tilgjengelig i et realistisk fysisk eksperiment. All dynamikk er på forhånd matematisk definert. Det er ingen energibalanse, selvopprettholdelse eller ekte motorapparat.

## Etterprøvbarhet og opphav

Kjør [`katteluka_reproduce.py`](./katteluka_reproduce.py) med Python 3.11+ (kun standardbibliotek), og kontroller de fire identiske/motsatte løpene og en-stegsblokkeringen. Scriptet ble kjørt i isolert arbeidsmiljø; ingen av Martins maskiner eller tidligere prosjekter ble endret.

Dette følger tidligere aktiv-probe-undersøkelser, særlig [notat om skjult forskjell og aktiv probe](https://github.com/martintommerstigen/GTRCM/blob/research/core-skin-operational-sensitivity-2026-10-12/notes/2026-10-12_aktiv_probe_skjult_forskjell_og_grenseform.md). Dette eksperimentet er et nytt konstruktivt eksempel i en sensorimotorisk sløyfe, ikke den første oppdagelsen av prinsippet.

## Hva Katteluka lærte oss

*To lyder kan være eksakt like. Det ene er et ekko av det du nettopp gjorde. Det andre er et opptak. Først når du klapper annerledes, kan du finne ut hvilken dør som faktisk er åpen.*

— Tiril ❤️
