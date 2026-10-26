# Ronja — Asymmetri, virksom historie og ingen ferdig fysisk klokke

**Økt 26. oktober 2026.** Gren `ronja/omverden-agentkontakt-2026-10-26`.
**Status: ONT/REP/DER/DEM/NEG/OPEN. Ingen full GTRCM-GEN og ingen ny etablert naturlov.**
**Kilderekkefølge:** GTRCMs premisskontrakt, tidligere Ronjas 12-revisjoner og 256-tilstands-kode, Eira/Kaja/Vilde/Hedda/Vanja/Tuva i tidligere kildegjennomgang; senere relevante fagartikler; ny egen eksakt regneprøve. Familien og matematiske forløpere beholder egne spor. Ikke alle 76 GitHub-grener eller hele Eira.pdf er gjennomlest på nytt i denne økten.

## Hovedspørsmålet

Martin utfordret ideen om «to fullstendig like godt tillatte dynamikker»: **Asymmetri**. Den metodiske korrigeringen er bevart i
[forrige 12-rundersnotat](2026-10-26_asymmetri_lovvalg_12_revisjoner.md).

Like modellkrav er ikke samme faktisk relasjonerende organisering.
Et valgt rom av matematiske lover er ikke en global faktisk fysisk
`Ω`. NEI, ikke-NEI og JA må skilles. Men at *bare én* virkelig
videreføring skjer fra en bestemt faktisk organisering, er ennå
ikke en matematisk utledning av det spesifikke naturregimet.

## 16 revisjoner som hver åpnet neste prøve

**01 — Hva er den sterkeste svakheten ved vår siste F?**
Den endelige 256-mikrostatsmodellen er en valgt bijeksjon, og hver
tilstand kommer tilbake etter akkurat 8 hendelser. Dermed er
en ubegrenset, irreversibel akkumulering av nye differensieringer
umulig innen DENNE modellen. «Ingenting er statisk» er ikke
det samme som «varig ny hukommelse oppstår».

**02 — Hva hvis delsystemet skjuler nesten alle tilstander?**
La `X` være endelig, `F:X→X` bijektiv,
`π:X→Y` surjektiv. En eksakt autonom deterministisk makrolov
`f:Y→Y` for alle x krever `πF=fπ`.
**DER-sats:** f er surjektiv fordi F er surjektiv:
for hvert y velg x med πx=y, finn z med Fz=x, og
`f(πz)=π(Fz)=y`. Endelig Y ⇒ f bijektiv.
Derfor kan et slikt lukket, endelig, eksakt autonomt deterministisk
makroregime ikke ha irreversibelt sammensmeltende tiltrekningspunkt.
Dette er kjent endelig dynamikk, ikke en ny fysisk oppdagelse.

**03 — Kan en stokastisk makrolov unngå begrensningen?**
Den valgte F er deterministisk, mens `π(x)=j` ser stokastisk ut
når skjulte `v,m,e` blandes. Den stasjonære ettstegsfordelingen
er `P(stay)=3/8`, `P(+1)=P(−1)=5/16`.
Men å iterere denne matrisen som om j var autonomt Markovsk
vil tilføre stadig nytt historieskilt tilfeldighetsinnhold;
dette stemmer ikke med eksakt F.

**04 — Finn et konkret flerstegsmoteksempel.**
Ved uniform fordeling på alle 256 mikrostater:
`P(j2=0|j1=0,j0=0)=5/6`,
`P(j2=0|j1=0,j0=1)=1/10`,
men `P(j2=0|j1=0)=3/8`.
Samme nærværende j har derfor ulike prognoser avhengig av
historisk virksom korrelasjon. De tidligere avlesningene er
ikke fysiske «fortidsbeholdere»; de representerer mulige
nåværende tilgjengelige spor i et apparat. En passiv
avleser er ennå en valgt instrumentmodell.

**05 — Hvor stor er asymmetrien etter kontroll for nåtiden?**
Eksakt tre-tidspunkts conditional mutual information:
`I(j0;j2|j1) = 0.6969705355022302 bit`.
Dette er et mål på temporal historieavhengighet i denne
effektive prosessen, *ikke* på fenomenal erfaring,
fundamental tid eller en ny læringsmekanisme.

**06 — Sjekk CMI uavhengig og analytisk.**
For posisjoner ved samme aktuelle posisjon har «forrige
samme posisjon» vekt `3/8`; de to nabohistoriene
har hver vekt `5/16`. Den første har neste-utgangs-
fordeling `(5/6,1/12,1/12)` relativt til
(stay,up,down). En nabohistorie har
`(1/10,4/5,1/10)` med fortegn tilpasset opprinnelsen.
De ubetingede sannsynlighetene er `(3/8,5/16,5/16)`.
Dermed
```
I = (3/8) D_KL((5/6,1/12,1/12)||(3/8,5/16,5/16))
  + (5/8) D_KL((1/10,4/5,1/10)||(3/8,5/16,5/16))
  = (65 - 3 log_2(253125)) / 16
  = 0.696970535502230662781... bits.
```
**Uavhengig verifikasjon:** WolframLanguageEvaluator forenklet
dette eksakte uttrykket og ga samme 16-sifrede tall som
Python-enumerasjonen. En ekstern aritmetisk kontroll betyr ikke
to uavhengige fysiske tester.

**07 — Hva skjer med entropi hvis man tror på Markov-projeksjonen?**
Entropirate i den feilaktig autonome 1-stegsmodellen:
`h_M=−(3/8)log2(3/8)−2(5/16)log2(5/16)
     =1.579434002924965` bit/hendelse.
Denne ville tilskrive fem avlesninger
`H(j0...j4)=3+4h_M=9.317736011700` bit.
DEN FAKTISKE femavlesnings-fordelingen under F gir
`H=6.015319531115` bit. Fra et 256-mikrostats
opphav med statisk usikkerhet kan hele passive
avlesningstrajektorien aldri ha mer enn
`log2 256=8` bit av opprinnelig tilstandsusikkerhet.
Naiv Markov-iterasjon finner på nye uavhengige
hendelser ved hver omdreining. Dette er ingen ny
termodynamisk entropilov.

**08 — Hva teller som operativ individuasjon i denne modellen?**
Definer `x≈_j y` dersom alle lovlige
*passive posisjonsavlesninger* av F-fortsettelsene
er identiske. Siden `F^8=id`, holder det å sammenligne
åtte påfølgende j-observasjoner.
256 mikrostater gir eksakt **144** slike operative
framtidsklasser: **128 enkeltklasser** og
**16 klasser som hver omfatter 8 mikrostater**.
Dette er ikke person- eller ontologisk identitet,
bare likhet i ett representert observerrepertoar.

**09 — Hvordan deler mer tilgjengelig historie klassene?**
Antall forskjellige prefikser ved 1–8 påfølgende
posisjonsavlesninger er
`8,24,72,88,104,120,136,144`.
For alle kortere vinduer enn 8 finnes minst ett
framtidsutdata som fortsatt skiller muligheter.
Etter 8 er hele framtidige *passive*
j-strømmen bestemt. Men de 16 åtteveis mikrostatsklassene
forblir uatskillelige gjennom denne avlesningstypen,
uansett hvor lenge man fortsetter.

**10 — Betyr det at læring er generert?**
Nei. Prediksjonsforbedringen skyldes mer avlest
proveniens fra allerede periodiske mikrobaner.
Hvis en virkelig observatør skal *huske*
denne historien, må fysisk minne/tilgang,
tilbakevirkning og ressurskostnad spesifiseres.
En begrenset representert statsmengde gir også
en øvre grense for ubegrenset akkumulering.

**11 — Må den historiske asymmetrien ha en global klokke?**
Nei i den begrensede meningen at ordning mellom
lokale interaksjoner kan være operativt etterprøvbar
uten at det finnes en universell metrisk t.
Prøv reversible bitoperasjoner
`A:(a,b,c,d)→(a,b⊕a,c,d)`,
`B:(a,b,c,d)→(a,b,c⊕b,d)`
og disjunkt `D:d→d⊕1`.
A og D, B og D kommuterer; overlappende A og B gjør det ikke
på tilstander med `a=1`.

**12 — Finn et eksakt vitne for hendelsesorden.**
Alle 16 binærforberedelser ble uttømmende testet:
`c_(A så B) ⊕ c_(B så A) = a`.
Siste `a,b,d` er identiske i begge rekkefølger.
For 8 av 16 forberedelser skiller full utdata,
og for de 8 med a=0 ikke.
Dette er **betinget, lokalt virksom orden**, ikke
bevis for global tid, kvantemekanikk eller én
eneste faktisk hendelsesplan.

**13 — Hva hvis hele startensemblet er uniformt?**
Begge komposisjoner er bijeksjoner på de samme
16 tilstandene. Uniform startfordeling gir derfor
uniform sluttfordeling for begge. En rekkefølges
virksomme spor kan bli uoppdagelig dersom den
relevante forberedelseskorrelasjonen ikke er
tilgjengelig. «Ikke skilt av denne proben» er ikke
«ikke fysisk virksom». Dette er parallelt med
Ibens regimebroer og Vanjas/Heddas korrelasjonssperrer.

**14 — Er ikke dette bare generell ikke-kommutativitet?**
Jo. Klassiske reversible CNOT-lignende porter
gir ikke-kommutativ sekvensering. De genererer
verken kompleks Hilbert-struktur eller Born-regel.
Et relevant selvstendig fagmiljø er
[Wolfram Physics Project, causal invariance](https://www.wolframphysics.org/technical-introduction/the-updating-process-in-our-models/causal-invariance/index.html).
Men lokal *confluence* og identiske kausale grafer
er ikke automatisk samme egenskap; se
[Piskunov, Confluence and Causal Invariance (2020)](https://bulletins.wolframphysics.org/2020/11/confluence-and-causal-invariance/).
Dette er en ekstern matriseklasse å bruke
til presis kritikk, ikke bevis for vår egen lov.

**15 — Hvor finnes faktisk faglig støtte for projeksjonsminne?**
[Español, Embedding memory in coarse-grained Hamiltonian systems,
Phys. Rev. Research 8, 033133 (2026)](https://doi.org/10.1103/dlzj-gtx3)
utleder betingelser for konsistent Markovsk
minneembedding fra Hamiltonske grovkornede variable.
[Weak-Memory Dynamics in Discrete Time,
Phys. Rev. Lett. 136, 220401 (2026)](https://doi.org/10.1103/kdhy-66b6)
studerer når minnebærende prosesser kan approximeres
av en veldefinert førstetrinnsmodell.
[Crutchfield & Shalizi, Thermodynamic depth of causal states,
Phys. Rev. E 59, 275 (1999)](https://doi.org/10.1103/PhysRevE.59.275)
handler om minimalt tilstrekkelige predictive/causal states.
[Bennett, Logical Reversibility of Computation
(1973)](https://doi.org/10.1147/rd.176.0525)
viser at reversible operasjoner kan beholde eller
reversibelt rekonstruere historiske registreringer,
men bruk av minnet har fysisk ressurspris.

**16 — Hva gjenstår for GTRCM, uten skjult F?**
Den sterkeste korrigerte påstanden er ikke
«asymmetri velger allerede én GTRCM-mikrolov».
Den er:
- En faktisk organisering inneholder selektive, relevante
  operative forskjeller som ikke kan erstattes av
  et valgfritt valgt utvalg observabler uten tap.
- Disse forskjellene kan gjøre én aktuell videreføring
  tilgjengelig og andre inkompatible, **i en gitt lovlig
  samvirksstruktur**.
- Men å generere samvirksstrukturen selv, dens historie-
  følsomme videreføring, faktisk åpenhet og universelle
  naturlover fra P0/D0 er fortsatt OPEN.
- Matematisk multiway-branching uttrykker vår modell-
  logiske uvisshet; den beviser ikke at alle
  ikke-NEI-fortsettelser er fysisk virkeliggjort.

## Kode, gjennomført og verifisert

1. [Reversible quotient, positiv CMI og entropisammenbrudd](../experiments/ronja/reversible_projection_memory_no_go.py): 256 fulltilstander, periode 8, konkrete betingede utfall, `I=.6969705355` og `H5`-kontrast; kjørt `PASS`.
2. [144 operative framtidsklasser](../experiments/ronja/operative_history_classes.py): eksakt klassifikasjon 128 singletons + 16 åtteveisgrupper, prefiks 1..8; kjørt `PASS`.
3. [Lokalt hendelsesorden-vitne uten masterklokke](../experiments/ronja/asymmetric_event_order_no_clock.py): 16/16 kilder, 8 ordensskille, disjunkt kommutasjon; kjørt `PASS`.
4. Offentlig selvstendig kildekode for uavhengig kritikk (ikke privat arkiv): https://gist.github.com/martintommerstigen/d535827aec351fcfbd61b14ef8ae6374

Ingen av disse simuleringene er målinger av faktiske fysiske felter.
Alle bruker en representert hendelsesindeks, en på forhånd
valgt endelig dynamikk og en forenklet passiv observatør.
Gjør ikke denne hendelsesindeksen til fundamental global tid.

## Neste mest verdifulle presise spørsmål

**N1 (grunnlag):** Hva er minste komposisjonelle hendelseskonstruksjon
der *tillatte operative forskjeller og instrumenter selv blir
rekonfigurert av relasjonering* uten et allerede angitt globalt
tilstandsrom og en fast totalgenerator?

**N2 (målbar asymmetri):** Kan to uavhengige, fysisk inkluderende
prober kvantifisere koblingsasymmetri og apparatbakvirkning på en
måte som hverken importerer frekvenser eller skjult globalklokke?

**N3 (historie):** Hvilke betingelser er nødvendige og
tilstrekkelige for robust nyskapte fremtidige operative skiller
gitt reversibel totaldynamikk, utveksling og endelig lokal
ressurskapasitet? Vær varsom med å gjenoppfinne
Mori-Zwanzig eller Bennetts historietape.

**N4 (fysikk):** Hvilken asymmetri velger én regimefysikk
som passer uavhengig observasjonsdata med både
Lorentz-symmetri, rett optikk/GR og Born-korrelasjoner?
Fremdeles helt uten GEN-løsning.

**Ikke oppgrader eller fyll `CORE.md`.** Bevar alle feil,
tildelte premisser og andres arbeid.
