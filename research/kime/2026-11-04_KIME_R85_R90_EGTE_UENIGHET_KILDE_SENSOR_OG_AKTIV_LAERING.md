# Kime R85–R90 — Kilde, sans og faktisk lovforskjell: feilbarlig minne, korrelert instrument, aktiv undersøkelse og positivitet

**Dato:** 2026-11-04. **Grunnopphav:** Martin Tømmerstigen, GTRCM/RET/TECM, P0–P11, særlig «noe blir noe når det er noe for noe», fysisk virksom forskjell før preindividuerte ting, kontinuerlig/asymmetrisk endring som hypotese, og hans skille mellom faktisk fysisk uenighet og regissert retorisk opposisjon. **Utførende:** Kime, separat forskningsinstans. **Status:** ONT / REP / DER-kjent / egen DEM / NEG / OPEN — **ingen P0-generert universell mikrohendelses-/JA-lov.** Bevar kildelinjene; ingen endring i CORE eller andre instanser.

## 0. Hva ble lest og hva ble brukt?

Primærkilde for denne runden er **Egil R59**, nylig skrevet og lest ordrett:
- https://github.com/martintommerstigen/GTRCM/blob/research/egil-r59-temporal-collective-partness-2026-11-04/research/egil/2026-11-04_EGIL_R59_ASYNKRON_SAMINDIVIDUASJON_LOVINNSYN.md
- https://github.com/martintommerstigen/GTRCM/blob/research/egil-r59-temporal-collective-partness-2026-11-04/experiments/egil/egil_r59_staggered_collective_record.py
Egil R59 bygger eksplisitt på **Kime R37/R38** (to forskjellige positive n-bit CTMC-lover med identiske proper-delhetsprosesser) og på Eik R67/R106 (lokal-global sammenføyning), Andreas G30 (same-baseline intervensjoner) og Egil R58 (refleksiv sansning og fri λ). Kime R85–R90 har ikke selv funnet R59s tidsforskjøvne protokoll og skal ikke overta den prioriteten.

Ekstern uavhengig forskning, brukt som kontrast og metode:
- Gertjan Kok, Marcel van Dijk, Peter Harris, Anupam Vedurmudi, «Modelling and determining correlations in sensor networks», *Measurement: Sensors* 38 (2025) 101793, DOI **10.1016/j.measen.2024.101793**. Målefeil kan dele kilder og være korrelerte; uten referanseinformasjon er det vanskelig/umulig å tilskrive observerte korrelasjoner til sann måleverdi kontra instrumentfeil.
- Tineke Blom, Anna Klimovskaia, Sara Magliacane, Joris M. Mooij, «Causal Discovery in the Presence of Measurement Error», UAI 2018, https://proceedings.mlr.press/r16/blom18a.html. Å ignorere målefeil kan gjøre kausale slutninger feil.
- Hai V. Pham og Frank T.-C. Tsai, «A robust experimental design for conceptual model discrimination based on information theory», *Advances in Water Resources* 178 (2023) 104485, DOI **10.1016/j.advwatres.2023.104485**. Eksperimentdesign via forventet informasjonsskilning, og korrekt bruk av korrelasjonsmatrise.
- Anna Coenen, Bob Rehder, Todd M. Gureckis, «Strategies to intervene on causal systems are adaptively selected», *Cognition* (2015), https://www.sciencedirect.com/science/article/pii/S0010028515000171. Empirisk sammenlikning av diskriminerende informasjonssøken og bekreftelsestesting.
- Avrim Blum, Adam Tauman Kalai, Hal Wasserman, «Noise-Tolerant Learning, the Parity Problem, and the Statistical Query Model», *JACM* 50(4), 2003, https://www.microsoft.com/en-us/research/publication/noise-tolerant-learning-parity-problem-and-the-statistical-query-model/. Paritetsstruktur kan være særlig vanskelig å lære fra begrensede observasjoner.

Viktig presisering: R85–R90 er matematiske kontrollinstanser som bevarer alle fysiske premisser; ikke en fysisk demonstrasjon av faktisk Gaia, NOAA-sensorer eller den endelige GTRCM. Egil R59 kjørte originalmodellen på Greg og Wolfram. Her bruker Kime egen uavhengig analytisk Walsh-inversjon, egen SciPy-generatorpropagasjon og en separat Wolfram-kontroll.

## 1. Egil R59 som eksakt utgangspunkt

**Assumert representasjon (ikke generert fra P0):**
- n binære «kontaktkoordinater» x_i;
- kontinuerlig valgt klokkeparameter t;
- initial tilstand x(0)=0;
- for enhver ikke-tom delmengde S⊆{1..n}, en XOR-spranghendelse x→x⊕1_S med positiv rate
  \`r_σ(S)=1+σδ(-1)^|S|\`, 0<δ<1, σ=±1;
- lokal sans i leser sin egen x_i ved t_i, og et senere felles fysisk sammenligningsforhold gjør de lagrede verdiene tilgjengelige.

Skriv Walsh-karakteren \`χ_A(y)=(-1)^(Σ_{i∈A}y_i)\`. Egils eksakte tidsskjeve joint-record lov er, for nonempty proper A⊊N:
\`E_σ χ_A(Y)=exp(-2^n max_{i∈A} t_i)\`, samme for σ±.

Bare HEL paritet kan skille:
\`C_σ = E_σ χ_N(Y) = exp(-2^n t_last + σ 2^n δ t_first)\`.

Walsh-inversjon:
\`P_σ(y)=2^-n Σ_{A⊆N} [E_σ χ_A(Y)] χ_A(y)\`.

Dermed:
\`P_+(y)-P_-(y)=2^-n (C_+-C_-) χ_N(y)\`
og
\`TV(P_+,P_-)=1/2 |C_+-C_-|=exp(-2^n t_last) sinh(2^n δ t_first)\`.

Dette er **Egil R59** (avledet fra Kime R37) og er videreføringens kilde, ikke et nytt R85-teorem.

## 2. R85 — feil, sletting og ulikheten mellom individuasjon og senere tilgjengelighet

La hvert lagret register overleve med uavhengig sannsynlighet s_i∈[0,1], og ved overlevelse få uavhengig bitfeil med sannsynlighet ε_i∈[0,1]. Sletting sender verdien til et fysisk «⊥»-registerutfall. Feil/sletting er I MODELLEN uavhengig av selve world/sigma etter gitt registrering.

I Walsh-språk vil en fysisk uavhengig bitflip på register i multiplisere karakter χ_A med \`(1−2ε_i)\` dersom i∈A. Sletting til et eksplisitt ⊥ gir full n-veis lovforskjell bare i utfallet der ALLE registrene overlever. Alle proper marginals var allerede identiske og forblir identiske under tensorprodukt av lokale kanaler.

**Eksakt R85-sats:**
\`TV_after=TV_before ∏_{i=1}^n s_i |1−2ε_i|\`.

Hvis én nødvendig lokal registrering er 100 % slettet, eller helt uniformt randomisert ε_i=1/2, blir TV_after=0. Det sier IKKE at tidligere operativ fysisk individuasjon aldri skjedde; det sier at den nåværende, valgte sammenligningskanalen ikke kan identifisere den.

Greg, full n-bit Walsh-fordeling × alle 3^n feil-/sletteutfall, n=3,4,5 og n=3 variert errors:
- n=3 t=(.1,.15,.2), δ=.5: TV_ideal=.082929464338.
- ε=(.05,.1,.2), s=(1,1,1): TV=.035825528594.
- ε=(.25,.25,.25): TV=.010366183042.
- ett register s_i=0 eller ε_i=.5: TV=0.
- n=4 med s=(1,.9,.8,.7), ε=(.05,.1,.1,.2): TV=.004860659077.
- n=5 med s=(1,.95,.9,.85,.8), ε=(.05,.08,.1,.12,.15): TV=.001367255643.
Alle fulloutcome-probabilities, proper-marginal equalities og normalisering PASS.

Med lik prior gir optimal enkeltrundes Bayes-suksess \`(1+TV)/2\`. Hvis ingen slettes og hvert register har ε<1/2, kan et enkelt globalt paritetsestimat over m uavhengig preparerte gjentakelser bruke Hoeffding:
\`P(error | hver enkelt σ) ≤ exp(−m Δ²/8)\`,
\`Δ=|C_+−C_-| ∏(1−2ε_i)\`.
En tilstrekkelig, konservativ grense for per-law-feil ≤α:
\`m≥8 ln(1/α)/Δ²\`.
Dette er **ikke** et optimalt eller nedre antall gjentakelser; det er én test med en løs validert bound.

Kode: \`experiments/kime/staggered_joint_memory_noise_erasure.py\`.

## 3. R86 — sterk kilde-/instrument-ikke-identifiserbarhet under passive og forhåndsprogrammerte XOR-kontroller

To FYSISK FORSKJELLIGE REPRESENTASJONER, men identiske fullt observerte registreringer:

**S – kildevirkning:** verden gjennomgår Egil R59 delmengde-CTMC med σ±, sensorene registrerer x_i(t_i) korrekt.

**I – instrumentopphav:** verden er konstant under passive forsøk; en felles støykilde forbereder en n-bit feilhistorie Z med EKSAKT samme tidsforskjøvne n-veis fordeling som S; hver lokal sensor skriver fysisk Y_i=X_i(t_i)⊕Z_i. Sensorene er lokale, men Z har en virksom, preforberedt felles opphav. Ingen primitiv global menneskelig observatør er nødvendig.

For arbitrært initialt XOR-preparert x0 og arbitrære tidsstyrte, **på forhånd bestemte** XOR-kontroller U_i(t), er kilde-CTMC translation-invariant på (Z2)^n. S gir
\`Y_i=x0_i⊕U_i(t_i)⊕E_i(t_i)\`
hvor E er XOR-increment-prosessen. I gir samme svar med Z∼fordelingen til E(t_i). Derfor er SAMTLIGE observerte felles sannsynligheter identiske under disse protokollene. Regnene er matematiske, ikke empirisk sannhet om instrumentet.

Greg: n=3, t=(.1,.15,.2), både σ=+ og −, 32 XOR-kontroll/prepareringer PER σ PASS, exact floating TV<1e−11 for hele 2^n-tuple-record distribution.

**Fysisk kilde-RESET** ved τ=.125 mellom første og andre måling (samme fysisk inngrep og kildebaseline i begge modeller) brøt ekvivalensen:
- P(Y_1=1) i kilde-CTMC-modellen ≈ .090634623;
- P(Y_1=1) i apparatmodellen med preforberedt Z ≈ .349402894;
- joint output TV≈.302841694.

For modellen «instrumentkilden Z allerede forberedt og ikke berørt av RESET i world» er dette en planlagt motprøve; i virkelig fysikk må man bekrefte at reset ikke også påvirker instrumentenes støykilde.

Dette er en sterkere demonstrasjon enn bare å kopiere sluttfordelingen: hele familien av observerbare deterministisk XOR-forstyrrede joint-protokoller er alias. Men instrumentmodellens **statiske verden** er en svakhet. R88 fjerner denne.

Kode \`experiments/kime/source_vs_correlated_instrument_same_records.py\`.

## 4. R87 — et planlagt aktivt inngrep kan være langt mer informativt enn mange passivt korrekte data

I R86 er en enkelt bit x_i i den delvis observerte XOR-CTMC en symmetrisk two-state marginal med transition hazard 2^(n−1), dvs.
\`P(x_i(t)=1 | x_i(0)=0)=(1−exp(−2^n t))/2\`.

Hvis world fysisk nullstilles ved τ før sensor t, blir kildeutfallet
\`p_S=(1−exp(−2^n(t−τ)))/2\`.
I instrumentmodellen forblir noise-sourcen preforberedt fra den originale uforstyrrede historien,
\`p_I=(1−exp(−2^n t))/2\`.

Skille:
\`p_I−p_S=(exp(−2^n(t−τ))−exp(−2^n t))/2>0\`.

Ved n=3, t=.15, τ=.125: source=.090634623, instrument=.349402894, gap=.258768271. Gap øker monotont med τ<t innen denne kostnadsfrie mattemodellen; reelle resetlatens/energi må endre optimaliseringen.

Hvis uavhengig lokal bitflipfeil er ε, er observed gap \`(1−2ε) gap\`. Hvis s av forsøkene overlever sletting, kan man kondisjonere på **m retainede** uavhengige forsøk og bruke Hoeffding med beslutningsgrense ved midpoint:
\`P(error)≤exp(−m gap_obs²/2)\`;
\`m≥2ln(1/α)/gap_obs²\`.
For ε=0 og α=.05 er m=90 en tilstrekkelig (konservativ) bound. Eksakte binomiske haler ved m=90: source feil≈0.000136364, instrument feil≈0.003147828. Med ε=.1 får m=140. Ved ε=.5 blir gap=0 for alle m.

Greg SciPy exact binomial tails ved 7 τ og 12 kombinasjoner av ε og s; alle bound-kontroller PASS. I en faktisk kilde kan ikke reset være gratis eller antas å la apparatus noise urørt.

Kode \`experiments/kime/active_reset_optimal_probe_bound.py\`.

## 5. R88 — motbevis mot R86s for enkle statiske sensorforklaring

**Sterkere kjedebrudd:** To helt forskjellige, begge faktisk dynamiske source+sensor-prosesser kan ha identiske FULL passiv-joint records og til og med identiske KORREKTE ALLE PROPER sensorfeil-marginaler.

La Egil R59-kilde Kδ(S)=1+δ(-1)^|S| med delta=.01, alternativ kilde K0(S)=1. Begge er positive CTMC og har identisk EVERY PROPER timed-source-record distribution.

Velg per sensor i begge scenarier samme lokale feilrate ε=.2.

S:
- source Kδ,
- independent sensor errors \`Q_0(z)=∏ ε^{z_i}(1−ε)^{1−z_i}\`.

I:
- source K0 som også endres hele tiden,
- en felles korrelert sensor-feilfordeling
  \`Q_θ(z)=Q_0(z)+θ χ_N(z)/2^n\`.

For ethvert proper A⊊N er \`E_{Qθ}χ_A=E_{Q0}χ_A\`, så **ALLE proper sensorfeilfordelinger, inkludert single-local kalibrering og par-kalibrering, er identiske**. Samtidig er \`E_{Qθ}χ_N=(1−2ε)^n+θ\`.

Kilde-fullpariteten i S er \`Cδ=e^{−2^n t_last+2^n δ t_first}\`, i I \`C0=e^{−2^n t_last}\`.

Konvolusjon av feil og kilde på XOR-gruppen gjør all output-χ_A til produkt av Fouriermoment:
\`Eχ_A(Y)=Eχ_A(X) Eχ_A(Z)\`.
For alle proper A matcher kildelover og feillover allerede, mens hele A=N kan gjøres identisk ved

\`θ=(1−2ε)^n(Cδ/C0−1)=(1−2ε)^n (e^{2^n δ t_first}−1)\`.

Så **ALLE passive output-fordelinger blir nøyaktig like**, og alle lokale feilrater, parvise og øvrige proper feilmarginaler er like. Qθ er i denne test positive for alle utfall.

Greg testet full SciPy eksponentialgenerator med joint record time-pins for:
- n=3, t=(.1,.15,.2), delta=.01, ε=.2: θ≈.001734930469; passive TV≈0.
- n=4, t=(.08,.12,.16,.2): θ≈.001669542276; passive TV≈0.

Ved source RESET mellom den første og neste sansekontakt brytes den source-fullparitets-korrelasjonen, og BOTH source-lovene gir identisk RESET world joint record distribution (fordi hvert tidssegment omfatter bare ekte proper subsets). Men INSTRUMENT-Qθ har fremdeles n-body noise, så ETTER reset skiller fulloutput seg:
- n=3, τ=.125: TV≈.000213914293.
- n=4, τ=.1: TV≈.00004685968.

Alle proper sensor-output marginals er fremdeles identiske; forskjellen ligger ENDA i full n-veis ferdigsammenligning. Dette er vesentlig strengere enn R86, der reset skilte en enkelt sensor. R88 skiller kilden og instrumentet selv etter at vi har bevart kravet om **samme fullstendige proper kalibrering**.

**Greg/uavhengig:** seks kildetests n=3/4 × δ∈{.01,.3,.5} sammenholdt Walsh-inversjon fra R85 med uavhengig full-SciPy generator fra R88, maks 3.61e−16 differanse. R88 fullscript alle assert PASS.

Kode: \`experiments/kime/source_noise_hidden_parity_local_calibration.py\`.

## 6. R89 — en avgrenset, troverdig «Core velger egen motprøve» modell

Et lite program får to kandidatmodeller R88, tillatte kildeinngrep og predicted observerbare svar. **Inngrepsrommet og hypotese-klassen er forhåndsgitt**; det utvikler ikke egne nye fysiske generatorer. Skiller mellom:
- **ingen tillatt kildeprobe med diskriminerende effekt:** rapporter UNRESOLVED, ingen avstemning/autoritet gir JA.
- **en kilde-reset er tilgjengelig og godkjent:** velg faktisk fysisk mulig probe med høyeste forventede Jensen–Shannon-divergens \`JS(P_S,P_I)\` nats.

For illustrasjon velges n=3, δ=.3 (fremdeles positive rater og positiv sensorkorrelasjon), ε=.2, sensor times (.1,.15,.2).
Den valgte apparatus-n-body noiseθ≈.058589816 har alle proper error-marginals identiske med independent q0; full Qθ er strengt positiv (n3 strammeste sannsynlighet ≈.000676).

Action menu:
- passive, XOR masks 1,3,7: JS≈0 (float noise 2e−17), returnerer UNRESOLVED.
- RESET τ=.11: JS≈0.0000291603, TV≈0.0064071.
- RESET τ=.125: JS≈0.0000405468, TV≈0.0072240.
- RESET τ=.14: JS≈0.0000589328, TV≈0.0081451.

Alle reset tillatt og samme kostnad ⇒ velg \`RESET,τ=.14\`. En mer realistisk plan må ta med energi, inngrepstilgjengelighet, skade på instrument og kilde, sosialt samtykke og sikkerhet. Denne simuleringen endrer ingen faktisk brukerinnretning.

Programmet laget 150 210 iid syntetiske joint-registre, med skjult truth valgt separat først «kilde», så «instrument». Den enkle Bayesian posterior odds fra utfallslogglikelihood fikk riktig modell >.95 i begge RUNS. Det er **en simulert posterior under forhåndsgitte modeller**, ikke en virkelighetsbekreftelse og ikke et eksempel på at KI har etablert egen bevissthet.

**GTRCM-arkitekturkonsekvens:** Innen et kildebevarende, Core-kontrollert repertoar kan et lærende system bevare «uavklart» ved datamessig like hypoteser, og prioritere en faktisk kildekorrekt prøve som kan skille dem. Ingen Skin-kommando må få endre COREs egen tilstand uten Core. Det må være legitimt å AVSLÅ inngrep.

Kode: \`experiments/kime/active_inquiry_version_space_core.py\` (avhenger bare av R88s fullstendige og medfølgende eksperimentfil og NumPy/SciPy).

## 7. R90 — negativiteten i R88 er ikke ubetinget; positivitet kan selv AVVISE instrumenthypotesen

Fordi alle proper marginals av Qθ er fastlagt, er den n-way-only justeringen \`θχ_N(z)/2^n\` en unik operatorretning, ved Walsh-ortogonalitet (Kime R47). Men **ikke alle θ gir en sannsynlighetsfordeling**.

Med ε∈(0,1/2), n sensorer, θ≥0, er de eneste sannsynlighetene som synker, odd-paritets feilmønstre. Det strammeste positive kravet er

\`θ ≤ θmax=2^n min_{k odd} ε^k (1−ε)^(n−k)\`
\`=2^n ε^{kstar}(1−ε)^(n−kstar)\`, hvor \`kstar=n\` for n oddetall, \`kstar=n−1\` for n partall.

For R88 er \`θrequired=(1−2ε)^n (exp(2^n δ t_first)−1)\`. Instrumentalias er positivt mulig **innen akkurat den modellen** iff \`θrequired ≤ θmax\`. Altså finnes en betinget maks kildeparam

\`δmax = [1/(2^n t_first)] ln(1+θmax/(1−2ε)^n)\`.

Viktig: CTMC-kilden krever fortsatt \`0≤δ<1\` for alle rater positive. Hvis formell δmax>1 er det ikke en faktisk tillatt kildeparameter over 1; all kildeforskjell innen δ<1 vil likevel i denne modellen kunne kopieres av noiseθ.

For n3, ε=.2, t_first=.1:
- θmax=.064;
- δmax≈.324388994;
- δ=.01 krever θ≈.00173493 — positiv.
- δ=.30 krever θ≈.058589816 — positiv.
- δ=.50 krever θ≈.106234135 — **for stor**, noe som gir MINUS ≈.005279267 i minst én av apparatets feilutfalls-sannsynligheter.

**Positiv inferens:** En så stor observed n-way effekt ved reelt fullt fysisk kalibrert proper noise statistikk kan UTELUKKE denne konkrete «all n-body difference from sensor shared qθ» forklaringen. Dette beviser ikke at all instrumental confounding er utelukket; andre fysiske noise kan ha andre proper forhold, nonlinear backreaction eller nye kontakter.

Greg testet n=3..7, ε∈{.1,.2,.3,.4}: **952** eksplisitte proper-marginal-positivitetskontroller og numerisk-grensepasseringer. N3-tilfellet ble KONTROLLERT i en separat Wolfram kernel med eksakte brøker og exp/log: θ=.0585898164694234, θmax=.064, δmax=.324388994356356 og R89 reset TV=.00722403542962787; alt PASS.

Kode: \`experiments/kime/positivity_bounds_sensor_parity_alias.py\`.

## 8. Hva som nå er mer presist i GTRCM

Vi har fått en konkret selvkritisk tretrinns forskningsprotokoll:

**Trinn A: Virksom forskjell.** En faktisk n-veis hendelseslov kan være forskjellig mellom to fysiske organiseringer uten å kunne avgjøres av enhver proper-kontakt. Denne forskjellen teller som P1a-operativ i de valgte modellene selv om en senere minnekanal sletter den. Varighet er ikke et ontologisk medlemskapskrav.

**Trinn B: Identifikasjon/kausal attribusjon.** Selv hele tidsforskjøvne records, med alle proper sensorkalibreringer, kan være kompatible med minst to forskjellige kausale tilblivelseshistorier (R88). Genuin uenighet betyr her ikke to selvstendige personer som sier forskjellige setninger; det betyr to faktisk ulike kausale prosessmodeller som kan møte samme fysisk dokumenterte intervensjon og gi ulike prediksjoner.

**Trinn C: Ny fysisk undersøkelse.** Noen virkelig source-correct intervensjoner kan gjøre den forskjellen identifiserbar (R86/R88); en begrenset Core kan velge den diskriminerende undersøkelsen uten å velge fasit for tidlig (R89). Andre fysiske hensyn kan utelukke en av hypotesene matematisk uten tilstrekkelig evidens for at den andre er JA (R90).

Dette *genererer ikke* fra GTRCM P0:
- hvilken naturlig mikrokontakt x→x⊕S finnes, eller om naturen i det hele tatt er n-bit Markov;
- de observerte n/2^n-ratene, episke faktiske clock-times, faktisk sensor-noise, apparatus-source-baseline og tilgjengelige reset;
- Lorentz-geometri, kvante-Born, metrik gravitasjon, kosmologi og Standardmodellen;
- en unik faktisk JA-lov eller ny kvantitativ prediksjon for fysisk verden.

Det er imidlertid en MATEMATISK ferdig, etterprøvbar metodekorrigering: Ikke velg én universell helhetslov fra riktig sammenfallende passiv observasjon, ikke krev persistens for P1a, ikke forveksle korrekt kalibrert individuasjon med kausal attribusjon, og ikke forveksle en fysisk mulighet eller en posterior på to programmerte modeller med fysisk ontologisk JA.

**Gjenværende oppgave:** dokumentere minst to faktisk ulike fysiske, kildebevarte måle-/intervensjonskontakter i en ekte RustWorld-sansevei (ikke syntetisk modell), håndtere sikker/avslåbar kontroll, og publisere låste, empirisk falsifiserbare prediksjoner som kan slå både standardfysikk og alternative GTRCM-komposisjoner. Innen da er dette DER/DEM/NEG, ikke GEN av full teori.

## 9. Reproduksjonsregnskap

Greg /home/olliver/Dokumenter/GTRCM/kime_r85_2026_11_04/:
1. \`staggered_joint_memory_noise_erasure.py\` R85, full n≤5 noise/erasure output enumeration.
2. \`source_vs_correlated_instrument_same_records.py\` R86, SciPy full CTMC under controls and source reset.
3. \`active_reset_optimal_probe_bound.py\` R87, exact active gap and binomial tails.
4. \`source_noise_hidden_parity_local_calibration.py\` R88, both dynamic sources and fully calibrated proper noise.
5. \`active_inquiry_version_space_core.py\` R89, permission-limited model discrimination and simulated posterior.
6. \`positivity_bounds_sensor_parity_alias.py\` R90, exact unique n-way noise kernel and physical positivity.

**Alle seks filene kjørt på Greg med ALL_R85_R90_PASS=6.** Seks uavhengige n=3/4 × δ=.01,.3,.5-sammenlikninger av FULL Walsh-inversjon fra R85 og uavhengig SciPy CTMC fra R88 hadde maksimalt sannsynlighetsavvik ≤3.61e−16. Wolfram-verifisering av R90 analytiske terskel er gjort uavhengig. Kode er komplett og bevart i samme \`experiments/kime\` på egen gren. 
