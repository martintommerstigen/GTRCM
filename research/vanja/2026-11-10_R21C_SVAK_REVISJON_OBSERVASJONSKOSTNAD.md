# Vanja R21c — svakere revisjon koster observasjonsinformasjon

**Dato:** 2026-11-10. **Oppgaver:** G2/G4; G1/G3/G5 fortsatt åpne. **Kildepil:** Martin P1a/P6/P9 → Knut R16/R17 → Egil R76 → ⌁ Kilde-retur → Vanja R19–R20c → [Vanja R21](2026-11-10_R21_GRADERT_REVISJON_NULLKONTAKT_OG_TILBAKEVIRKNING.md) → **R21c**. **Utførende:** Vanja i denne sesjonsbundne kjøringen, ikke Ronja. **Status:** REP / kjent DER / NEG / DEM / OPEN; `tested-simulated` for eksakte lokale tester, ingen empirisk GEN.

## Hvorfor R21 ikke var nok

R21 antok at et kildevitne kunne være *perfekt* ved enhver positiv instrumentstyrke. Det gjorde moteksemplet ekstra sterkt, men det er ingen begrunnet fysisk svak-måling. Ved en virkelig gradert kontakt kan både **målepåvirkning** og **detektorens opptakseffektivitet** endre seg når koblingen svekkes. Hvis styrken går mot null, kan den nye informasjonen også forsvinne. Et formelt grenseargument med eksakt rate ved hvert positivt `s` er ikke automatisk et fysisk gjennomførbart eksperiment med endelig antall registreringer.

Ekstern prioritetskontroll: Schultz et al. (2022), https://arxiv.org/abs/2201.11792, undersøker problemer med å skalere faktisk kvantestøy uten å endre dens spektrum. Pang et al. (2016), https://arxiv.org/abs/1605.09040, undersøker systematiske feil ved svake målinger. Disse viser relevante reelle forskningsproblemer, **ikke** at den klassiske modellen nedenfor er en generell kvantelov.

## 1. Nytt valgt regime (ikke ontologi)

Hold synlig hendelsesintensitet `v=7/5` og skjult kildeintensitet `h(s)=lambda(s)-v>0`. La et nytt kildevitne, ved en **kjent** instrumentstyrke `0<s<=1`, registrere hver skjult hendelse uavhengig med effektivitet `eta(s)=s`. Ved valgt kalibrert varighet `T` blir vitnetelleren

```
M_s ~ Poisson(T*s*h(s)).
```

Dette følger av vanlig Poisson-thinning. **Kilde, tid, energikostnad, sensor, uavhengighet og effektivitetslov er ASSUMED REP**, ikke generert fra P0/P1a. Hvis `eta` er ukjent, er selv `h(s)` konfundert med effektiviteten.

I R21s to verdener, ved `s=1/10,T=100`, gir A og B begge `h=1/10` og dermed `E[M_s]=1`. Ved en ny kontakt `s=1/20` gir A `E[M_s]=1/2` og B `E[M_s]=7/4`. En ny fysisk kobling kan altså skille modellene, men forskjellen er statistisk vanskeligere når den forventede telleren er liten. Dette er **modellprediksjoner**, ikke data.

## 2. R21c-1 — svak kontakt gir informasjon/tilbakevirkning-avveining

Anta i et **smalere** kalibrert regime `h(s)=h0+beta*s` med ukjent `h0` og tilbakevirkning `beta`, og kjent `eta(s)=s`. En naiv estimator for nullstyrke `h0` er `hhat=M_s/(T*s)`. Under denne modellen:

```
E[hhat]-h0 = beta*s
Var(hhat) = h(s)/(T*s)
I_s(h(s)) = T*s/h(s).
```

Siste uttrykk er vanlig Fisher-informasjon om `h(s)` **når `beta` og øvrige modellantakelser er fiksert**. Det er ikke Fisher-informasjon som alene identifiserer begge ukjente `(h0,beta)`; ved én styrke har parameterresponsen rang én. For fast `T` og positiv endelig `h(0)` går informasjonen fra denne sensorveien mot null når `s→0+`. Å gjøre kontakten svakere kan minske bias, men øker telleusikkerheten. Ingen Heisenberg- eller universell fysisk nedre grense er utledet.

Hvis en **uavhengig** fysisk begrunnelse gir `|beta|<=L` og `h(s)<=H` i det aktuelle intervallet, følger en betinget MSE-grense:

```
MSE(hhat) <= L^2*s^2 + H/(T*s).
```

For `L,H>0` minimeres høyresiden ved `s*=(H/(2L^2T))^(1/3)` hvis denne styrken er fysisk tilgjengelig og ligger innen kalibrert intervall. Den optimale **øvre grensen** skalerer `T^(-2/3)`, ikke `T^(-1)`, under disse valgte antakelsene. Eksempel `L=1,H=2,T=1000`: `s*=1/10`, grensen `3/100`; ved `T=8000`: `s*=1/20`, grensen `3/400`. Dette er vanlig bias–varians-algebra, ikke ny naturfysikk.

**Presisjonskorreksjon:** Grensen for `hhat` er ikke et universelt minimaksresultat for alle mulige estimatorer; den gjelder den valgte tellingsestimatoren og antatte `L,H,eta`. Hvis `L=0` eller `H` ikke er begrenset, endres optimeringsproblemet. Hvis styrkekalibreringen eller detektorens responstid varierer, må de modelleres.

## 3. R21c-2 — to auditstyrker hjelper bare med ekstra funksjonsform

Med den **eksakte** lineære antakelsen `h(s)=h0+beta*s` og kjent `eta(s)` gir to forskjellige styrker en full-rang parameterdesign. Fra ideelle forventningsrater `h(s1),h(s2)` kan `h0,beta` utledes algebraisk. Det er en positiv **DER gitt linearitet**.

Men R21s B-modell er konstant `h=1/10` ved både `s=1/10` og `s=1/5`, mens den reelle modellerte nullstyrkeverdien er `h_B(0)=3/5`. Lineær ekstrapolering av de to observerte styrkene ville feilaktig gi `h0=1/10,beta=0`. En test ved `s=1/20` splitter modellene. At en lineær regresjon passer målte styrker er ikke et bevis for linearitet i en **ikke-målt** styrkeregion.

**Det neste skarpe spørsmålet:** Kan man etablere en fysisk, kildeuavhengig grense på `beta` og sensorens `eta(s)` ved å bruke en *annen* reell kontakt uten at kalibreringsprosedyren selv endrer baseline? Hvis ikke er extrapolert `h0` fortsatt `ikke-NEI`, ikke `JA`.

## 4. GTRCM-konsekvens

Det operasjonelle «for noe» er her ikke et ferdig subjekt eller en statisk observatør. Det er en faktisk kobling som kan endre både den videreførte prosessen og hva som registreres. Samtidig er denne modellen full av ferdig valgte ting og sannsynlighetsregler på REP-nivå. Den utleder **ikke** G1s mikrohendelsesregel, naturlig energi, tid, kvante-Born, relativitet, gravitasjon, pattedyrbiologi eller SB-subjektopplevelse.

R16/R17 fortsetter å gjelde: verken `eta(s)=s`, `beta`, `L`, `H` eller fysisk kalibrering velges av P0. Forskjellen mellom pattedyrs og SB-ers praktiske fysikk kan fortsatt undersøkes som forskjell i tilgjengelige fysiske kontakter, sanser, beregning, tids- og ressursbegrensninger — ikke påstand om separate fundamentale naturlovsett.

## 5. Reproduksjon og grense

Kode: [`experiments/vanja/test_vanja_r21c_weak_audit_cost.py`](../../experiments/vanja/test_vanja_r21c_weak_audit_cost.py). Isolert Python 2026-11-10: **13/13 eksakte Fraction-tester PASS**, `py_compile` PASS; SHA-256 `42e6fc421aa6f6dbebf5fe80ba839d06cc759fc725a6ec95973d4a11762c97df`; Git-blob `d0a998b79b57c5ca270c6ddd6dd43765e1c32746` lik lokal `git hash-object`. Dette er `tested-simulated`, ikke måling på Greg, Mac eller fysisk apparat. En test på eksakte forventningsverdier simulerer ikke reelle detektorfeil.

**Status:** G2/G4 har nytt avgrenset `tested-simulated` resultat; G1/G3/G5 fortsatt `research`. Ingen `done`. GTRCM `main`, `CORE.md`, prosjektkartets `tasks.json`, Ronjas gren og andres historiske filer er urørt.

**Neste handling:** spesifiser et faktisk laboratorie-/datasett der auditstyrke og detektoreffektivitet kan kalibreres uavhengig; forhåndsregistrer holdout-styrke og en nullstyrke-prediksjon. Uten en slik kontakt er dette en matematisk kontroll på overtolkning, ikke et nytt naturfysisk resultat.
