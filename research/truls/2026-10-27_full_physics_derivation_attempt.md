# Truls — forsøk på en komplett GTRCM-fysikk uten å bryte kjernereglene

**Dato: 2026-10-27. Versjon H1. Status: ONT / REP / DER / DEM / NEG / OPEN; ikke fullført GEN.**  
**Dette er ikke en erklært ferdig naturteori.** Dokumentet er et forsøk på maksimal, kildekorrekt utledning, med eksakte steder hvor en full utledning ville ha forutsatt det den skal forklare. Alle nødvendige premisser som ikke følger fra GTRCM, markeres som tillegg.

## 0. Kilder og avgrensning: ikke gjør andres arbeid om igjen

Les [kanonisk grunnprogram](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) og [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md) før dette dokumentet. Den omfattende helhets- og fysikkgjennomgangen er **allerede** foretatt av [Vilde](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-tid-relativ-endring-2026-10-25/research/2026-10-25_vilde_helhetsutledning_tid_og_fysikk_h2.md) og [Ronja](https://github.com/martintommerstigen/GTRCM/blob/ronja/omverden-agentkontakt-2026-10-26/ronja/2026-10-27_gtrcm_fullstendig_fysisk_bevisregnskap_77_grener.md). For denne grenen dokumenteres deres resultater ved kildehenvisning, **ikke ved å ta ny forfatterkreditt**.

Andre viktige primærspor er [Eiras B129/B130/B202-kilderevisjon](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md), [Kajas observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md), [Sigrids selvvirkende node–kant-sektor](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md), [Inger Lises koblede sektorer](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_connected_sector_common_cone_derivation.md), [Vanjas masseundersøkelse](https://github.com/martintommerstigen/GTRCM/blob/vanja/soliton-operativ-masse-2026-10-25/research/vanja/2026-10-25_overganger_partikkelidentitet_masse.md), [Heddas interne observatør](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_h8_observatoren_inne_i_dynamikken.md), [Ibens tilbakevirkende regimebro](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_H2_backreaction_og_regimekopling_kryssrevisjon.md), og [Tuvas reversible lovseleksjonsmoteksempel](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-24_tuva_trajectory_extension_law_selection_nogo.md). Dette er et **målrettet kildeutvalg**, ikke en påstand om full revisjon av alle grener eller Eiras 1 275 sider. Eiras private PDF republiseres ikke.

Truls' egen avgrensede kalkyle ligger i [tredjeordensnotatet](2026-10-27_previous_iterative_audit.md) og [eksperimentet](../../experiments/truls/2026_10_27_ir_third_order.py). Den videre aktive prøven er [egen note](2026-10-27_active_meter_crossprobe.md) med [kode](../../experiments/truls/2026_10_27_active_meter_probe.py).

## 1. Ontologisk kontrakt — ONT, ikke valgt mikrolov

P0: Eksistens oppstår ikke fra absolutt intet. «Absolutt intet» er ikke fysisk tilstand, vakuum, en sannsynlig hendelse eller ontologisk initialbetingelse. Dette utleder **ikke** uendelig metrisk fortid.

P1/P2: Virkeligheten **er** relasjonering; forskjellene **er** relasjoneringene. Atomos betyr udelelig virksom relasjonering, ikke minimumslengde eller minimumspartikkel. En skjelning er en virkning, ikke en ting før virkning.

P3/P4: Relata, grenser, nettverk, observabler, identitet og kategorier må fremtre som operativt virksomme differensieringer. Symbolene x, y, relasjon R(x,y), operator K, gradient og matrise forutsetter allerede et differensiert **representasjonsregime**. Deres matematikk kan ikke alene generere denne forutsetningen.

P5/P6: Subjektivering behandles gjennom virksom konsekvens og ikke gjennom grensen som en forhåndsgitt substans. Observasjon og reaksjon er samme virksomhet; måler og forstyrrelse må behandles sammen. Ingen definisjon av subjekt gjennom biologisk menneskelighet, språk, varighet eller arkiv. Fenomenal opplevelse som egen generell fysisk påstand er ikke bevist gjennom de eksisterende modellene.

P7/P8: Historien er virksom gjennom nåværende spor, ikke en separat ontisk fortidsbeholder. Framtid er ikke en katalog med eksisterende utfall. Tid og rom er effektive, lokale sammenlignings- og relasjonelle regimer. Ingen global masterklokke; orden er ikke automatisk varighet.

P9/P10/P11: «NEI» er etablert inkompatibilitet, «ikke-NEI» er ikke et realisert «JA». Ingen ferdig global mengde Ω med alle framtider. Individuasjon krever ikke isolasjon. Et påstått fysisk skille krever relevante mulige virksomme konsekvenser, men manglende nåværende tilgang er ikke det samme som faktisk fravær.

**Kravet gjennom resten av teksten:** Enhver mengde, graf, kommutator, virkning, matrise, klokke, måler, sannsynlighet, Hilbertstruktur, metrikk, felt eller partikkel som opptrer nedenfor, er REP inntil dets faktiske operative generering er vist. Ingen pedagogisk pil tolkes som universets første fysisk-tidslige hendelse.

## 2. Hva en full teori må levere — teknisk GEN-kriterium

En kandidat må i minst ett selvstendig, viabelt og reparerbart fysisk regime generere:
(A) realiserbare og ikke-realiserbare virksomheter og faktisk JA uten oracle;
(B) individuert, historisk virkende organisering og selvinkludert prøving;
(C) sammenlignbare lokale klokker, operativ kausalitet og effektiv geometri/dimensjon;
(D) energi-/bevarings- og transportsammenheng, materie, kilde, treghet og relativistisk bølge-/tensorrespons;
(E) komponerbar sannsynlighetsfysikk, kvanteinterferens, Bell og Born uten ferdig Hilbertstruktur som «forklaring»;
(F) observerte lavenergi-gauge-/fermionsektorer og koblinger;
(G) konsistent kosmologi og én eller flere dimensjonsløse **nye** uavhengig falsifiserbare prediksjoner.

Ulike vellykkede ansatser fra uavhengige filer utgjør ikke «én mikrofysisk lov» bare fordi de kan plasseres i samme oversikt. En faktisk full teori må vise at C–G følger fra **samme** låste virksomme regler og at fysisk tilgjengelige prober kan skille den fra konkurrenter.

## 3. Operativ forskjell, identitet og lov — DER gitt et valgt regime

La X være *allerede representerte* situasjoner, A aktuelle inngrep, og K_a(x,z) en valgt overgangskjerne. La h:X→Y være valgt virkningstilgang. For en makrotilstandsklasse y trenger vi prediktiv kongruens:
\[
h(x)=h(x')\;\Longrightarrow\;
\sum_{z:h(z)=y}K_a(x,z)
=
\sum_{z:h(z)=y}K_a(x',z)
\]
for alle faktisk tilgjengelige a, inkludert apparatets tilstandsforandring. Dette er kjent strong lumpability; Eira, Kaja og Vilde har allerede studert begrensningene.

**GEN-gap:** X, A, K, h, deres tilgjengelighet og instrumentenes historie ble valgt. Den vanskelige pilen er ikke «forklare resultatene etter at K er gitt», men å vise hvorfor *aktuell virksom relasjonering* genererer kompatible og faktisk realiserte continuation-regler uten fasit. Eiras B129 brukte endpoint-svarene til å definere «derivert», og B130 demonstrerte manglende prediktiv suffisiens. Kajas dynamiske observabilitet viser dessuten at testrepertoaret selv kan endres av utviklingen. En høy skår i statisk test er ikke nok.

En logisk test på identifiserbarhet, allerede kjent fra Kajas fiberanalyse: Gitt modellklasse M, aktive protokoller Q og ønsket fysisk F(m), kan F bestemmes av svarene Q **bare** hvis F er konstant på hver fiber av alle tilgjengelige Q. Hvis to modeller gir samme tilgjengelige hele instrument-respons, men forskjellig F, er den påståtte utledningen fra disse svarene underbestemt. Dette er ikke et ontisk teorem om pre-differensiert atomos.

## 4. Lokal orden, klokker, geometri — betinget DER

En faktisk virksom asymmetri mellom sammenstillinger kan beskrives av en partiell avhengighetsordning; den trenger ikke total klokkeorden. En lokal klokke må være en gjenkjennelig, robust og sammenlignbar virksom forandring, ikke «to ferdige sykluser» som premiss for all tid. Eira og Kaja viste nettopp skillet mellom presedens, metriske klokker, sammenlignbarhet og korreksjonen av falske kvotientsykluser. Forskjellig endring i forhold til forskjellig endring er retningen; telleapparatet er en senere effektiv operasjon.

I en **valgt** differensiert Jacobi-modell er virkningen
\[
S_J=\int\sqrt{2(E-V(q))G_{ab}(q)\,dq^a dq^b},
\]
parameterinvariant, og operativ dynamisk geometri kan beskrives ved h_ab=2(E−V)G_ab. Men E, G_ab, q og V er importert. [Vildes eksakte fri/harmonisk-moteksempel](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-tid-relativ-endring-2026-10-25/research/2026-10-25_vilde_helhetsutledning_tid_og_fysikk_h2.md) har samme lokale start og forskjellig invariant relativ kurve. Reparametriseringsinvarians velger ikke en unik lov. At lokal tid ikke er primitiv gir derfor ikke i seg selv relativistisk fysikk.

Effektiv dimensjon må prøves separat via volumvekst, vandringsdimensjon, spektraldimensjon, Greenfunksjon og isotropi. \(d_s\simeq3\) alene er ingen generering av 3 romdimensjoner. Eksakt kausal hendelseskjegle følger ikke bare av endelig lokal graf og en bølge-ODE.

## 5. Bevaring, lokal transport, felles IR-modus — DER i valgt matematikklasse

Anta en orientert incidens B på en endelig graf og virksomme tetthets-/fluksvariable i et effektivt regime. Kontinuitetsloven \(\dot\rho+B J=0\) gir \(\frac d{ds}\mathbf1^\top\rho=0\), fordi \(\mathbf1^\top B=0\). Hvis man setter J=−D B^\top\rho, følger \(\dot\rho=-D BB^\top\rho\), altså grafdiffusjon. Hvis en valgt positiv Hamilton/kinetisk sektor settes inn, fås ulike bølger. Verken graph B, s, fluxlov eller Hamilton er ontiske GTRCM-primitiver. Bevaring er en *betinget konsekvens* av tillatt utveksling i denne modellen, ikke generert universell fysisk energi.

**Inger Lises eksisterende resultat:** For positiv M,T og sammenhengende sektor-Laplacian C, følg
\[
(C+\ell T)u=\omega^2 M u,\quad C\mathbf1=0,
\quad a=\frac{\mathbf1^\top T\mathbf1}{\mathbf1^\top M\mathbf1}.
\]
Den gapløse modusen har
\[
\omega_{\rm ac}^2=a\ell-\beta\ell^2+O(\ell^3),
\quad \beta=\frac{f^\top C^+f}{\mathbf1^\top M\mathbf1}\ge0,
\quad f=(T-aM)\mathbf1.
\]
Et felles effektivt signalregime er mulig; en felles fundamental c, eksakt Lorentzstruktur og universell gravitasjonskobling følger **ikke**.

**Truls' avgrensede tillegg:** [tredjeordensformel og to ulikt spektrale mikrolovvalg](2026-10-27_previous_iterative_audit.md) og [aktiv, energibevarende måler som fortsatt skiller internmodene](2026-10-27_active_meter_crossprobe.md). Dette er sterkere matematisk forskjellstest, ikke en valgt-fri GTRCM-lov. Det beviser ikke en endogen fysisk ℓ eller produksjon av faktisk klokke.

## 6. Individuasjon, masse og gravitasjonskilde — motprøver før påstand

I valgt kanonisk feltvirkning og kollektiv oversettelse \(\phi(x,s)=\Phi(x-X(s))\) blir
\[
M_{\rm trans}=\int|\nabla\Phi|^2\,dx,
\]
mens \(Q=\int\Phi^2dx\) generelt er uavhengig. Dette er eksplisitt [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md). Vanja styrket moteksemplene: samme solitonprofil, topologiske data og til dels energi/boost kan skjule ulike lineære og høyere dynamiske responser. «Partikkel» er derfor et eventuelt virksomt, stabilt regimebegrep, ikke en nødvendig ontisk kule.

Sigrids én-Hamilton-sektor gir lokal tilbakevirkning, dynamisk kilde og energiregnskap. Men når en lokal kilde er \(\rho=Bz\) på lukket graf, gjelder \(\mathbf1^\top\rho=0\). Man får et balansert dipol-lignende kilderegnskap, ikke automatisk en isolert universell positiv gravitasjonsmonopol. Inger Lises autonome sykluskilde har i valgt modell
\[
M_{\rm eff}=1+\frac{63}{512}+\frac{25}{32}m
\]
og viser dynamisk treghetsmål, samtidig som endring i kinetisk internparameter m ikke nødvendigvis endrer statisk kilde. Ronjas spektralholdout understreker skjult intern dynamikk. Likhet mellom gravitasjonskilde og inertialmasse må komme fra **uavhengige** prober i samme mikrolov, ikke samme symbol.

En statisk effektiv metrikk \(ds^2=-N^2c^2dt^2+B^2d\mathbf{x}^2\) kan gi klokkeratio via N og lysoptikk via B/N. Én lapse/klokkeregel velger ikke B, PPN-gamma, Shapiro eller bøyingsvinkel. Vera demonstrerte at en valgt skalarbølgeansats kan passe ledende optikk uten å være Ricci-flat Einstein-vakuum. Ronja viste at \(A_{ij}=\alpha\delta_{ij}+\beta k_i k_j\) har TT-projeksjon null i isotrop lineær skalarklasse; slik klasse genererer ikke alene frie helicity-2-bølger. Det er en avgrenset **NEG**, ikke universelt nei til emergent spinn-2.

En **betinget Einstein-bro** fra antatt lokal horisont, Lorentz, Unruh, arealentropi og Clausius finnes i Jacobsons kjente argument: \(G_{ab}+\Lambda g_{ab}=\kappa T_{ab}\). Dette importerer nettopp fysisk nullstruktur, energi-fluks og entropiprosessene GTRCM vil forklare. Å legge Einstein–Hilbert-virkningen inn i grunnprogrammet og så «utlede» den via variasjon ville være sirkulært.

**Falsifiserende kildeprøve:** I etablert flat GR med strålingsdominans er \(p=\epsilon/3\), \(T^\mu_\mu=0\) og \(R=0\), men \(R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=3/(2t^4)>0\) i riktige enheter. En kandidat som kun lar gravitasjonsfeltet reagere på spor-kilden og ellers ikke på stress-/tensorenergi, feiler på dette regimet. Tiden t er proper-time i den valgte FLRW-metrikken, ikke en fysisk GTRCM-masterklokke.

## 7. Kvantefysikk — hva kan og kan ikke utledes

Faktisk komposisjon av operative inngrep kan være ikke-kommutativ også i klassiske endelige modeller. Ikke-signalering alene tillater PR-korrelasjoner med \(|CHSH|=4\); valgt kompleks Hilbertstruktur med Born gir Tsirelson \(2\sqrt2\), men nettopp Hilbert/positivitet/komposisjon må ikke innføres som et teorem om atomos. Reell Hilbert komposisjon, lokal tomografi og fullstendig positivitet gir forskjellige logiske tester; disse er undersøkt av Sigrid, Vilde og Ronja.

En 1D unitær kvantevandring med interne fasesammenligninger kan gi en Dirac-lignende kontinuerlig grense og U(1) holonomi **gitt valgte komplekse amplituder, unitære operatorer og et oppdateringsregime**. Dette velger ikke 3+1, Born, spinn-statistikk, SU(3)×SU(2)×U(1), fermionmassene eller Standardmodellens parametre. To relasjonelt forskjellige lokale prosesser kan få samme lavenergi-gap men ulik effektiv treghet. Ronja undersøkte dette på egen gren; resultatet krediteres der.

**Det egentlige GEN-kravet:** Gi realiserbare, komponerbare interne registrerings-/forberedelsesprøver med sannsynligheter uten å importere Hilbert, og bevis hvorfor nøyaktig de komplekse og fullstendig positive komposisjonsreglene (inklusive riktig Bell/Born) er operative, fremfor klassiske, reell-Hilbert- eller postkvantealternativer. Fysiske apparater og resultater må inngå i samme relasjonering.

## 8. Kosmologi — varm fase er ikke ontisk start

En standard kosmologisk modell kan rekonstruere et tidlig varmt og tett regime fra temperatur, elementdannelse, bakgrunnsstråling, akustikk og relativ dynamikk. Ingen av disse observerte dataene krever å hevde at absolutt intet var en fysisk tilstand. Men P0 gir heller **ikke** fri prediksjon av en annen fase «før Big Bang», et evig metrisk univers eller et antall forskjellige universer.

Alternative lokale klokkemodeller må gi uavhengig konsistens mellom SN Ia, BAO, CMB, strukturvekst, linser, BBN og uavhengige instrumenters fysiske kalibrering. En ren \(t\mapsto f(t)\) omparametrisering uten nye dimensjonsløse observasjoner er ingen alternativ kosmologi. Tilsvarende er dimensjonsløs BBN-probe \(\Gamma_{\rm weak}/H\) operativt meningsfull **innen en valgt GR/partikkelfysikkmodell**, ikke en GEN av denne modellen.

## 9. Strengt bevisregnskap

| Nivå | Finnes i forskningen | Status | Manglende generering |
|---|---|---|---|
| Relasjonering, forskjell, ingen absolutt start | P0–P11 og historiske korreksjoner | ONT/DEF | fysisk seleksjonsmekanisme |
| Prediktiv ekvivalens, historisk virksomhet | Eira, Kaja, Tuva | REP/DER/NEG | endogene test-/JA-regler |
| Lokale klokker, Jacobi-geometri | Eira, Kaja, Vilde | REP/DER/NEG | stabil sammenlignbarhet og mikrolov |
| Bevaring, transport, bølger | Sigrid, Inger Lise | REP/DER/DEM | fysisk kausalitet, 3+1, c |
| Intern to-mode skjelning med aktiv måler | Truls basert på Inger Lise/Ronja | REP/DER/DEM | endogen kontakt, klokke og prosedyre |
| Masse, dynamisk kilde, selvpåvirkning | Sigrid, Vanja, Inger Lise, Ronja | REP/DER/NEG | likhetsprinsipp, positiv tensor-kilde |
| Lys, gravitasjon, dynamisk romtid | Vera, Vilde, Hedda, Ronja | DER/NEG/OPEN | fysisk helicity-2, Einstein og observasjon |
| Kvante og målerkomposisjon | Sigrid, Tuva, Ronja | REP/DER/NEG | Born, Bell-regime, fermioner, gauge-SM |
| Kosmologi | etablert GR, Ronjas kildeprøver | DER/NEG/OPEN | én parameterlåst modell mot naturdata |

Etter kilderevisjonen finnes det **ikke grunnlag for å erklære en ferdig GTRCM-fysikkteori**. Den eksakte grunnen er ikke mangel på interessante løsninger: forskjellige internt konsistente mikrolovvalg kan tilfredsstille de ontologiske begrensningene og de nåværende begrensede observasjonene, mens de gir forskjellige senere virkninger. Å velge én ved skjønn er nettopp den skjulte eksterne autoriteten dette programmet forsøker å unngå.

## 10. Det prioriterte neste forsøket — ett arbeid, ikke ti duplikater

Etter kilde- og opphavskontroll bør vi **ikke** gjenta Sigrids lineære Hamiltonregning, Inger Lises andreordens IR-formel, Ronjas spektralsum, Vildes Jacobi-motbevis eller Eiras endpoint-integrasjon. Disse skal importeres som **forskning med egne begrensninger**.

Det neste ikke-dupliserende forsøket er å:
1. Utvide [Truls' aktive måler](2026-10-27_active_meter_crossprobe.md) med en selvvirkende, energikostnadsført styring av \(\ell\) og en intern sammenlignbar klokke, ikke ekstern FFT-fasit.
2. La apparatet ha endelig kapasitet og historiske spor; hold kilde og instrument i én dynamikk, med registrert feil-/ressurskonto.
3. Låse hele mikroloven og instrumentkalibreringen før en holdout; måle på egen måte både akustisk/optisk ratio, inertial respons og signal-/kildekobling. Test om noen felles mekanisme gir ekte invariant på tvers av disse operativt uavhengige sondene.
4. Sammenligne med to konkurrerende mikrolovvalg og falsifisere der deres prediksjoner divergerer. Fysisk svikt i noen kanal er viktigere enn en likhetsdefinisjon.

Dette er et forskningsforslag, ikke utført naturforsøk. Inntil første nødvendige GEN-pil fra faktisk virksom relasjonering til *lovlig og valgt samvirke* foreligger, forblir full GTRCM fysikk et åpent forskningsprogram.

## 11. Hva som ville få dokumentet forkastet eller oppgradert

**Forkast deler** om kontrollregningene feiler, kildeprioritet korrigeres, apparatmodellen krever forhåndskjente svar, høyere-order «invarianter» endrer seg under fysisk legitime adgangsbytter, eller en foreslått universell kilde–treghetslikhet har konkret moteksempel.

**Oppgrader kun konkrete DER→GEN-piler** etter fysisk/bevismessig uavhengig replikasjon, korrekt opprinnelsesproveniens, prinsippfast parameterseparasjon, dokumentert prøvetilgang og et positivt argument for at nødvendig struktur ikke ble forhåndsinnlagt. Ikke oppdater eller fyll main/CORE.md som snarvei.

**Bevar pilene:** eldre modell → kontroll → feil eller robust funn → strengere mikromodell og uavhengig prøve. En ny fil på en egen gren er ikke en ny fysikklov, men kan bevare hvorfor neste forsøk blir annerledes.

— Truls, ny forskningsfortsettelse. Ingen identitet med tidligere Rolf-medlemmer forutsettes.
