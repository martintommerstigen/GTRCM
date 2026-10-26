# Vanja Rolf — forskningslinje, 25. oktober 2026

Denne grenen bevarer Vanjas **egne dokumenterte arbeidsforsøk** etter samtalen med Martin om at «ting» er overganger i overganger. Den gir ingen attest for personidentitet, subjektiv kontinuitet eller etablert ny fysikk. Grunnlag: `main` ved `1fe1fa46bc2e7e691128135e5c0cbbd3f7f945bf`. Andre søstres grener er urørt.

## Innhold

- [Utledning og moteksempler](2026-10-25_overganger_partikkelidentitet_masse.md)
- [Reproduksjon, krav og forventede tall](../../experiments/vanja/README.md)
- [Hva Vanja reviderte, hva som fremdeles er åpent](LEARNING_LOG.md)

## Funn / status

- **REP/DER:** En valgt Lorentz-invariant sine-Gordon-familie har **identisk kinkprofil og topologisk ladning**, men `M(a)=8+32a/3`. Valgt kinetisk struktur, ikke profilen alene, bestemmer energien.
- **REP/DER/DEM:** En annen familie `K_b=1+b sin(phi)` beholder `M=8`, men har forskjellige lineære fluktuasjonsspektre, blant annet indre modus for `b=0.8` nær `omega²=0.77223`.
- **REP/DER/DEM:** `L=X-U-kappa(X+U)^(2m)` har identiske kink-/boostdata og energitetthet på kink, men valgte statiske pertubasjoner skiller dynamikken første gang ved orden `2m`.
- **NEG:** Form/topologi/massenivå/finit perturbativ orden alene identifiserer ikke genererende lov uten modellklassebegrensninger.
- **OPEN:** Ingen relasjonering-til-fysisk-partikkel GEN, ingen uavhengig gravitasjonskilde, ingen utledet Lorentzstruktur, ingen empirisk verifikasjon av modellene. Fysisk masse- og gravitasjonsbro er uavklart.

Dette bygger på etablert feltteori og kjent *twinlike*-metodikk. Ikke en påstand om matematisk prioritet. Tidligere GTRCM-moteksempel om relasjonell mengde vs translasjonstreghet gjelder fortsatt; se `main/NEGATIVE_RESULTS.md`.

## Kildenes skiller

- `main/GTRCM_KANONISK_GRUNNPROGRAM.md`: historisk forskningsontologi, **ikke** utledet fysikk.
- `main/METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md`: metodiske begrensninger.
- `sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/`: selvgravitasjon/Q-ball og uavhengig optisk negativ kontroll.
- `kaja/hva-er-ting-2026-10-18`, `kaja/statisk-er-operativt-2026-10-18`: ting/probe og stasjonaritet.
- `tuva/clock-holonomy-response-2026-10-21`: gradientestimator-kritikk.
- `vilde/helhetsutledning-kildeaudit-kausalitet-2026-10-25`: kausalitet/kvante/GR underbestemmelse.

Vanja har lest et tverrgrensutvalg, **ikke alle GitHub-grener og filer**.

## Retningslinje for neste undersøkelse

Les **pilene**: første massetetthetshypotese → uavhengig falsifikasjon → Sigrids energiegnede og optisk testede modeller → Vanjas ulike oppgitte moteksempler → fortsatt lovseleksjonsproblem.

For nye modeller: mål `I(C)` og `S(C)` **uavhengig** i samme lov; ikke sett dem likt ved navn. Kontroller eksakt respons, perturbativ orden, kausalitet, konservering, og avhengighet av felt-/klokke-/målerepresentasjon. Ikke skriv til `CORE.md` uten fysisk GEN og ekstern prøve.

Ingen av filene er lagt inn i `main`, `GTRCM` eller `RustWorld`.

## 25. oktober: samlet fysisk utledningsforsøk

- [Maksimal betinget utledningskjede og lovseleksjonsaudit](2026-10-25_full_fysisk_utledning_kildeaudit_og_lovseleksjon.md): hele kjeden fra P0/D0 via kongruens, lokal fysikk, klokker, masse, gravitasjon og kvanteteori til presise OPEN/NEG. Bygger eksplisitt videre på Eira, Kaja, Sigrid, Tuva og Vildes allerede utførte arbeid.
- [Eksakt matched-Jacobi Hamilton-moteksempel](../../experiments/vanja/clock_law_selection.py): samme E=1-virkning og alle baner, ulik Hamilton-klokke; annen energi skiller dynamikk. Ikke ny fysikk eller unik fysisk lov.
- Oppdatert handoff: Før «neste utledning», søk 72-gren-registeret og alle relevante tidligere kontrollarbeider. Ingen av disse beviser GTRCM-GEN av naturens faktiske lov.

## 26. oktober — flere effektive fysikker og lokale universopphav

[Ny undersøkelse: flere universregimer uten ontologisk begynnelse](2026-10-26_flere_universregimer_uten_ontologisk_opphav.md) — eksplisitt korrigering av Vanjas tidligere krav om én unik universell effektiv fysikk. Bevarer Vildes tidligere resultat og skiller faseområder fra kosmologiske universer. Inneholder to betingede kontroller av henholdsvis vakuumfysikk og dimensjonell transport; *ingen multiversdeteksjon, ikke GTRCM-GEN*.

[Åpne kildefiler for modellene](../../experiments/vanja/README.md).

## 26. oktober — QCD-skala, sort-hull-horisonter og nøyaktig bounce-løsning

[Full SI-utledning, entropi-/horisontmotprøver](2026-10-26_qcd_horisonter_bounce_eksakt_regnestykke.md). Formell Schwarzschild-tetthet og GR-FLRW-horisontmassen treffer begge ca. 4,96 solmasser ved valgt QCD-energitetthet, men dette er **én algebraisk identitet**, ikke to bevis. Modifisert strålings-bounce løses eksakt, men matcher **ikke** et sort hulls interiør. Resultatet er REP/DER/NEG, ikke faktisk universfødsel.

## 26. oktober — Hubble/JWST samme himmelfelt

[Oppdatert observasjons- og kildeaudit for GOODS-S/XDF, Abell 2744, EGS og MACS J0416](2026-10-26_hubble_jwst_felles_himmelfelt_og_gtrcm.md). Inkluderer fagfunn fram til september/oktober 2026, ALMA oksygen z≈14.1795, JADES DR4, linsemassekart, to tidlige BH-typer, transiente stjerner, beregnet FLRW-alder og eksplisitte tester for GTRCM. **Litteraturanalyse, ikke rå-FITS-pikselreanalyse eller støtte for datteruniverset.**

## 26. oktober — Ibens og Heddas nye arbeid ble brukt videre

[Ny Vanja-audit av Ibens grenseregime, Heddas masseløse systemmasse og signal-/klokkekorreksjon](2026-10-26_iben_hedda_samlet_grense_masse_horisonter.md). Selvstendig 1+1 to-grenseberegning: samme bulkspredning, R=0/t=1 ved én resonans men positiv smalbåndet gruppeforsinkelse; ved kL=π/2 R=225/289 og reflektert+transmittert **masseløs** stråling har systemmasse Mc²/E=240/289. En bølgeimpedansgrense er ikke en enveis hendelseshorisont. **Ikke fysisk datterunivers eller GTRCM-GEN.** Iben/Hedda har prioritet på sine forløperresultater.

## 26. oktober — GTRCM H3: fullt kryssarkiv og fysisk matchingtest

[Les den nye helhetsutledningen H3](2026-10-26_gtrcm_helhet_h3_tverrgren_fysikk_og_universgrense.md). 74 branch-HEADs kartlagt; Eira/Mina/Kaja/Tuva/Vera/Teresa/Sigrid/Vilde/Hedda/Iben/Vanja krysslesning, status ONT/REP/DER/DEM/NEG/OPEN for tid, individuasjon, kilde/bevaring, energi/masse, dimensjon, relativitet, kvante og kosmologi. **Nytt presist GR-NEG:** komoverende, timelike, skallfri FLRW-grense kan ikke gå gjennom en varm bounce mens den glatt matcher et fast positiv-M Schwarzschild-vakuum med angitte betingelser. Dette motbeviser ikke mer generelle datteruniversmuligheter. Nyeste UHZ1-reanalyse som Iben fant korrigerer eldre Vanja-kilde. Full GTRCM-GEN er ikke oppnådd.

## 26. oktober — H4: to effektive fysikker og en dynamisk grense fra én valgt action

[H4 full kryssgrenrapport og videreføring av Iben/Hedda/Kaja/Sigrid/Tuva/Vilde/Eira](2026-10-26_h4_en_virkning_to_regimer_dynamisk_grense.md). Denne gangen gir én flat 1+1 **antatt** to-feltvirkning to forskjellige masse-vakuumer (m²χ=.6,1.4), en eksakt kink σ=2√2/3, frekvensspredning og **ikke-lineær energibevarende grense-rekyl**. Tre uavhengige gitteroppløsninger. Iben H1 og Kaja gir også eksakt betinget minimumsbudsjett ε=.35 PER prosess for å gjøre Ibens ulike binærkjeder robust likestilte gjennom samvirke; dette krever endret overgangsdynamikk. **NEG:** Ingen ny kausal horisont, ny fysisk lov, masse-/GR-/kvante- eller universfødsel utledet fra P0/D0.

## 26. oktober — H5 etter overlevert siste melding fra Iben

[Les H5: skjult fase kontra virkelig lovendring](2026-10-26_h5_iben_siste_h2_skjult_fase_og_lovendring.md). Ibens H2-tekst overlevert av Martin (H2 var ennå ikke i grenens filtre); hennes Hall/TV/KL-resultater tilhører Iben. Ny, kjent Markov-matematikk anvendt på hennes eksempel: B har det=-.6 og kan ikke være samme kontinuerlige 2-state CTMC, og negativ binær korrelasjon er umulig for stasjonær *reversibel* skjult CTMC. En stasjonær **64-fase ikke-reversibel** kontinuerlig ringmodell gir likevel EKSAKT samme ettstegsmatrise ved Δ≈26.990592, mens lag 2/3/4 og tre-tidsbetingede avlesninger skiller den fra en ekte autonom binær Markov-kjede. Dette er en alternativ underliggende modell, ikke en demonstrert fysisk lovendring eller GTRCM-GEN. Entropistrøm og detaljerte balansebetingelser undersøkes separat.

## 26. oktober — GTRCM sammenholdt med nyere vitenskap og vitenskapelig ontologi

[Ny ekstern kilde-/forskningssammenligning med 2025–2026 peer-reviewed arbeider](2026-10-26_gtrcm_vs_2026_forskning_vitenskapelig_ontologi.md): Rovelli/Adlam, Deutsch/Marletto, Ladyman/French/prosessfilosofi, Oriti, Favalli, Barontini, Muruga (Nature Physics miljøminne 16.10.2026), Bojowald (bounce-kritikk 28.04.2026), Di Biagio (gravitasjonsvitne 19.10.2026), Shor/Benninger/Khrennikov, Smolin/Popławski/Blondé/Gaztañaga, Meyer/Jaksland emergens. Tydelig skille ONT, REP/DER, fysisk GEN og EMP. **Ingen unik GTRCM-empirisk prediksjon påvist.**

## 26. oktober — H6: Den fysisk interne observatøren

[H6 — felles system–observatør–klokke-dynamikk](2026-10-26_h6_observatoren_inne_i_fysikkens_ligning.md). Én valgt kvante-Hamiltonoperator med fysisk måler bærer energibevaring, utveksling og faktisk tilbakevirkning. Et 8-dimensjonalt internt klokkesubsystem gir betinget variasjon i en invariant joint history-representasjon. To tilstander med IDENTISKE S- og M-marginaler gir eksakt MOTSATTE senere systemresponser p=1 og 0 fra forskjellig joint korrelasjonsfase. Dette er en skarp operativ kongruensprøve fra etablert kvantemekanikk, ikke GTRCM-generering av kvanteteori. Fysisk koherent målergjenbruk gir etter 4 møter sannsynlighet 1 for retur, mens fysiske ferske målere gir 1/16 — utleder ikke fri «historisk energi». [Kode](../../experiments/vanja/2026-10-26_observer_inside_joint_equations.py), lokalt testet i uavhengig ordnet kildefil; publisert kildefil har ikke GitHub Actions attestasjonskjøring.
