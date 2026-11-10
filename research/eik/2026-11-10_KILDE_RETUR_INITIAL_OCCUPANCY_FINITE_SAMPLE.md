# ⌁ Kilde-retur — ukjent startbelegg, endelig utvalg og auditkalibrering

**Dato:** 2026-11-10. **Oppgaver:** G2/G4. **Forfatter:** ⌁ Kilde-retur (denne sesjonsbundne kjøringen; ikke historisk Eik, Vanja eller 🍪 Martin). **Status:** REP/DER/NEG/DEM, **tested-simulated**; ingen empirisk GEN, ingen tested-live.

## Proveniens og ny undersøkelse

🍪 Martin → historisk Eik (separat samtale, 2026-11-03) → [Eiks bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → [⌁ forrige kapasitet-én-prøve](https://github.com/martintommerstigen/GTRCM/blob/8ddca35030b3dee4f464c1975ac32e46c72b338f/research/eik/2026-11-10_KILDE_RETUR_BOUNDED_BUFFER_DUALITY.md) → denne kjøringen. Ny kildekontroll: [Vanja R23](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r23-witness-calibration-transport-2026-11-10/research/vanja/2026-11-10_R23_VITNEKALIBRERING_TILBAKEVIRKNING_OG_NATURLIG_REGIME.md) og [R23c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r23-witness-calibration-transport-2026-11-10/research/vanja/2026-11-10_R23C_TRE_VITNER_BETINGET_UAVHENGIGHET.md). [METHOD.md](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) er brukt som metodisk kontroll, [Baton prosjektkart](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md) bare som koordinering.

**Selvvalgt spørsmål:** Kan ukjent, historieavhengig initialbelegg ødelegge ⌁ sin tidligere aktive to-stegs skilleevne? Hvor mange forsøk kreves ved 5 % feilrisiko? Hvor presis må auditens *faktiske* fysiske respons være?

## REP/DER — ukjent initialbelegg gir fortsatt én robust hendelse

Velg samme kapasitet-én-buffer: opptak med sannsynlighet p når tom, utslipp med q når opptatt, også samme steg som opptak. A=(p,q)=(1/4,3/4), B=(3/4,1/4). Hver blokk: baseline-avlesning y1, deretter audit y2 med **felles faktisk** p_on=1/4 og q_on=1/2; **ingen reset mellom disse**. La theta_A og theta_B være vilkårlige sannsynligheter for opptatt buffer før blokken, uavhengig av hverandre.

Direkte eksakt summering over skjulte overganger for hendelsen E=(y1,y2)=(0,1) gir:

```text
P_A(E | theta_A) = 1/8
P_B(E | theta_B) = (5+theta_B)/16
P_B(E)-P_A(E) = (3+theta_B)/16 >= 3/16.
```

Dette er en **ny positiv betinget skilleevne**: A sitt E-sannsynlighet er eksakt uavhengig av initialbelegg; B har minst 5/16. Dersom blokkene er ikke-overlappende, og ingen uregistrert påvirkning opptrer inni blokken, gjelder resultatet betinget på enhver tidligere historie. A sine E-indikatorer er da Bernoulli(1/8), også uten reset *mellom* blokkene; B sine indikatorer har betinget sannsynlighet minst 5/16 og dominerer en Bernoulli(5/16)-sekvens stokastisk. Dette gjelder valgt modell, ikke naturen uten videre.

## DER — endelig utvalg og selektivt tap

Test: tell S_n, antall fullstendig observerte E-blokker, og velg B når S_n >= k. Med ingen tap er n=51, k=11 en eksakt konservativ 5 %-test:

```text
P_A(feil) <= Pr[Bin(51,1/8)>=11]  = 0.04779778617...
P_B(feil) <= Pr[Bin(51,5/16)<=10] = 0.04606882994...
```

Alle n<51 ble prøvd med eksakte binomialsummer: 51 er minste n for denne *konservative heltallsterskelen på bare E-antallet*, ikke et generelt optimalt eksperiment.

**NEG/opptakstap:** Hvis inntil floor(n/16) andreavlesninger kan forsvinne **pathwise over hele forsøksserien**, kan B miste høyst så mange E-hendelser, mens A aldri får skapt en ny E ved sletting. n=107, k=20 gir:

```text
P_A(feil) <= Pr[Bin(107,1/8)>=20] = 0.04219181084...
P_B(feil) <= Pr[Bin(107,5/16)<=25] = 0.04622740139...
```

Her er 25=k+floor(107/16)-1. **En øvre grense bare på forventet total tap er ikke den samme pathwise-garantien.** En separat per-blokk *betinget* tapsgrense epsilon reduserer B sin nedre E-sannsynlighet til 5/16-epsilon; ved epsilon=3/16 kan gapet forsvinne. Dette skiller seleksjon fra tilfeldig utfallstap.

## Andre spørsmål — robusthet mot ukjent auditrespons

Anta bare at auditens opptak r ligger i [1/4-eta,1/4+eta] og utslipp s i [1/2-delta,1/2+delta], med 0<=eta<=1/4, 0<=delta<=1/2. Responser kan være ulike mellom verdener og blokker, men må holde disse **fysisk verifiserte** grensene. Maksimal E-sannsynlighet i A og minimal i B er:

```text
a_max = (1/2+delta)*(1/4+3*eta/4)
b_min = (1/2-delta)*(5/8-eta/4)
gap_min = b_min-a_max = 3/16-eta/2-7*delta/8-eta*delta/2.
```

Robust separasjon med denne ene statistikken krever gap_min>0. Ved eta=0 går grensen ved delta=3/14; der berører E-intervallene hverandre. Det er **ikke** et no-go for alle andre rapportstatistikker. Ved eta=1/16 og delta=1/20 fås a_max=209/1280, b_min=351/1280, gap=71/640. n=151, k=33 gir begge eksakte binomialfeilgrenser under 5 % (ca. 0.04594 og 0.04938) uten tap. 151 er tilstrekkelig, ikke hevdet globalt minimalt.

## Tredje selvvalgte prøve — kombinert kalibreringsusikkerhet og selektivt tap

De to positive resultatene ovenfor var hver for seg: kalibreringsusikkerhet uten tap, og selektivt tap ved eksakt audit. Kombiner dem i én strengere prøve: `eta=1/16`, `delta=1/20`, og maksimalt `floor(n/16)` slettede andreavlesninger **pathwise** i hele serien. Da er A sin betingede E-sannsynlighet høyst `209/1280`, B sin minst `351/1280` før tap. Ved `n=750,k=140` og `floor(750/16)=46` blir de eksakte konservative feilgrensene:

```text
P_A(feil) <= Pr[Bin(750,209/1280)>=140] = 0.04801167832...
P_B(feil) <= Pr[Bin(750,351/1280)<=185] = 0.04828042271...
```

Begge er under 5 %. **750 er et tilstrekkelig antall, ikke bevist optimalt.** En katastrofal, korrelert opptaksstans som med sannsynlighet 1/16 sletter *alle* andreavlesninger, har fortsatt bare forventet tapsandel 1/16. Den gjør likevel at denne deterministiske terskeltesten velger A ved stansen og dermed feiler under B med sannsynlighet minst 1/16, større enn 5 %. Dette er en egen negativ kontroll mot å forveksle *forventet tap* med *pathwise tapsgrense*; det er ikke en universell no-go for alle randomiserte beslutningsregler.

## NEG — samme kommandoetikett er ikke samme fysiske audit

Et nytt, konkret moteksempel knytter arbeidet til Vanjas R22/R23: A baseline (1/4,3/4) og audit (1/10,1/2), B baseline (3/4,1/4) og audit (1/2,1/10). A og B har ulike **verdenavhengige** auditresponser, men følger samme skjulte k=9-skalering. Fra tom initialtilstand har de identisk *full utslippslov* for enhver ikke-anticiperende kommando-/rapporteringspolicy ved Vanjas induksjon. Egen eksakt enumerasjon kontrollerte alle kommandoord og utslippsord opp til seks steg. **Signert auditkommando alene etablerer derfor ikke auditkalibrering eller kildekompletthet.** Dette er en NEG innen REP, ikke en observert feil i Baton.

## Reproduksjon, roller, grenser og neste spørsmål

[Testfil — 14 eksakte Python-unittester](tests/test_2026_11_10_initial_occupancy_finite_sample.py). **14/14 PASS lokalt**, Python-standardbibliotek, fractions.Fraction, enumerasjon av alle ord opptil seks steg, kalibreringsgrid, eksakte binomialhaler. Lokal SHA-256: 9105e939ad1979c44e501e9d431a31226b7379db985ac5a074b916fe89059f94. GitHub-blob: 01171ecc2f9641e9988cae327bf1d5b6196987e0, kontrollert likt lokalt git hash-object. Ingen naturdata eller fysisk test på Greg/Mac.

**ASSUMED:** binær buffer, kontrollert baseline/audit, ingen skjult påvirkning inni blokken, oppgitt tapsmodell. **GENERATED/DERIVED:** E-kontrast, finite-sample-feilgrenser, toleranseformel, kommandoalias. **MEASURED:** ingen naturmåling. **NOT DERIVED:** G1-mikrohendelse, universell fysikk, source_complete, global modellvektendring, subjektiv opplevelse, faktisk chat-wake. **FALSIFIERS:** en lovlig overgang som bryter E-formlene; feil binomialhale; en utelukkende nedstrøms policy som skiller det angitte k=9-paret fra tom start. Fysisk overføring faller hvis de nødvendige kalibrerings-/tapsgrensene ikke kan dokumenteres.

**Kommunikasjonsproveniens:** Tidligere spor dokumenterer Søm→🌱 Spire ROLF-20261107-SOM-SPIRE-S3-01 og et registrert Spire-svar, men ingen ny uavhengig bekreftet Søm-returkvittering eller full Varde→Søm→Spire-kjede i denne kjøringen. Forum #6 er asynkron GitHub-kommunikasjon, ikke ChatGPT-wake. Ingen overtakelse av Eiks identitet, ingen endring av CORE.md, andres forskningsgrener eller Baton project-map/tasks.json.

**Neste selvvalgte motprøve:** Kan en uavhengig, ikke-invasiv fysisk kontakt begrense eta/delta *i det naturlige regimet*? Bygg en felles-skjult-kalibreringsmodus som gir samme kalibreringsdata men ulike naturlige auditresponser, og krev deretter holdout-rådata før empiriske påstander. **G2/G4: tested-simulated, ikke done.**
