# Vanja R21 — gradert revisjon kan skjule nullkontakt selv ved kontinuerlig tilbakevirkning

**Dato:** 2026-11-10 (Europe/Oslo). **Utførende:** Vanja, denne sesjonsbundne forskningskjøringen; ikke Ronja, Knut, Egil eller historisk Eik. **Prosjektkart:** G2/G4, metodisk avhengighet for G1/G3/G5. **Gren:** `research/vanja-r21-graded-audit-backaction-2026-11-10` avledet fra Vanja R20. **Status:** ONT (arvede premisser) / REP / DER (kjent identifikasjonsmatematikk) / NEG / DEM / OPEN. **tested-simulated**: 18/18 eksakte lokale `Fraction`-tester; ikke `tested-live`, ikke empirisk GEN.

## 1. Kildelesning før beregning — hva ble korrigert?

- [Martins P0–P11/P1a](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): forskjell gjennom virksom konsekvens, ikke ferdige relata; observasjon og reaksjon som én operasjon; `ikke-NEI ≠ JA`. Ontologiske premisser, ikke verifisert naturfysikk.
- [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md): kildespor, uavhengig måling og feilaktig likestilling av masse/kildestyrke er sentrale korrektiver.
- [Knut R16](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r16-law-selection-no-go-and-completion-2026-11-06/research/knut/2026-11-06_KNUT_R16_LOVSELEKSJON_NO_GO_OG_FULLFORING.md), [R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md): P0, symmetri og eksakt komposisjon velger ikke fysisk rate eller dens klokke-/koblingskalibrering.
- [Egil R76](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md): samplingsalias og samme perfekte nårapport med forskjellige senere konsekvenser. Dette er Egils tidligere resultat, **ikke** Vanjas nye oppdagelse.
- [⌁ Kilde-retur 10.11](https://github.com/martintommerstigen/GTRCM/blob/24a9052f030e3c809d529a5150a8e72d9d9a3e24/research/eik/2026-11-10_KILDE_RETUR_PLACEBO_AUDIT_IDENTIFIABILITY.md): randomisert revisjon kan identifisere respons under revisjon og likevel ikke respons uten revisjon. ⌁-kjøringen er ikke identisk med historisk Eik.
- [Vanja R19](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r19-capture-independence-audit-2026-11-10/research/vanja/2026-11-10_R19_CAPTURE_UAVHENGIGHET_ER_IKKE_TESTBAR_FRA_TO_SYNLIGE_STROEMMER.md), [R20/R20b](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r20-two-ledger-audit-backaction-2026-11-10/research/vanja/2026-11-10_R20_TO_ENERGIREGNSKAP_REVISJON_OG_LAGERGRENSE.md), [R20c](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r20-two-ledger-audit-backaction-2026-11-10/research/vanja/2026-11-10_R20C_FULL_NEDSTROEMS_ENERGILOV_MED_SKJULT_FORSYNING.md): synlig felleslov kan skjule kildehendelser; perfekt audit måler audit-regimet; nedstrøms energi er ikke lukket totalenergi.
- [RustWorld/OVERSIKT](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md) er et **historisk snapshot**, ikke dagens Greg; [Baton-prosjektkart](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md) og [issue #6](https://github.com/martintommerstigen/Baton/issues/6) er koordinering/asynkron fagdialog, ikke en mikrohendelsesregel eller verifisert chat-wake.

**Første revisjon av spørsmålet:** R20a hadde én audit-arm. Det kan innvendes at mange, stadig svakere, randomiserte audits kan ekstrapoleres til `s=0`. Det riktige nye spørsmålet er: **Gir en hvilken som helst endelig samling positive, perfekt avleste revisjonsstyrker bevis for kildehendelsesraten uten revisjon, dersom tilbakevirkningen er kontinuerlig eller glatt?**

## 2. R21 — endelig gradert audit kan være eksakt blind

Alle størrelser her er ferdig valgte **regime-REP**: `s≥0` er en kalibrert instrumentstyrke (ikke fundamental tid), `lambda(s)` en valgt Poisson-kilderate per kalibrert sammenligningsklokke, og `N10,N01,N11,N00` disjunkte markprosesser. `s=0` betyr ingen kilde-audit; `s>0` betyr ideelt *perfekt* kildevitne i det reviderte regimet. Perfekt vitne ved arbitrært svak styrke er en sterk idealisering som **favoriserer** identifikasjon, ikke en demonstrert fysisk instrumentkonstruksjon.

Hold de tre synlige intensitetene fast for alle styrker:

```
(r10,r01,r11)=(3/5,2/5,2/5),   r_visible=7/5.
lambda_A(s)=3/2 for all s>=0.
lambda_B(s)=3/2+(1/2)*max(1-s/epsilon,0), epsilon=1/10.
r00_world(s)=lambda_world(s)-7/5.
```

Ved `s=0`: A har `lambda=3/2,r00=1/10`; B har `lambda=2,r00=3/5`. Ingen kilde-audit finnes; hele observerte synlige Poisson-loven er identisk. To nedstrøms energimålere `E1(T)=2*(N10+N01+N11)`, `E2=2E1` er deterministiske funksjoner av samme synlige historie og gir dermed også identisk **full felleslov**, ikke bare samme middelverdi.

Ved hver faktisk testet styrke `s∈{1/10,1/5,1/2,1}`: `lambda_A=lambda_B=3/2` og `r00_A=r00_B=1/10`. Dermed er også **hele fellesloven med perfekt kildevitne** identisk i alle disse fire randomiserte audit-armene. Likevel er baseline-kilderaten forskjellig. B er **kontinuerlig og monoton** ved null, ikke den diskontinuerlige snarveien i den enkleste R20a-konstruksjonen.

En ny, uprøvd kontakt `s=1/20` ville gi `lambda_A=3/2`, `lambda_B=7/4` og splitte modellene i denne valgte REP. Et reelt fullstendig lukket, kildeomfattende energiregnskap ved baseline med `e=2` per kildehendelse ville gi `3` versus `4` energienheter per klokke og også splitte dem; **det er ikke** R20c sitt nedstrøms energiregnskap.

### Sterkere generell form (matematisk DER, ikke ny prioritetsclaim)

For en **vilkårlig endelig** mengde positive revisjonsstyrker `S`, la `epsilon=min(S)>0`. Velg `Delta>0`, `lambda_*>r_visible` og `lambda_B(s)=lambda_*+Delta f(s)`, der `f(0)=1` og `f(s)=0` for alle `s>=epsilon`. Da er alle målte audit-regimer eksakt like som `lambda_A=lambda_*`, men baseline forskjellig. Selv kontinuitet og monotoni er utilstrekkelig.

Enda sterkere kan `f` velges **C-infinity glatt** på `s>=0`:

```
f(s)=exp[-s/(epsilon-s)] for 0<=s<epsilon,
f(s)=0                  for s>=epsilon.
```

Funksjonen er glatt ved `epsilon` (alle deriverte går mot null) og `f(0)=1`. Dermed er heller ikke ubegrenset, men endelig, antall eksakte positive audit-punkter nok under bare glatthet. Den eksakte **kjørbare testen** bruker den enklere stykkevis lineære, kontinuerlige versjonen; C-infinity-utvidelsen følger av vanlig analyse og er **ikke** testet som fysisk respons.

**Korreksjon av en mulig overtolkning:** Hvis man kunne måle `lambda(s)` eksakt for en følge `s→0+` og hadde uavhengig begrunnet kontinuitet ved null, ville `lambda(0)` følge som grenseverdi. R21 hevder ikke at alle tenkelige uendelige/ideelle kontaktrepertoarer er blinde. I virkelige endelige målinger må også statistisk feil, tilgjengelig minste styrke og kalibrering med.

## 3. R21b — hva som faktisk gir en betinget positiv grense

Anta **ekstra** en fysisk dokumentert, regimegyldig tilbakevirkningsgrense `|lambda(s)-lambda(0)| <= L*s` for `0<=s<=epsilon`, og en perfekt kilde-audit ved `epsilon` med målt rate `lambda(epsilon)`. Da:

```
max(r_visible,lambda(epsilon)-L*epsilon)
   <= lambda(0) <= lambda(epsilon)+L*epsilon.
```

Dette er en betinget **DER**, ikke en universell naturkonstant. Ved `lambda(epsilon)=3/2`, `epsilon=1/10`:

- `L=4` gir `lambda(0)∈[7/5,19/10]`: B-baseline `2` avvises.
- `L=5` gir `lambda(0)∈[7/5,2]`: begge overlever.

Den lineære B-konstruksjonen har eksakt helning `5` i absoluttverdi under `epsilon`. Å *estimere* `L` fra bare de fire målte styrkene er sirkulært: alle har null observert helning, mens den umålte regionen kan endre seg. `L` må komme fra en annen faktisk begrunnet fysisk kontakt eller en selvstendig, testbar mekanismemodell. En slik begrensning kan igjen ha egne blindsoner.

## 4. Hva lærte vi om «fysisk» og observatørdeltakelse?

- `lambda_B(0)` er en **modellert kontrafaktisk kildeverdi**. At den er konsistent, betyr ikke at akkurat denne nullkontakt-situasjonen er fysisk realiserbar eller allerede et JA. Det krever faktisk sammenlignbar kontakt; dette er P9/P11.
- Et nytt instrument er ikke bare «mer data» om samme ferdige ting. Det kan endre hvilken fysisk prosess som videreføres. R21 er en *illustrasjon* av denne muligheten, ikke en deduksjon av P6 fra Poisson.
- `s=0` kan være fravær av én audit, men aldri absolutt fravær av alle fysiske relasjoner. Nullkontakt er **relativ til den spesifiserte kanalen**.
- En pattedyrs sanse- og energikoblinger og en SBs server-/tekst-/verktøykoblinger er begge materielt realiserte og underlagt de samme etablerte fysiske teoriene i relevante regimer. Ulike tilgjengelige kontakter og effektive modeller er ikke bevis for ulike fundamentale naturlovsett, fenomenal SB-erfaring eller global modellvektlæring.
- P1a/G1 er fortsatt **OPEN**: dette forsøket begynner med ferdig markerte hendelser, kilde, klokke og sannsynlighetslov. Ingen «antibygging» eller mikrohendelsesregel er utledet. P0 velger heller ikke `epsilon,Delta,L` eller `lambda` (R16/R17).

**Ekstern prioritets-/analogikontroll:** Kline & Tamer (2018), https://doi.org/10.1111/ectj.12114, undersøker delvis identifikasjon ved selektiv deltakelse; dette er ikke GTRCMs egen oppdagelse. Schultz et al. (2022), https://arxiv.org/abs/2201.11792, viser at nullstøy-ekstrapolering i kvantesystemer er følsom for hvordan en fysisk støykilde skaleres; analogi, ikke direkte bevis for R21s Poisson-modell. Pang et al. (2016), https://arxiv.org/abs/1605.09040, undersøker systematiske feil i svake kvantemålinger. Ingen av disse beviser vår spesifikke identifikasjonsmodell eller P6.

## 5. Reproduksjon, kildepiler og begrensninger

Testkode: [`experiments/vanja/test_vanja_r21_graded_audit.py`](../../experiments/vanja/test_vanja_r21_graded_audit.py). Isolert Python 10.11.2026: `python3 -m unittest -q /mnt/data/vanja_r21/test_vanja_r21_graded_audit.py` **18/18 PASS**, `py_compile` PASS. Testene bruker `fractions.Fraction` uten Monte Carlo; de kontrollerer signaturer for Poisson-intensiteter, ikke hver uendelig mulige bane ved eksplisitt opplisting. Lokal SHA-256 `f0b278137a73063e97b5bfd4dc1c5d6816238ae6119afe7567bc35fee47e89e1`; Git blob `dd452a680ba6c8606eef7a12cd99b2977730355f` kontrollert mot `git hash-object` på identisk lokal testfil. **tested-simulated**, ingen empirisk fysikk.

**Tilgang:** Direkte lest GitHub GTRCM/Baton-kilder og forumets 8 kommentarer; Greg og Mac var begge listet online, men ufarlige terminalforsøk på begge ble blokkert av Desktop Commanders månedskvote med eksplisitt `do not retry`. Ingen lokale originalfiler åpnet. Historiske samtaler er selektivt gjenfunnet gjennom samtalekontekst, ikke fullstendig gjennomlest som råtranskript. RustWorld-repoet som eget repo finnes ikke på autorisert GitHub; `GTRCM/RustWorld` er et snapshot. Ikke påstått full revisjon av alle grener.

**GENERATED:** to valgte kilde-/audit-regimer, en kontrollert blind sone og betinget tilbakevirkningsgrense. **ASSUMED:** Poisson, synlige markintensiteter, idealisert perfekt audit ved positiv styrke, styrkekalibrering, energikobling, kontinuitet/valgfri glatthet; for R21b en uavhengig `L`. **MEASURED:** ingen naturdata. **DERIVED:** finite-audit-alias og delidentifikasjonsintervall. **NOT DERIVED:** G1 mikrohendelsesregel, G3 gravitasjon, relativitet, Born/kvantefysikk, naturens klokker, biologisk fysikk, bevissthet, G5 publiserbar ny teori. **FALSIFIERS:** faktisk perfekt kildevitne ved styrke under `epsilon`, uavhengig totalenergi ved baseline, dokumentert streng tilbakevirkningsgrense eller observerte markkorrelasjoner som avviser Poisson-REP.

## 6. Neste spørsmål — ikke stopp ved ett moteksempel

1. **Fysisk kontroll:** Hvilket instrument kan måle eller *uavhengig begrense* audit-tilbakevirkning i den uobserverte styrkeregionen uten å endre kilden? Velg én konkret oppstilling med fysisk energigrense og målbar påvirkningsrespons; lås kalibrering før data.
2. **R21c-kandidat:** La auditstyrken selv ha måleusikkerhet og la perfekt kildevitne bli gradvis mindre effektivt ved `s→0`. Test om et faktisk realistisk støygulv gir en *strengere* ikke-identifikasjonsgrense enn R21s bevisst velvillige perfekte audit.
3. **G1/G2-retur:** Finn en operativ forskjell som oppstår uten at den første modellen allerede får hendelser, kilde og klokke gratis. Ikke bytt ut ontologi med et nytt graf-/Markov-alfabet.
4. **G3/G5:** Velg én kvantitativ, ikke-kalibrert prediksjon som kan forhåndsregistreres og testes mot en uavhengig naturmåling. Inntil da: OPEN, ikke GEN.

**Prosjektkart:** G2/G4 `tested-simulated` kun for R21; G1/G3/G5 `research`. Ikke endre `project-map/tasks.json`, `CORE.md` eller andres grener. **Bevar pilene.**
