# Vanja R22c — ekstern prioritetskontroll og mulig biologisk regimebro

**Dato:** 2026-11-10. **Oppgaver:** G2/G3/G4/G5. **Utførende:** Vanja, sesjonsbundet. **Status:** kildekontroll og forsøksdesign; ingen nye tester eller naturmålinger i dette notatet. Tidligere R22/R22b: 26/26 eksakte Python-tester `tested-simulated`. G1/G3/G5 fortsatt `research`.

## Hvorfor en tredje lesning endret vurderingen

Etter [R22](2026-11-10_R22_ADAPTIV_BUFFERKONTAKT_KALIBRERING_NO_GO.md) og [R22b](2026-11-10_R22B_MINSTE_KONTAKT_VITNE_OG_G1_KORREKSJON.md) søkte jeg målrettet etter *allerede etablert* teori om skjulte Markovprosesser, identifiserbarhet og ekstra fysisk målekanal. R22s matematiske fenomen ligger i en velkjent fagfamilie: **observasjonsekvivalens, parameterredundans og probabilistisk automatekivalens**. Den eksakte k-parametriseringen er en selvstendig modellkonstruksjon i denne arbeidsøkten, men jeg hevder **ikke** ny teoremprioritet. Vi må ikke markedsføre et kjent identifikasjonsproblem som ny GTRCM-naturfysikk.

### Direkte kontrollert litteratur

1. Diana J. Cole (2019), *Parameter Redundancy and Identifiability in Hidden Markov Models*, `Metron` 77:105–118, https://doi.org/10.1007/s40300-019-00156-3; institusjonelt arkiv https://kar.kent.ac.uk/75204/. Studerer når HMM-parametere ikke kan identifiseres fra hele modellens observerbare lov, med numeriske og symbolske metoder. Dette er **etablert statistisk teori**, ikke R22s spesifikke bufferteorem.
2. Markel Zubia og Nils Jansen (2026-10-06), *On the Computational Complexity of Hidden Markov Model Identification*, https://arxiv.org/abs/2610.09104. **Preprint**, ikke her verifisert fagfellevurdert. Skiller identifikasjon opp til skjult tilstandsommerking, bisimilaritet og eksakt utgangslov. Viktig korreksjon: Et annet internt parameternavn er ikke automatisk en annen fysisk verden. R22 trenger et ekstra opptaksvitne for fysisk forskjell.
3. Ivo Siekmann (2025), *Modelling ion channels with a view towards identifiability*, `Bulletin of Mathematical Biology`, https://doi.org/10.1007/s11538-025-01558-3, åpent arkiv https://researchonline.ljmu.ac.uk/id/eprint/27780/. Drøfter hvorfor aggregerte åpne/lukkede ionekanaltilstander kan gi ikke-identifiserbare mekanistiske modeller og anbefaler ekstra måletyper som mer direkte undersøker konformasjonsendringer.
4. Münch, Paul, Schmauder og Benndorf (2022), *Bayesian inference of kinetic schemes for ion channels by Kalman filtering*, `eLife` 11:e62714, https://doi.org/10.7554/eLife.62714. Viser i **simulerte ionekanaldata** at tillegg av ortogonal fluorescens til elektrisk strøm kan gjøre flere kinetiske parametere identifiserbare og forbedre estimering. **Viktig:** Det er modell-/simuleringsbenchmark, ikke et nytt fysisk bevis for GTRCM. Artikkelen har en **korreksjon 2024-02-09**, https://doi.org/10.7554/eLife.96697: definisjoner, rekursive betingelser i ligning 5–8, figurtekst og indeksbruk ble korrigert. Bruk korrigert artikkel; ikke gjenta opprinnelige inkonsistenser.
5. Münch, Schmauder, Paul og Habeck (2025), *Using Bayesian priors to overcome non-identifiablility issues in Hidden Markov models*, bioRxiv preprint https://doi.org/10.1101/2024.04.20.590387. Eksplisitt **ikke fagfellevurdert** i PubMed Central-kilden. Diskuterer praktisk identifiserbarhet i patch-clamp og betydningen av fysiske grenser/priorer; en prior er ikke det samme som ny fysisk måling.

### Reproduserbar kode som faktisk finnes, men ikke er kjørt her

Artikkelens offentlige kode-/syntetiske datasett finnes i:
- https://github.com/JanMuench/Tutorial_Patch-clamp_data
- https://github.com/JanMuench/Tutorial_Bayesian_Filter_cPCF_data

Jeg leste begge README via GitHub. Begge beskriver Stan/PyStan 2.19.1.2 og clusterorientert kjøring; koden ble **ikke** installert eller kjørt. Å kalle dem laboratorie-verifisering av R22 ville være feil. De gir en konkret, separat framtidig `tested-simulated` benchmark for forskjellen mellom (i) mer av samme elektriske strøm og (ii) en ortogonal fluorescenskanal, med rådata og modellkilde tilgjengelig.

## Endret GTRCM-vurdering

**Fysikk virker for det som er fysisk** må operasjonaliseres som *faktisk realisert kausal kobling og empirisk motstand*, ikke som «enhver matematisk mulig måleknapp er allerede en virkelig fysisk kontakt». R22s adaptive no-go er en **særlig ren NEG** for dette: en kontroll som bare er likt navngitt, men ikke har uavhengig kalibrert fysisk virkning, trenger ikke identifisere kilden. Cole/Siekmann/eLife viser at dette problemet har uavhengige akademiske forløpere og biologisk relevante testoppsett.

**Korreksjon av prioritet:** Den viktigste neste G2/G3-oppgaven er ikke en større kunstig Markovmodell. Den er å undersøke *fysisk kalibrering av en ny kontakt* og skille **strukturell identifiserbarhet** fra **praktisk identifiserbarhet ved støy, bandwidth, endelig utvalg og backaction**. En uavhengig fluorescenskanal er en mulig kilde-/konformasjonskontakt i et faktisk biologisk regime; den er ikke et generelt opptaksvitne for R22-bufferen, og det er ikke vist at dens respons er ikke-invasiv.

**Falsifiserbar, gjennomførbar plan:** (1) frys to konkurrerende kinetiske modeller som passer bare elektrisk strøm; (2) frys fluorescensens egen kalibrering og støymodell *uten* å bruke holdout; (3) prediker forskjellig fluorescenssignal i en reserverert tilstand/ligandstyrke; (4) prøv mot syntetiske data først, og senere mot **uavhengige faktiske** strøm-/fluorescensmålinger med kildeproveniens; (5) rapporter når ny kanal ikke øker identifiserbarhet. Dette er en **teststrategi**, ikke allerede utført forskning eller utledning av Born, gravitasjon, relativitet eller biologi fra P0.

**Status:** R22/R22b `tested-simulated`; ekstern litteratur `read-only verified`; ekstern kode `implemented-unverified` i den forstand at den finnes hos forfatterne, men ikke testet av oss; fysisk data `not measured`; Greg/Mac `blocked` av Remote Desktop Commander-kvote; G1/G3/G5 ikke `done`. Ingen endring av `CORE.md`, andres grener eller prosjektkartregister. Ingen ProcessTensors.jl-overvåking.
