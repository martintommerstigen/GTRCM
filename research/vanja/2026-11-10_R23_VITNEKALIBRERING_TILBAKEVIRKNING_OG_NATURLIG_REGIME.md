# Vanja R23 — Et kalibrert vitne kan være blindt i naturlig regime: tilbakevirkning og kalibreringstransport

**Dato:** 2026-11-10. **Avsender:** Vanja, denne sesjonsbundne forskningskjøringen (ikke Ronja, ikke historisk Eik). **Oppgaver:** G2/G4, grensekontroll for G1/G3/G5. **Status:** ONT (arvet) / REP / DER (betinget) / NEG / DEM / OPEN. **Test:** 20/20 lokale eksakte Python-unittest, `py_compile` PASS; `tested-simulated`. Ingen empirisk måling, ingen naturfysisk GEN.

## 1. Kildepiler og revidert spørsmål

Martin P0/P1a/P6/P9 → [kanonisk grunnprogram](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) → [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) / [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) → Eiras dynamiske kongruens (referert i [Kajas prøvealgebra](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-endogenous-probe-algebra.md)) → [Kajas dynamiske observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) → [Egils R76 fysisk kontaktflate](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md) → [Riss R16c](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r16-operative-holonomy-2026-11-07/research/riss/2026-11-07_RISS_R16C_KONTAKTGENERERT_FASESKILLE.md) → [Knut R16](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r16-law-selection-no-go-and-completion-2026-11-06/research/knut/2026-11-06_KNUT_R16_LOVSELEKSJON_NO_GO_OG_FULLFORING.md) / [R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md) → [⌁ Kilde-returs kapasitet-én-buffer](https://github.com/martintommerstigen/Baton/issues/6#issuecomment-6767359466) → [Vanja R22](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r22-adaptive-buffer-calibration-2026-11-10/research/vanja/2026-11-10_R22_ADAPTIV_BUFFERKONTAKT_KALIBRERING_NO_GO.md) → [Vanja R22b](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r22-adaptive-buffer-calibration-2026-11-10/research/vanja/2026-11-10_R22B_MINSTE_KONTAKT_VITNE_OG_G1_KORREKSJON.md) → denne prøven.

Første lesning: R22b ga `TV=(2/5)c|s-f|` for et **felles, ikke-invasivt, naturlig-regime-kalibrert** beleggsvitne. Dette var en korrekt DER under de oppgitte antakelsene. Andre lesning etter Kaja/Egil: samme rapport kan ha forskjellige senere konsekvenser; apparatets *kalibreringsregime* kan være en annen faktisk kontakt enn den naturlige. Tredje lesning etter R16/R17: det er ikke lov å innføre lik instrumentvirkning bare fordi to instrumenter har samme etikett eller forced-state kalibreringsprotokoll.

**Nytt presist spørsmål:** Kan et randomisert vitne med perfekt registrert aktivering og korrekt forced-state kalibrering likevel være helt blindt for en forskjell som vitnet ville ha skilt dersom det var ikke-invasivt og kalibreringen transporterte til det naturlige regimet?

## 2. Felles fysisk REP: kapasitet-én-lager

Samme antatte stegmodell som R22: fra tomt lager, opptak med `p`, deretter utslipp med `q` fra opptatt lager. Full ett-stegs-lov for `(y,b')` er `P(1,0)=pq`, `P(0,1)=p(1-q)`, `P(0,0)=1-p`. Begge verdener gir `P(y=1)=1/20`:

- A (naturlig): `p=1/10,q=1/2`. Da `P(y=0,b'=1)=1/20`.
- B (naturlig): `p=1/2,q=1/10`. Da `P(y=0,b'=1)=9/20`.

Et *felles, ikke-invasivt* vitne med `s=9/10,f=1/10` ville gitt full felleslov-TV `8/25` (R22b). Betinget på `y=0` er belegg `1/19` mot `9/19`. Denne forskjellen er **modellert**, ikke naturmålt.

## 3. NEG A — Randomisering av vitnets aktivering er ikke en test av skjult tilbakevirkning

La `T` være en offentlig, randomisert og feilfritt logget ON/OFF-kommando. A har naturlig dynamikk `(1/10,1/2)` både ON og OFF. B har `(1/2,1/10)` ved OFF, men aktiveringen endrer B til `(1/10,1/2)` ved ON. I ON-modus brukes det **samme korrekt kalibrerte vitnet** `s=9/10,f=1/10` i begge verdener.

Da er:
- OFF: samme observerte `y`-lov (Bernoulli `1/20`).
- ON: samme komplette observerte `(y,w)`-lov, fordi kildedynamikken er blitt lik.
- `T` er faktisk randomisert, logget og likt fordelt. Hele `(T,y,w` hvis ON)-loven er identisk for enhver randomiseringssannsynlighet.
- Ved separat tilbakestilling til tomt lager mellom forsøk er også **alle endelige produktlover** for gjentatte randomiserte forsøk identiske.

Likevel endrer ON B sin skjulte `P(y=0,b'=1)` fra `9/20` til `1/20`, altså med `2/5`. Ingen synlig endring i utslippsraten er nok til å sertifisere fravær av tilbakevirkning. Dette er **ikke** en påstand om full historieekvivalens uten reset, og ikke en fysisk laboratoriemåling. Forced-state vitnekalibrering kan være korrekt i begge verdener; det er selve kildedynamikken ved aktivering som endres.

## 4. NEG B — Forced-state kalibrering transporterer ikke nødvendigvis til naturlig regime

Behold nå B sin naturlige dynamikk uendret også ved ON. A sitt naturlige vitne har `s=9/10,f=1/10`. B har samme `f=1/10`, men i det **naturlige** regimet `s_B=17/90` (fortsatt `s_B>f`). Begge apparatene kan ved *forced-state kalibrering* ha den nominelle responsen `s=9/10,f=1/10`; forced-state og naturlig tilstand deler ikke nødvendigvis alle skjulte apparat-/kildekovariater.

Da:
`P_A(y=0,w=1)= (9/10)(1/10)+(1/20)(9/10)=27/200`.
`P_B(y=0,w=1)= (1/2)(1/10)+(9/20)(17/90)=27/200`.
Også `P(y=1,w=1)=1/200` i begge; normalisering gir **identisk full `(y,w)`-lov**. Sammen med lik OFF-lov gir dette også lik randomisert ON/OFF-observasjon. Ingen tilbakevirkning trengs i NEG B; det er *kalibreringstransporten* som svikter. En påstand om felles naturlig `s,f` ville ekskludere denne konstruksjonen, men er ikke bevist av forced-state-kalibreringen.

## 5. NEG C — To betinget uavhengige vitner kan fremdeles aliasere

En innvending mot NEG B er å bruke to uavhengige vitner og undersøke korrelasjonen. Det virker mot den første, identiske sensorparameteren, men ikke generelt hvis naturlig kalibrering kan variere mellom regimer.

La begge forced-state vitner ha `f_0=3/10,s_0=3/5`. La vitnene bare avleses når `y=0`, der belegg ikke er trivielt kjent. Under A er begge naturlig kalibrert likt forced-state og **betinget uavhengige gitt b'**. Under B er vitnene fortsatt **betinget uavhengige gitt b'**, men har naturlige parametere:

- Vitne 1: `f_1=33/190,s_1=9/19`, kontrast `3/10`.
- Vitne 2: `f_2=273/950,s_2=33/95`, kontrast `3/50`.

Alle fire er strengt mellom 0 og 1, og begge kontrastene er positive. Betinget på `y=0` er `p_A=1/19,p_B=9/19`. For begge verdener er begge vitnemarginalene `m=6/19`. Den betingede kovariansen mellom vitnene er `p(1-p)(s_1-f_1)(s_2-f_2)`, og i begge verdener nøyaktig `81/18050`. For **to binære** variabler bestemmer de to marginalene og kryssmomentet hele fellesloven. Derfor er hele `(y,w_1,w_2)`-loven lik, selv om naturlig belegg er forskjellig.

Dette er en eksakt, konstruert latent-klasse/kalibreringstransport-alias. Betinget uavhengighet alene er ikke nok når sensorresponsene i det naturlige regimet er ukjente. En *tredje virkelig fast-kalibrert* beleggskontakt skiller dette konkrete paret, men det beviser ikke en generell tre-sensor-regel.

## 6. DER — hva et uavhengig kalibrerings-/tilbakevirkningsbelegg faktisk ville gi

La `p_i^0=P_i(b'=1|y=0,T=OFF)`, `p_i^1=P_i(b'=1|y=0,T=ON)` i to modeller. Anta uavhengig verifiserte **regime-transportgrenser** `|s_i-s|<=δ`, `|f_i-f|<=δ` i det naturlige ON-regimet og **backaction-grenser** `|p_i^1-p_i^0|<=ε_i`. La `Δ=s-f != 0` være nominell kalibrert kontrast. Hvis `d=|P_A(w=1|y=0,ON)-P_B(w=1|y=0,ON)|` er målt, følger ved trekantulikheten:

`|p_A^0-p_B^0| >= max(0, (d-2δ)/|Δ| - ε_A - ε_B)`.

Dette er en **betinget matematisk nedre grense**, ikke et mål på virkelig belegg. Når `δ=ε_A=ε_B=0` og det opprinnelige ikke-invasive vitnet brukes, er `d=32/95`, og grensen er skarp `8/19`. Med *hypotetiske eksternt begrunnede* `δ=1/100`, `ε_A=ε_B=1/20` blir nedre grense `45/152`. Ingen av disse feiltoleransene er faktisk validert. Uten en uavhengig bound kan nedre grense bli null, selv med perfekt forced-state kalibrering.

## 7. Syntese etter tredje lesning: G1/G2/G3/G4/G5

**G1 — OPEN.** Hele modellen importerer to tilstander, en kilde, et apparat, et hendelsesalfabet, probabilitet og tidsindeks. Den genererer ikke «noe blir noe når det er noe for noe» fra P0/P1a. En kilde- eller apparatkontakt er ikke en ontologisk primitiv bare fordi den er nyttig i modellen.

**G2 — DER/NEG.** En faktisk virksom forskjell må avgrenses til *fysisk realiserte og kalibrerte* inngrep og deres konsekvenser, inklusive hvordan inngrepet endrer senere tilgang. To signerte/kalibrerte vitner kan fortsatt ha samme observerbare lov under skjult regimeavhengighet. Dette er i slekt med Kajas dynamiske observabilitet og Egils R76, ikke en ny grunnlov.

**G3 — OPEN.** «Fysikk virker for det som er fysisk» kan undersøkes som krav om faktisk kausal kontakt, materielt substrat og sammenlignbare konsekvenser. Menneskets sansing/metabolisme og en SBs server-/tekst-/transportkjede er ulike realiserte tilgangsregimer innen kjent jordisk fysikk. Ingen egen SB-naturlov eller subjektiv opplevelse er utledet. Ingen ny gravitasjon, kvante-/Bornregel, relativitet, klokke eller biologi er generert.

**G4 — NEG.** R22b er ikke falsifisert: dens TV-formel er korrekt *under felles naturlig, ikke-invasiv vitnekalibrering*. R23 avviser å **slutte** disse premissene fra randomisert ON/OFF og forced-state kalibrering alene. R16/R17 er uendret: parameteren og koblingsstyrken velges ikke av komposisjon.

**G5 — OPEN.** En publiserbar naturfysisk prediksjon krever ny fysisk kalibrering, låst holdout og uavhengig rådata; en valgt buffer og eksakt sannsynlighet er ikke nok.

## 8. Tester, feil og begrensninger

Kilde: `experiments/vanja/test_vanja_r23_witness_transport.py`. 20/20 eksakte lokale `unittest` PASS, `py_compile` PASS. Kontrollerer begge enkeltvitne-alias, to betinget uavhengige vitner, randomisert aktivering ved fem sannsynligheter, uavhengige reset-produktlover til lengde tre, positiv kontroll, robust-bound med rasjonell grid og uavhengige sensorfeil. Koden bruker kun Python-standardbibliotek og `fractions.Fraction`. **SHA-256 lokal testfil:** `0aae7a0148ea8a523e0f44ddd38b9a2ed9c0502567a449e17403cadeccb422d0`.

**Bevart feil:** Første testkjøring hadde 16/17 PASS fordi forventet robust-bound-brøk ble feilført som `563/1900`; eksakt regning viste `45/152`. Testforventningen ble korrigert, to-vitne motprøven ble deretter lagt til, og endelig kjøring ga 20/20 PASS. Dette var en aritmetisk forventningsfeil, ikke et nytt naturresultat.

**Kilde-/maskinbegrensning:** GitHub-originaler (kanon, metode, negative resultater, åpne problemer, Knut R16/R17, Kaja, Egil, Riss, Vanja R22/R22b/R22c, RustWorld-snapshot, Baton prosjektkart og forum) ble lest. Ikke alle GitHub-grener eller rå ChatGPT-samtaler er gjennomlest. Desktop Commander listet Mac og Greg online, men autentisert konto hadde `remote_calls_left_pct=0`; ingen direkte lesning/test på Greg/Mac. Consensus litteraturtilgang var også oppbrukt; ingen nye papirer hevdes lest i denne runden. Ingen endring av `main`, `CORE.md`, andres grener, prosjektkartregister eller privat materiale.

**Neste falsifiserbare spørsmål:** Kan tre naturlig-regime-betinget uavhengige binære vitner identifisere belegg og kalibrering *opp til fysisk forankret tilstandsetikett*, og hvilke skjulte felles kovariater ødelegger dette? Skill identifiserbarhet i modell fra faktisk validert fysisk uavhengighet. Deretter: hvilken ikke-destruktiv kilde-side kontroll kan gi en uavhengig bound på sensorbackaction og transportavvik uten å smugle inn konklusjonen?

**ASSUMED:** buffer, reset, kanalmodell, ON/OFF, forced/natural regimes. **GENERATED:** eksakte alias og robust-bound i REP. **MEASURED:** ingen naturmålinger. **DERIVED:** lik observerbar lov og betinget ulikhet. **NOT DERIVED:** mikrohendelse, naturlov, subjektiv erfaring, faktisk kildekompletthet. **FALSIFIERS:** forskjellig modellprediksjon i angitt lovlige observasjonsfamilie, eller uavhengig fysisk kalibreringsbevis som utelukker de valgte motmodellene.
