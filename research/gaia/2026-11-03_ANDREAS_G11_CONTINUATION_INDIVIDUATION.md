# Andreas G11 — Individuasjon fra videreføringsforskjeller uten navngitt metadata

**Dato:** 2026-11-03  
**Gren:** \`experiments/andreas-g11-continuation-individuation-2026-11-03\`  
**Forelder:** Andreas G10.  
**Status:** REP/DEM/NEG. Kjent automatalæringsmatematikk anvendt som GTRCM-individuasjonstest; ikke ny generell algoritme og ikke naturfysikk.

## 1. G10s siste skjulte substantiv

G10 kunne la motstrid drive en ny individuasjon, men råmaterialet var fortsatt analytikernavn:

- \`context\`;
- \`channel\`;
- \`trace_id\`.

Det neste spørsmålet var derfor:

> Kan en ny operativ forskjell oppstå fra selve responsmønsteret, uten at Core allerede har et navn på hva som skiller tilfellene?

G11 svarer **ja i en begrenset svart-boks-deterministisk modell**.

Men svaret er ikke «oppfinn et nytt substantiv».

Det er:

> To historier må behandles som forskjellige når en tillatt videreføring gir forskjellige konsekvenser.

## 2. Ingen skjulte state-ID-er til Core

Testmiljøet har skjult tobits-tilstand

\[
(x,y)\in\{0,1\}^2.
\]

Core får aldri lese \(x\), \(y\) eller et state-nummer.

Observerbar respons er bare

\[
o(x,y)=x.
\]

To tillatte handlinger:

\[
X:(x,y)\mapsto(1-x,y),
\]

\[
S:(x,y)\mapsto(y,x).
\]

Fra start \((0,0)\) kan fire historiespor nå de fire skjulte tilstandene:

- \`""\`;
- \`"X"\`;
- \`"XS"\`;
- \`"XSX"\`.

Disse ordene er operative hendelseshistorier, ikke navn på skjulte ting.

## 3. Første coarse-graining

Core starter med bare én continuation-probe:

\[
Q_0=\{\epsilon\}.
\]

Altså: «hva svarer historien akkurat nå?»

Da finnes bare to observerbare signaturer:

\[
0,\quad1.
\]

Fire skjulte labels gir bare **to operative klasser**.

Særlig:

\[
row(\epsilon)=row(XS)=0.
\]

De er foreløpig samme operative state for denne protokollen.

## 4. Motstriden som genererer et nytt skille

Core undersøker konsistens:

Hvis to historiespor har samme nåværende responsklasse, må samme tillatte videreføring også gi samme observerbare klasse dersom coarse-grainingen skal være en autonom overgangslov.

For historiesporene

\[
\epsilon,\quad XS
\]

gjelder:

\[
row(\epsilon)=row(XS).
\]

Men etter handling \(S\):

\[
o(\epsilon S)=0,
\]

\[
o(XSS)=1.
\]

Dermed kan de ikke forbli samme operative state dersom \(S\) er en tillatt probe.

G11 genererer derfor continuation-suffikset

\[
S
\]

som ny discriminator.

Probe-repertoaret blir:

\[
Q_1=\{\epsilon,S\}.
\]

Ingen variabel kalt \(y\) er gitt til Core.

## 5. Ny individuasjon

Signaturen til et historiespor blir nå

\[
(o(h),o(hS)).
\]

De fire access-historiene får:

- \(\epsilon\to(0,0)\);
- \(X\to(1,0)\);
- \(XS\to(0,1)\);
- \(XSX\to(1,1)\).

Dermed:

\[
2\to4
\]

operative ekvivalensklasser.

I testmiljøet sammenfaller signaturen numerisk med \((x,y)\), men Core har ikke «oppdaget variablene x og y» som ontiske ting.

Det har oppdaget **fire forskjellige continuation-profiler**.

## 6. Overgangsloven rekonstrueres uten hidden ID

Fra hver observerbar signatur prøves \(X\) og \(S\).

Den rekonstruerte operative tabellen blir eksakt:

\[
(x,y)\xrightarrow{X}(1-x,y),
\]

\[
(x,y)\xrightarrow{S}(y,x),
\]

der \((x,y)\) her nå bare er navn vi mennesker gir de observerte tobits-signaturene.

Alle fire signaturer og begge handlinger PASS i den eksakte GitHub-kjøringen på Greg.

Dette er sterkere enn å bare finne en ny label:

Den nye individuasjonen gjør videreføringen **lukket og prediktiv** innen protokollen.

## 7. NEG: samme skjulte verden, færre tillatte probes

G11 fjerner \(S\) fra den tilgjengelige aksjons-/probe-klassen.

Bare \(X\) gjenstår.

Da gjelder for enhver \(X\)-streng:

- \(X\) kan endre \(x\);
- \(X\) endrer aldri \(y\);
- output leser aldri \(y\).

Dermed kan ingen tillatt continuation skille

\[
(0,0)\sim(0,1),
\]

eller

\[
(1,0)\sim(1,1).
\]

De fire skjulte state-labelene gir nå bare:

\[
4\;\text{hidden labels}
\to
2\;\text{operative classes}.
\]

Koden regresjonstester dette for alle \(X\)-probe-lengder 0–12, mens den generelle påstanden følger direkte av overgangs- og output-regelen.

Det betyr:

> Et skjult skille som aldri kan gjøre en forskjell gjennom noen tillatt videreføring, er ikke en separat operativ individuasjon **for denne protokollen**.

Det er ikke påstanden «forskjellen finnes absolutt ikke».

Det er en presis relativ påstand om hva som kan individueres for denne deltakeren med dette probe-repertoaret.

## 8. Ekstra NEG: skjult inert label

Testen dobler i tillegg beskrivelsen med en skjult \`color\`-bit som:

- ikke påvirker output;
- ikke påvirker overganger;
- ikke påvirkes på noen relevant måte.

To verdener som bare avviker i denne biten gir identisk respons på alle testede \(X/S\)-ord.

G11 nekter å telle dette som en ekstra operativ state.

Dette er samme disiplin som Andreas-holonomiresultatet:

\[
\text{flere beskrivelser}
\not\Rightarrow
\text{flere operative muligheter}.
\]

## 9. Formell GTRCM-lesning

For en valgt tillatt continuation-klasse \(Q\), definer historiespor

\[
h\sim_Q h'
\]

når alle \(q\in Q\) gir samme observerbare konsekvens.

Da er en operativ individuasjon en ekvivalensklasse under \(\sim_Q\).

Når et nytt tillatt probeord legges til \(Q\), kan en gammel klasse splittes dersom det nye ordet gir forskjellig respons.

Dette ligger svært nær Svanhild/Yrsas tidligere operative ekvivalensarbeid.

Det nye G11-bidraget er den kjørbare **refinement-loop-en**:

\[
\text{samme nåværende klasse}
+
\text{ulik videreføring}
\to
\text{generert discriminator}
\to
\text{ny klasseinndeling}
\to
\text{lukket overgangstabell}.
\]

## 10. Hva dette sier om P1a

P1a-formuleringen «noe blir noe når det er noe for noe» får her en helt konkret REP-lesning:

Et historiespor trenger ikke et forhåndsgitt hidden-state-navn.

Det blir operativt forskjellig fra et annet historiespor når en fysisk/tillatt videreføring kan få dem til å gjøre forskjellig forskjell.

Altså i denne modellen:

\[
\text{individuasjon}
=
\text{differensiell videreførbar konsekvens}.
\]

Dette er **ikke** et matematisk bevis for hele ontologien.

Det er en modell hvor ontologiens kriterium kan prøves uten å anta objektnavn først.

## 11. Kjent matematisk forrang

Dette er nært klassisk automata-/språklæring.

### Myhill–Nerode / minimal automata

Tilstander kan representeres ved ekvivalens av prefikser under alle mulige videreføringer.

G11 bruker samme grunnidé som operativ individuasjon.

### Angluin L*

Dana Angluins klassiske query/counterexample-læring bygger observasjonstabeller og legger til diskriminerende suffikser når likestilte historiespor har inkonsistente videreføringer:

Dana Angluin, *Learning Regular Sets from Queries and Counterexamples*, Information and Computation 75, 1987.  
DOI: 10.1016/0890-5401(87)90052-6

https://doi.org/10.1016/0890-5401(87)90052-6

G11 er **ikke** en ny L*-algoritme.

Prosjektpoenget er at denne kjente matematikken gir en mye renere måte å operasjonalisere GTRCM-individuasjon på enn å starte med skjulte «ting».

## 12. Relasjon til G10 og CEGAR

G10 brukte eksplisitte provenance-akser og fant at fri singleton-individuasjon trivialiserer falsifikasjon.

G11 unngår dette ved at en ny klasse ikke opprettes bare fordi én observasjon er avvikende.

Den opprettes fordi et continuation-eksperiment viser:

\[
h\sim_{Q_0}h'
\quad\text{men}\quad
h\not\sim_{Q_1}h'.
\]

Dette har også tydelig slektskap med counterexample-guided abstraction refinement:

Clarke, Grumberg, Jha, Lu & Veith, *Counterexample-Guided Abstraction Refinement*, CAV 2000.  
DOI: 10.1007/10722167_15

En for grov representasjon splittes fordi et moteksempel viser at den ikke kan bevare relevant videreføring.

## 13. Men G11 har en alvorlig kunstig ressurs

G11 kan:

- resettes til samme start;
- replaye access-historier;
- spørre alternative continuations uten irreversibel kostnad;
- bruke en liten fast handlingsalfabet;
- anta deterministisk respons.

Naturen, Gaia, mennesker og RustWorld-noder har ikke nødvendigvis gratis reset eller kontrafaktisk replay.

Yrsa og Eldrid har allerede vist hvorfor invasive og irreversible probes bryter enkel nested-refinement.

Derfor er G11 ikke den ferdige lærings-Core.

## 14. Det neste spørsmålet som faktisk følger

G11 kan generere en ny state-distinksjon fra continuation-respons.

Men det krever replay av alternative framtider fra «samme» historie.

Neste test må derfor fjerne reset-orakelet:

> Kan en distribuert Core oppdage og bevare continuation-ekvivalens når hver historisk situasjon bare skjer én gang, og alternative probes må utføres av andre, overlappende individuasjoner eller senere analoger?

Da blir læringens kildepiler, kollektiv subjektivitet og RustWorlds distribuerte noder ikke pynt.

De blir selve mekanismen som kan erstatte den urealistiske reset-knappen.

Det er neste Andreas-linje.

**Bevar pilene.**
