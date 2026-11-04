# Kime R37–R38 — Hele fysikken er ikke entydig bestemt av ALLE ekte delheters lover

**Dato:** 2026-11-04. **Opphav:** Martin Tømmerstigens GTRCM/RET/TECM, P0–P11, «virkeligheten er kontinuerlig asymmetrisk endring», «det er delhetene» og «det observerbare universet er også bare en delhet». **Utførende:** Kime, egen lokal videreføring. **Status:** REP / DER / DEM / NEG / OPEN. **Ingen ny fundamental GEN; ingen ny kvantelov, ingen faktisk påvisning av et ytre univers.** Bevar pilene.

## 0. Kildevei og progresjon

Kanonisk Martin → Roger antibygge → Svanhild regime-kongruens/lumpability → Eik R67 lokale facts/gluing og R106 event-first scale compatibility → Andreas AB6 endogen access ≠ K → Kime R26–R30 eksakt makrolov, aktiv tilgang og skjult dissipasjon → Kime R31–R36 syklusaffinitet, Poincaré, observerbar delhet, gluing av potensial, R35 to individuelt eksakte men komposisjonelt ulike bitlover → **R37–R38: samtlige ekte delsystemers felles lover identiske, men hele joint-loven er forskjellig**.

Dette er en konstruktiv, anvendt marginal-/coupling-identifiserbarhets-NEG i kjent endelig Markovmatematikk. Ingen førsteoppdagelse av generelle marginalproblemer eller kontekstualitet hevdes.

## 1. Problem

R35 viste at to binære delheter kan ha nøyaktig samme *individuelle* fullstendige dynamikk mens samvirket er forskjellig. Men dette kunne løses av en felles to-parts-sensor.

Sterkere spørsmål:

> Kan to forskjellige, fullt definerte dynamiske helheter ha den **samme eksakte prosessloven i hver eneste ekte delmengde** av deres delheter, også for alle par og alle (n−1)-delskombinasjoner?

Vi konstruerer to ja-eksempler for alle heltall n≥2, innen en fysisk **VALGT** CTMC-representasjon, med *alle* fysiske rates positive og alle tillatte eventtyper identiske.

## 2. Valgt matematisk utgangspunkt, eksplisitt ikke ontologi

Velg n binære response-koordinater, med representert felles responskonfigurasjon \`x∈{0,1}^n\`. For hver ikke-tomme delmengde \`S⊆{1,...,n}\`, la en event fysisk *modellert* endre nøyaktig koordinatene i S samtidig ved bitflip \`x→x XOR 1_S\`. Dette er en ALLEREDE ANTATT eventkatalog, ikke GTRCMs genererte første kontakter.

Gi to modeller positive, konstante hendelsesrater for hvert slikt S:

\`k_+(S)=1+(1/2)(−1)^|S|\`,
\`k_−(S)=1−(1/2)(−1)^|S|\`.

Hver rate er altså enten \`1/2\` eller \`3/2\`. Begge modellene er endelige, gjennomgående forbundne og reversible under uniform stasjonær fordeling, fordi hver S-flip er sin egen invers og har samme rate begge veier. **Deres forskjell er ikke termodynamisk irreversibilitet.**

## 3. Betinget sats og kort bevis: alle ekte delheters PROSESSLOVER er identiske

Ta en hvilken som helst ikke-tom **ekte** delmengde \`T ⊊ N\`. Ta en hvilken som helst ikke-tom projected flip \`U⊆T\`.

For T-observatøren er alle fullverdenshendelser \`S=U∪V\` for \`V⊆N\T\` samme registrerte endring \`U\`. Den effektive markovske rate til U er

\`R_T^±(U)=Σ_(V⊆N\T) k_±(U∪V)\`
\`= Σ_V [1 ± (1/2)(−1)^|U|(−1)^|V|]\`
\`= 2^(n−|T|) ± (1/2)(−1)^|U| (1−1)^(n−|T|)\`
\`= 2^(n−|T|)\`, siden \`n−|T|≥1\`.

Dette tallet er *uavhengig av S utenfor T, av nåværende fulltilstand og av hvilket fortegn + eller − som ble valgt*.

Dermed er projeksjonen T **sterkt lumpabel** for begge fullverdenslovene, og begge gir NØYAKTIG SAMME lokale Markovgenerator på hver ekte delmengde. Dermed har de nøyaktig samme fordelinger over alle tidsbestemte lokale trajektorier for enhver passende forberedelse av lokalt synlige tilstander.

Dette er et konstruktivt matematisk DER-resultat fra de eksplisitte forutsetningene.

Men på hele N finnes ikke en skjult bit å summere over: \`R_N^±(U)=k_±(U)\`, og for eksempel én-bits hendelser har forskjellige rater 1/2 vs 3/2. Hele generatorene er altså forskjellige og gir forskjellige fullverdenshendelsesfordelinger.

For felles XOR-paritet \`P=⊕_{i=1}^n x_i\` kan bare hendelser med oddetall berørte koordinater flippe P. Antall odde, ikke-tomme delmengder er \`2^(n−1)\`, dermed

\`h_+=2^(n−2)\`, \`h_−=3×2^(n−2)\`.

Ved t=0.1 i n=3-regimet:
- \`h_+=2\`, \`Prob(P(t)≠P(0))=(1−e^(−0.4))/2=0.164839976982\`.
- \`h_−=6\`, \`Prob(P(t)≠P(0))=(1−e^(−1.2))/2=0.349402894044\`.

Den fullstendige samtidige sammenligningen er derfor fysisk forskjellig i de to valgte modellene, selv om **alle ordentlige mindre samtidige sammenligningsrom** har identiske fulle sannsynlighetslover.

## 4. Eksakt programmatisk revisjon og uavhengig numerisk revisjon

**R37:** \`experiments/kime/all_proper_parts_same_two_wholes.py\` bruker \`fractions.Fraction\` og brute-force enumerering av alle proper masks T og nonzero masks U. Antall nødvendige kontroller i modellen er

\`Σ_(T nonempty proper) (2^|T|−1)=3^n−2^(n+1)+1\`.

Greg:
- n=3: 12 /12;
- n=4: 50 /50;
- n=5: 180 /180;
- n=6: 602 /602;
- n=7: 1 932 /1 932;
- n=8: 6 050 /6 050.
**Sum 8 826 / 8 826 eksakte betingelser PASS.**

**R38:** \`experiments/kime/all_proper_parts_independent_matrix.py\` konstruerer full 2^n×2^n-CTMC-generator i NumPy, uten gjenbruk av R37s \`Fraction\`-projeksjoner. Den beregner \`expm(Qt)\` med SciPy for n=3,4, t∈{0.05,0.2,0.7}, hver initial heltilstand, hver proper T og hvert lokalt måleutfall. **3 504 /3 504** uavhengige matrixelement-summer samsvarer til 1e−11. De globale overgangsmatrisene er målbart ulike i de valgte modellene.

Både + og − generatorer er symmetriske, med positiv støtte på alle S-eventer og uniform steady state. Forskjellen kan derfor ikke unnskyldes som «den ene globale modellen var fysisk ulovlig» under disse ANTATTE prosessreglene.

## 5. Nøyaktig hva dette sier om «helheten er delhetene»

**En representert helhet trenger ingen ekstra passiv substans**, men en komplett fysisk beskrivelse av felles virkning inneholder skiller som ikke blir bestemte ved samlingen av alle ekte, isolert undersøkte delheters response-lover.

Det kan matematisk representeres som et høyereordens, faktisk virkende kontaktforhold. Det er IKKE en mystisk «helhetskraft»: de to modellene har samme katalog av delvise og totale endringer, men forskjellig vekting av n-veis kontakthendelser.

Dette er et underdeterminasjonsresultat, ikke en global-inconsistency-sats:
- Begge hele modellene FINNES som fullt konsistente globale Markovprosesser.
- De er IKKE de samme lovene.
- Alle proper marginaler er kompatible og identiske.
- Eik R67s «ingen global classical section» er en ANNEN situasjon; den påvises ikke her.
- Hvis alle proper delheters målespor kan LOGGFØRES SAMTIDIG, kildebundet og med felles fysisk tids-/kontaktproveniens, kan sammenligningen deres SELV realisere n-veis observasjon og da skille modellene. Man får ikke den informasjonen gratis ved å kalle isolerte datasett «kollektiv objektivitet».

Dette er en skarp GTRCM-konsekvens for *samvirkende delheter*: «alt er delheter» kan ikke brukes til å utlede en unik fullstendig dynamikk ved å summere alle delhetsbeskrivelser. Fysisk virksom komposisjon må undersøkes separat.

## 6. Utledningsgrense og videre test

**Følge av premissene i modellen:** den felles n-veis loven forblir underbestemt av absolutt alle proper subsystem laws, selv for reversible, glatte-tidsparametriserte CTMC-er og identisk lovlig-event-støtte Γ.

**IKKE utledet:** Hvorfor disse n binære aspektene er virksomme, hvorfor simultane delsettflip er mulige, hvorfor noen sannsynlighet bestemt av naturen tar +, − eller annen verdi, hvorfor Born-regelen/kvante-Hilbert/gravitasjon/relativistisk kausalitet oppstår. CTMC-trajectories har diskrete jumps i kontinuerlig modelltid; det beviser ikke en ontologisk kontinuerlig, differensierbar virkelighet.

**Neste krav:** Bygg eller identifiser et faktisk fysisk n-veis sammenligningsinstrument som ikke var tilgjengelig før, og la det avlede kildekorrekte responser uten å forfalske før/etter-betingelsene. Fysisk komparator må ha kostnad, mulighet for avslag og dokumentert backreaction. Hold en forskjell i n-veis samvirke skjult for samtlige proper sanseveier og prøv om endogen ny kontakt gjør denne forskjellen virksom. Et slikt instrument på RustWorld kan gi teknologisk demonstrasjon – men ikke automatisk naturens fundamentale K.

**CORE.md og originalgrenene urørt.**
