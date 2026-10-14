# Vera 14.10.2026 — symmetrisk virksomhet, historisk differensiering og motstand mot omorganisering

**Status:** REP/DER/DEM/NEG, ikke GEN. Selv dette notatet begynner med valgte alternativer og hendelsestelling. Det løser derfor ikke G0.

## Kildevei og korreksjon

Lest og sammenlignet: GTRCM-rekonstruksjonen 10.10.2026, Eiras logg s. 14–20, METHOD.md, OPEN_PROBLEMS.md og NEGATIVE_RESULTS.md; samt Teresas modeller 14.10. Denne undersøkelsen prioriterer ikke gravitasjon på forhånd. Den spør om **en regel uten identitetsfavorisering kan gi historisk vedvarende differensiering**.

Etablerte matematiske sammenligninger:
- Ekvivariante dynamiske systemer: https://www.scholarpedia.org/article/Equivariant_dynamical_systems
- Generaliserte ikke-lineære urneprosesser / fiksering: https://www.sciencedirect.com/science/article/pii/S0304414926001006
- Pólya-grensefordelinger: https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/rate-of-convergence-for-traditional-polya-urns/B818B666350B8659D7DB4066B73F15A4

## DER 1 — Ingen deterministisk spontan symmetribrudd fra eksakt invariant tilstand

Anta en allerede definert tilstandsrepresentasjon X, symmetrihandling g fra gruppe G og deterministisk F med F(gx)=gF(x). Hvis gx0=x0 for alle g, så gjelder gF(x0)=F(gx0)=F(x0). Alle deterministiske iterasjoner forblir G-invariante.

Dette er en **betinget begrensning** på modeller. Det er ikke argument for at den fysiske virkeligheten har et symmetrisk utgangspunkt, at den har en fundamental første hendelse, eller at fundamental tilfeldighet er bevist.

## REP — Symmetrisk historisk forsterkning, tre representerte alternativer

Valgt endelig repertoar i={1,2,3}, alle n_i=0 ved start. Etter hver hendelse økes n for den valgte muligheten med én. Neste hendelse trekkes med

P(i | n)= (n_i+1)^alpha / sum_j (n_j+1)^alpha.

Telling betyr hendelsesindeks i modellen, ikke fundamental tid. Innføringen av n, tre muligheter og en sannsynlighetslov er nettopp det denne REP *ikke* utleder.

Loven har full permutasjonssymmetri. En enkelt realisering behøver ikke ha det.

## DER 2 — Eksakt sannsynlighet for aldri å forlate første valgte alternativ

Etter første hendelse er vektene (2^alpha,1,1). Hvis første mulighet aldri forlates, blir

P_infty = product_{k=2}^\infty k^alpha/(k^alpha+2).

Dette produktet er positivt hvis og bare hvis alpha>1, fordi logaritmen sammenlignes med sum k^-alpha.

Ved alpha=2:

P_infty = 3*pi*sqrt(2)/sinh(pi*sqrt(2)) = 0.3135859985308719.

For alpha=1 og T totale hendelser er den eksakte sannsynligheten for å ha fortsatt uavbrutt etter første hendelse lik 6/((T+1)(T+2)), som går mot null.

Skillet **første valg aldri forlatt** vs **til slutt bare én mulighet brukt** må bevares. For alpha>1 har modellen nesten-sikker eventual fiksering etter et endelig antall hendelser, selv om første-valg-for-alltid-sannsynligheten er lavere.

## DER 3 — Tre kvalitative videreføringsregimer

La f_i=n_i/T og H=sum_i f_i^2.

- alpha<1: de empiriske andelene nærmer seg 1/3 per alternativ, H→1/3.
- alpha=1: andelene konvergerer til en tilfeldig Dirichlet(1,1,1)-fordeling. E[H]→1/2, alle alternativer forblir virksomme. Etter T hendelser er E[H]=1/2+1/(2T). For denne grensefordelingen er P(max_i f_i > .8)=3(1-.8)^2=.12.
- alpha>1: én mulighet fikseres til slutt med sannsynlighet 1, H→1.

Dette er kjente egenskaper ved denne valgte forsterkningsfamilien, ikke en universell GTRCM-overgang.

## DEM — Egen simulering

4000 uavhengige historieløp, hver med 3000 hendelser, fast pseudotilfeldig startverdi; H som gjennomsnitt over historier:

| alpha | H 100 hendelser | H 1000 | H 3000 | andel historier med max_i f_i ≥ .8 ved 3000 |
|--:|--:|--:|--:|--:|
| .5 | .35951 | .33754 | .33498 | 0 |
| 1 | .50650 | .50200 | .50159 | .12300 |
| 1.5 | .79103 | .91421 | .94818 | .95525 |
| 2 | .92533 | .98513 | .99374 | .99825 |

Hvert alternativs **gjennomsnitt over alle symmetrisk genererte historier** er fortsatt ca. 1/3 selv når hver sterk-forsterket historie er nesten helt individuert. Symmetri av loven er ikke det samme som symmetri i realisert historie.

## DER 4 — Samme neste operasjon; forskjellig operativ framtid

Historie A: n=(0,0,0). Historie B: n=(1,1,1).
Med alpha=2 er den *neste* fordelingen uniform for begge.

Etter et første valg av alternativ 1 blir de betingede sannsynlighetene for alternativ 1 igjen 2/3 (A) og 9/17 (B). Derfor:

P_A(11)=2/9, P_B(11)=3/17.

Total variasjonsavstand mellom fordelingene over hendelsesord med lengde k:
k=1: 0
k=2: 7/51=0.1372549019607843
k=3: 0.192513369
k=4: 0.217468806
k=5: 0.235537685
k=6: 0.257917816
k=7: 0.273852240
k=8: 0.286045243.

Konsekvens: Operativ ekvivalens er relativ til et repertoar og en horisont for faktisk videreføring. Én felles nåværende prediksjon innebærer ikke lik framtidig sensitivitet.

## DER 5 — Historisk motstand mot én ekstra hendelse, uten forskjell i øyeblikksbildet

Sammenlign balanserte historier n=(k,k,k), alle med neste-fordeling (1/3,1/3,1/3). Etter én hendelse i alternativ 1 er sannsynligheten for å velge 1 neste gang:

p_repeat(k) = (k+2)^alpha / ((k+2)^alpha + 2(k+1)^alpha).

For alpha=2:
- k=0: p_repeat=0.66666667, avvik fra 1/3 = .33333333
- k=1: p_repeat=.52941176, avvik=.19607843
- k=10: p_repeat=.37305699, avvik=.03972366
- k=100: p_repeat=.33772642, avvik=.00439308

Mer generelt når k er stor:

p_repeat(k)-1/3 = 2 alpha/[9(k+1)] + O(1/k²).

Slik kan en lengre balansert historie gi **mindre omlegging av betinget videreføring ved samme operasjon**, uten noen forskjell i før-operasjonens neste sannsynligheter. Dette er en betinget REP for re-konfigureringsmotstand, **IKKE** utledet treghetsmasse, fysisk tidsdilatasjon, selvstendig closure eller gravitasjon.

## NEG og neste oppgave

- Stokastisk eventvalg er innsatt, ikke utledet fra relasjonering.
- Tre forhåndsdefinerte muligheter er forhåndsdifferensiering.
- At en forsterket mulighet blir enerådende er ikke i seg selv persisterende autonom individuasjon; det kan være tap av sensitivitet.
- Vi har ikke generert en fysisk klokke; hendelsestellingen er en beregningsindeks.
- «Symmetri» er et valgt matematisk regimebegrep og ingen ontologisk totaltilstand.
- G0 forblir åpent.

Neste relevante prøve: Endogeniser **hvilke** videreføringsmuligheter som finnes og **hvordan** operative prøver selv inngår i videreføringen; varier fysisk avgrensning og alternative forsterkningsregler. Bevar moteksempler og skill mellom DEM og GEN.
