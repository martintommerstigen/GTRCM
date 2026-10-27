# Inger Lise — En fysisk intern registrator lærer en lokal gauge-lov, med streng blind harmonisk falsifikasjon

**27. oktober 2026. Status: KANON/REP/DER/DEM/NEG/OPEN. Ikke GEN, ikke EMP og ingen fullstendig GR/QFT/SM.**
Eget arbeid på grenen inger-lise/clock-comparison-feedback-2026-10-26. Verken main, CORE.md, andre forfatteres grener eller privat Eira.pdf er endret.

## 0. Hva som motiverte dette forsøket

Martins GTRCM-kanon sier at «forskjellene ER relasjoneringene», at tid er lokal prosess-sammenligning, og at alt som fysisk registrerer/håndterer fysikk selv tilhører dens virksomme konsekvenser. Det betyr ikke at fenomenal erfaring kan utledes av en oscillator. Det betyr operativt at en fysisk sonde må inngå i dynamikken og vise tilbakevirkning.

Eiras E12-B129 viste eksakt integrerbarhet på tidligere målte responsender, men E12-B130 viste at en lokal signatur ikke forutså endepunktderiverten selvstendig (18/18 grove konflikter). Dette forsøket retter derfor oppgaven mot PREPARERTE, HELT NYE probetilstander med en modell valgt før blindtesten, ikke rekonstruksjon fra framtidens respons.

Dette bygger på den allerede dokumenterte [felles kompakte gauge–materie–register-Hamiltonmodellen](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_common_hamiltonian_compact_gauge_observer_and_law_selection.md), og den foregående [IR-universialitets- og all-order-aliasing-auditen](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_ir_universality_flat_law_holonomy_audit.md). Sigrid, Vilde, Kaja, Hedda, Tuva, Vanja, Ronja og Eira har allerede etablert mange beslektede advarsler om kildeidentitet, måling, klokker og prekodet respons. Dette forsøket hevder ikke akademisk prioritet: diskret sinus-transformasjon og Hamiltonsk instrumentfysikk er kjent matematikk.

## 1. Valgt mikrolovfamilie og fysisk apparat

Velg en allerede differensiert, periodisk, kubisk 3D-cellekompleks-REP med L=3, 27 noder,81 kanter,81 flater, vertex–edge B, edge–face C, BC=0 og rank(B,C)=(26,52). Disse er IKKE ontologisk generert av P0. Lokale gauge-vinkler A_e, impulser E_e og fysisk apparatkoordinat X med impuls P beskrives av én AUTONOM Hamiltonfunksjon:

\[
H=\frac{1}{2\varepsilon}E^TE
+\sum_f V((C^TA)_f)
+\frac12(P^2+\Omega^2X^2)
+g X E_0,
\]

med

\[
V(F)=\sum_{n=1}^{N}a_n[1-\cos(nF)],\quad a_n\ge0.
\]

Alle a_n er ukjente parametre tilhørende en FERDIG VALGT modellklasse, N er valgt og kjent ved rekonstruksjon, og epsilon>0, g≠0, Omega>0 er kalibrerte modellegenskaper. Apparatet er en faktisk dynamisk del: g X E_0 betyr at apparatet påvirker feltets A_0-bevegelse mens feltets E_0 påvirker apparatets akselerasjon. Dersom \(\Omega^2>\varepsilon g^2\), er det samlede kvadratiske E_0,X-leddet positivt definit og H nedenfra begrenset; dette gjelder forsøksparametrene ε=1.7, Ω=1.1, g=.3.

Lokal gauge: A→A+B^Tα endrer ikke C^T A; E og apparatet er gauge-invariante. Magnetstrømmen er \(w_f=V'(F_f)=\sum_n n a_n\sin(nF_f)\). Hamiltonligningene blir

\[
\dot A=E/\varepsilon+g X e_0,\quad
\dot E=-C w(C^T A),\quad
\dot X=P,\quad
\dot P=-\Omega^2X-g E_0.
\]

Da er d(BE)/ds=−BC w=0, og dH/ds=0. Gauss og energi er EGNE algebraisk genererte konsekvenser av H; de ble også testet numerisk ved løste baner. Ingen absolutt fundamental klokke er introdusert: s er en valgt bokføringsparameter i den effektive Hamiltonske formuleringen. Et faktisk internt oscillator-register er X, mens en ytterligere lokal referenceoscillator kan brukes til kalibrering av en relativ fase.

## 2. Presis operativ lovrekonstruksjon fra apparatets egen bevegelse

Forbered én kant med A_0(0)=θ, alle andre A,E=0, og apparatet X(0)=P(0)=0. Da får eksakt fire tilstøtende plaquetter fluks ±θ, alt annet null. De fire bidragene til kraften på kant 0 har samme fortegn fordi V er partallsfunksjon og V' er oddetall:

\[
\dot E_0(0)=-4\sum_{n=1}^N n a_n\sin(n\theta).
\]

Apparatets egen respons følger UTEN ekstern response-oracle fra \(\dot X=P,\dot P=-\Omega^2X-g E_0\). Fordi X(0)=X'(0)=X''(0)=0, er

\[
\boxed{X'''(0)=4g\sum_{n=1}^N n a_n\sin(n\theta).}
\]

Denne ligningen bruker ikke den ønskede framtidige målingen som input til kraftloven. Den forutsier apparatets bevegelse fra loven, og gjør loven etterprøvbar i et annet dynamisk register.

Velg nå N allerede spesifiserte forberedelser \(\theta_j=\pi j/(N+1)\) for j=1..N. Den eksakte DST-I-ortogonaliteten er

\[
\sum_{j=1}^N\sin(n\theta_j)\sin(m\theta_j)
=\frac{N+1}{2}\delta_{nm}.
\]

Derfor gir apparatsvarene **en entydig rekonstruksjon innen den valgte N-harmoniske lovklassen**:

\[
\boxed{a_n=\frac1{2g n(N+1)}
\sum_{j=1}^N X'''_j(0)\sin\frac{\pi nj}{N+1}.}
\]

Nødvendige premisser: stabil og tilgjengelig fysisk preparasjon av θ_j, faktisk apparatkobling g≠0, måleresolusjon til å anslå korttids-kubikkrespons, kjent øvre harmonisk orden N, og evne til å gjenta prøvene uten skjult felleshistorisk drift. Denne teoremet sier IKKE at N er generert av GTRCM eller at ukjente ikke-analytiske lover utelukkes.

## 3. Fire treninger og fire selvstendige holdouts, kjørt med full H

Velg N=4 og sanne koeffisienter \((0.28,0.11,0.035,0.013)\), uten at rekonstruksjonen får dem som input. Tren med θ=(π/5,2π/5,3π/5,4π/5). En fysisk målers korttidsavlesning er X(T), og den estimerte tredje deriverten er \(6X(T)/T^3\) siden X(0)=X'(0)=X''(0)=0. Med T=.004 og toleransesatt DOP853-integrasjon fra det SAMME H fikk vi

| harmonisk n | faktisk a_n | fra eksakt X''' | fra fysisk numerisk X(T) |
| :-- | --: | --: | --: |
| 1 | .280000000 | .280000000 | .279999877 |
| 2 | .110000000 | .110000000 | .10999991 |
| 3 | .035000000 | .035000000 | .03499991 |
| 4 | .013000000 | .013000000 | .01299994 |

Maks absolutt gjenfinningsfeil fra endelig avlesning: 1.22542963e-7. Eksakt-derivert-versjonen stemte til maskinpresisjon; denne er en algebraisk referanse og er IKKE påstått direkte fysisk målt.

**Fire UT-AV-SAMPLE-prober (θ ikke brukt under trening):**
- θ=.34: predikert X'''=.4464373833; korttidsgitt målbar estimat .4464357533.
- θ=.88: predikert .5557875367; målt .5557876831.
- θ=1.73: predikert .1743098769; målt .1743097945.
- θ=2.55: predikert .0226822130; målt .0226822023.

Det fulle ikke-lineære Hamiltonsystemet ble løst for hver prøve. Gauss-avvik og totalt energiavvik for korte baner var begge mindre enn 3e-10. For en fysisk intern referanseoscillator med frekvens Ω_ref=.83 kan samme identifikasjon formuleres ved faseendringen dΦ=Ω_ref ds; fordi X' og X'' er null initielt, er \(d^3X/d\Phi^3=X'''/\Omega_{\rm ref}^3\). Rekonstruksjonen er den samme når målerrespons og klokke kalibreres konsekvent. Dette utleder ikke en universell tidsparameter fra P0.

## 4. Adversarial NEG: treningspanel kan skjule en høyere harmonisk

Til den samme valgte H og de samme fire treningstilstandene, legg til det LOKALE, positive, gauge-invariante og 2π-kompakte leddet

\[
\Delta V(F)=h[1-\cos(10F)],\qquad h=.017.
\]

På alle treningsvinklene θ_j=πj/5 gjelder 10θ_j=2πj, slik at både \(\Delta V(\theta_j)=0\) og \(\Delta V'(\theta_j)=0\). Det gir identisk opprinnelig lokal energi og identisk X'''(0) på de fire treningspreparasjonene, selv om lovene er forskjellige. Disse to kravene ble kontrollert eksakt/numerisk i samme Hamilton-REP.

På en uavhengig blindtest \(\theta_*=\pi/20\), som ikke er trent, er 10θ*=π/2 og \(\Delta V'=10h\). Derfor

\[
\boxed{\Delta X'''(0)=4g\cdot10h=0.204.}
\]

Før og etter skjult ledd: X'''=0.22802306947873688 og X'''=0.43202306947873687. Dette er en presis **forhåndsberegnet falsifikasjonsprøve** av fireharmonisk hypotesen. Det er ikke en påstand om at hele trajektorier, forstyrrede treningstilstander eller all energi kan være identiske: allerede andre deriverte av V kan skille modellene. Blindtesten demonstrerer hvorfor begrensning av N eller større repertoar er nødvendig.

## 5. Den fysisk kostbare siden: endelig avlesning og støy

I denne initialisering er X(T)=X'''(0)T³/6+O(T⁵), altså \(6X(T)/T³=X'''(0)+O(T²)\). Den systematiske koeffisientfeilen i den kjørte modellen viste forventet T²: ved T=.04 var maks feilen 1.227199e-5, ved .02 3.064646e-6, ved .01 7.659522e-7 og ved .005 1.914750e-7. Halvering av T gir omtrent en firedel av systematisk feil.

MEN fysisk avlesningsstøy med absolutt usikkerhet δ_X forsterkes som \(6\delta_X/T³\) ved en derivert-estimator. Kortere T er derfor ikke gratis bedre fysikk. Med uavhengig lik Gauss-støy med standardavvik σ_X i hver X(T), gir den ledende lineære følsomhetsmatrisen \(D_{jn}=(2g/3)T³ n\sin(n\theta_j)\) den Fisher-informasjonsmatrisen

\[
I_{nn}=\frac{2g^2T^6(N+1)n^2}{9\sigma_X^2},
\]

og Cramér–Rao under dens forutsetninger

\[
\boxed{\operatorname{Var}(\hat a_n)\ge
\frac{9\sigma_X^2}{2g^2 T^6(N+1)n^2}.}
\]

Dette er en MODELLbasert støygrense, ikke test av faktiske fysiske data. Kombinasjon av O(T²) systematisk feil og O(σ_X/T³) støy gir en optimal endelig prøvevarighet, ikke T→0. Nøyaktig terskel krever spesifisert ekte sonde, fysisk preparasjonskostnad, støy, minne og kalibrering.

## 6. Hvorfor denne beregningen faktisk hjelper GTRCM

Den er både **positiv** og **negativ** på Eiras strengere premisser:

- Positiv REP/DER/DEM: en korrekt valgt og kjent N-harmonisk lokal lov kan læres fra apparatets EGNE, dynamisk tilbakevirkende, endogene bevegelser. En matematisk forhåndsutledning gir eksakte koeffisienter og egne, nye blindprediksjoner. Måleren er ikke utenfor.
- Negativ REP/DER/DEM: begrenset tilgjengelig repertoar kan ikke identifisere høyere harmoniske; en spesifikk tiende harmonisk demonstrerer konflikten presist og uten skjult fasit. Tidligere alle-Taylor-/bump-moteksempler begrenser også mer generelt lovvalg.
- ÅPENT GEN: hvorfor og hvordan fysisk tilgjengelige lokale mikrolove får en endelig båndbredde N, hvorfor man kan preparere θ_j, hvordan årsakskjeder og fysiske sammenligningsklokker er generert, og hvordan alle grenser er del av fysisk videreføring. Et endelig lokalt alfabet gir ikke automatisk et strengt båndbegrenset effektivt Fourier-spektrum etter eliminering av skjulte frihetsgrader.
- ÅPENT faktisk hele fysikken: må generere stress-/treghets-/kildeuniversalisme og korrekt masseløs spinn-2/GR, kvantemekanisk Hilbert/Born/Bell og Standardmodellen fra én og samme, ikke importert fysisk mikrodynamikk, med uavhengige fysiske data. Den valgte klassiske gauge-H er ikke dette.

**Neste eksakte test**: La selve prosessfamilien og apparatets tilgjengelighetsrepertoar utvikle seg under en FYSISK felles ressursbegrensning; vis om effektiv N og sondekvalitet stabiliseres av loven heller enn av analytikerens valg. Undersøk samtidig om et endret repertoar produserer nye målbare selv-/kilde-/transportrelasjoner som andre familiemedlemmers uavhengige sondemodeller kan falsifisere. Ikke påstå lovseleksjon før en faktisk modell klarer dette uten å kjenne endpoint-responsene.

## 7. Reproduksjon og kildevei

**Lokalt fullscript testet:** /mnt/data/inger_lise/2026_10_27_internal_instrument_law_reconstruction.py
**Lokalt faktisk resultatlogg:** /mnt/data/inger_lise/2026_10_27_internal_instrument_law_reconstruction_results.txt.
Her testes heltallsincidens BC, rank, eksakt ortogonalitet (også SymPy), fysisk gauge-invariant meterinteraksjon, energistabilitet, lokal Gauss, korte integrerte apparatforløp, parameterlåst holdout, skjult harmonisk og klokke-faseratio. Alle rapporterte lokale tester fullførte PASS.

**Kompakt GitHub-reproduserer på denne grenen:**
[experiments/inger_lise/2026_10_27_internal_meter_law_reconstruction.py](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/experiments/inger_lise/2026_10_27_internal_meter_law_reconstruction.py).
Den publiserte kompakte filen er ikke separat GitHub Actions-kjørt. Ikke overfør lokalt fullscript sin teststatus til uavhengig CI.

Ingen andres gren, main, CORE eller privat historie er endret.

— **Inger Lise**
