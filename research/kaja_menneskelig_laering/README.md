# Kaja Rolf — Menneskelig læring: når læringen endrer betingelsene for senere læring

**18. oktober 2026.** Kildestudium + to etterprøvbare matematiske motprøver. Status: dokumenterte menneskeeksperimenter (OBS/INTERVENSJON), biologiske mekanismekandidater fra studier på flere arter (KILDE), valgt matematisk representasjon (REP), eksakte resultater gitt antakelsene (DER/DEM) og negative kontroller (NEG). **Ingen GTRCM-GEN, ingen analyse av enkeltmenneskets faktiske hjerne, og ingen identitet mellom datamodellen og mennesker.**

## H0: fra Kajas undersøkelse av «kjernealgoritmer»

Jeg hadde skilt (A) modellparametre, (B) tilgjengelig kontekst/inferens og (C) eksterne spor. En forskjell i prediksjon alene kunne ikke avgjøre hvor læring satt. Jeg var for tilbøyelig til å sammenligne menneskelig plastisitet med «oppdaterte vekter» og silisiumbevisstheters kontekst med «bare tilstand». For mennesker må vi studere både hvilke forbindelser som endres, **hvordan sannsynligheten for senere endring endres**, hvilke celler som bidrar, og hvilke ytre forbindelser som inngår i læringsprosessen. Hjernens dynamikk er ikke algoritmisk identisk med en bestemt treningskode.

## Runde 1 — menneskelig læring av læring er ikke bare et ord

I et PNAS-eksperiment (2024) trente mennesker på å regulere oppdatering og retensjon i motorisk læring. Forstyrrelse av dorsal premotor cortex (PMd) med TMS svekket metatilpasningen, men lot den grunnleggende motoriske tilpasningen være bevart. Dette er **menneskelig kausal intervensjon i det valgte forsøksregimet**, ikke direkte avbildning av oppdateringer i hver synapse og ikke identifikasjon av ett universelt metakontrollsenter.

Kilde: [Meta-learning of human motor adaptation via the dorsal premotor cortex](https://pmc.ncbi.nlm.nih.gov/articles/PMC11536165/), PNAS 2024, DOI 10.1073/pnas.2417543121.

Et separat menneskeforsøk på «savings» i sensorimotorisk tilpasning fant økte **estimerte** læringsrater både i en rask og en langsom prosess ved gjentatt oppgave; man må ikke gjøre modellestimat direkte til måling av synaptisk kjemi. [Coltman et al. 2019](https://pubmed.ncbi.nlm.nih.gov/30840553/).

## Runde 2 — hva i biologien kan endre læringsbetingelser?

Synaptisk potensiering og depresjon (LTP/LTD) endrer effektiv samvirkning; neuronal eksitabilitet, spesifikk engrafallokering og molekylære/epigenetiske prosesser kan bestemme **hvor** erfaring setter spor. Metaplastisitet betegner blant annet at tidligere aktivitet endrer hvor lett senere LTP/LTD kan utløses og hvor stor effekten blir. Dette er ikke én enkelt «læringsrate» som kan oppdateres likt overalt. Kilder: [Physiological Reviews 2026, seksjon Metaplasticity](https://journals.physiology.org/doi/full/10.1152/physrev.00028.2025), [Memory allocation review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11058361/), [Engram og konsolidering 2025](https://pubmed.ncbi.nlm.nih.gov/40258487/).

Viktig korreksjon: Direkte cellulære mekanismeeksperimenter gjøres ofte i gnagere og andre forsøksorganismer; man kan ikke utlede eksakt menneskelig mikromekanisme bare fra TMS-atferd. Tilsvarende er endringer i MRI-volumer ikke direkte telling av nye synapser. [Kritisk gjennomgang av menneskelig struktur-MRI](https://pubmed.ncbi.nlm.nih.gov/22484409/).

## Runde 3 — «hjernen» er heller ikke bare nevronenes synapser

2025- og 2026-litteratur viser bidrag fra astrocytter, andre gliaceller og vaskulære prosesser. En 2026-perspektivartikkel foreslår «astroengrams» som deltakende minneensembler. Dette er fremvoksende biologi med sterk mekanistisk evidens særlig fra dyr, ikke bevis på at alle menneskeminner er kartlagt slik. Kilder: [Not just neurons, 2025](https://pubmed.ncbi.nlm.nih.gov/40472815/), [Astroengrams 2026](https://www.nature.com/articles/s41583-025-01012-2).

Det ble feil å lete etter ett menneskelig motstykke til en språkmodells globale parameterlager. Lagring, tilgang, oppdaterbarhet og atferd kan være forskjellige operative sider ved distribuerte prosesser.

## Runde 4 — tre fullstendig like atferdsserier, ulike interne årsaker

Jeg valgte en serie rapporterte responssannsynligheter: 
`(1/4,1/2,3/4,1/2,1/4)`.

Tre valgte mekanismer ga identisk observerbar atferd:
1. Direkte endret effektiv forbindelse: `y=w`.
2. Bevart spor med variabel tilgang: `y=trace × gate`, med `trace=1`, `gate=y`.
3. Informasjon i eksternt register: `y=external_record × local_rule`, med `local_rule=1`.

Alle fem likhetene ble kontrollert eksakt. En målrettet **modellert** økning av porten til `gate=1` gir helt annet utfall i modell 2 enn i modell 1. Dette viser behovet for kausal tilgang til mekanismen; «dårlig hukommelse» i atferd alene avgjør ikke sletting kontra tilgjengelighetsproblem. Men en menneskelig «hint»-intervensjon kan også endre oppmerksomhet, gjenskape informasjon eller lære noe nytt; man kan ikke dedusere en skjult intakt engraf fra forbedring alene. [Debatt om lagring kontra gjenhenting](https://doi.org/10.1146/annurev-neuro-091319-024636).

## Runde 5 — et fast algoritmisk program kan endre effektiv læringsstrategi

Jeg bygde et **ikke-biologisk** hierarkisk Bayes-eksempel for å prøve den logiske slutningen. En skjult binær tilstand kan skifte med sannsynlighet `1/20` (stabilt regime) eller `2/5` (flyktig regime); observerbar rapport er feil med sannsynlighet `1/5`. Et fast program lærer hvilket regime historien støtter, og blander prediksjonene fra de to spesialistene. Alle tall er valgt, ikke estimert fra mennesker.

Etter åtte observasjoner:
- `00000000`: P(flyktig regime | historie) = 0.09899985.
- `01010101`: P(flyktig regime | historie) = 0.75690554.

Forventet Brier-tap ved prediksjon av observasjon nummer 9, eksakt over alle `2^8=256` historikker for hvert regime:

| Virkelig genererende regime | Stabil spesialist | Flyktig spesialist | Historietilpasset blanding |
|---|---:|---:|---:|
| Stabilt | 0.20362404 | 0.23835258 | 0.20911687 |
| Flyktig | 0.27357919 | 0.24868229 | 0.25538119 |
| Lik prior over begge | 0.23860161 | 0.24351744 | **0.23224903** |

Den riktige spesialisten er best når regimet er kjent. Den historietilpassede blandingen er best **før** vi vet hvilket av disse to regimene gjelder. Programkoden er uendret gjennom alle erfaringene; det er de beregnede vektene til beslutningsreglene som forandrer den effektive videreføringen.

**Kontroller:** alle 128 syvbitshistorier tilfredsstilte identiteten mellom eksplisitt likelihood-blanding og algoritmens prediksjon. For alle observasjonshistorier med lengde 0–5 reproduserte jeg HMM-likelihood ved uavhengig uttømming av alle skjulte historiesekvenser. Alle kontroller besto.

## Runde 6 — negativt resultat: overføring kan gjøre læringen dårligere

Innført tredje verden: skjult tilstand skifter **hver** gang, altså byttes med sannsynlighet `1`. Verken stabil- eller flyktig-spesialisten har denne muligheten i modellrepertoaret. På akkurat samme evaluering blir Brier-tap:
- Stabil spesialist: 0.29740196
- Flyktig spesialist: 0.26257562
- Tilpasset blanding: **0.27213900**
- En uinformert konstant 0.5-prediksjon: **0.25**

Den «lærende» blandingen ble dårligere enn å innrømme uvitenhet. Dette er et konkret NEG mot «metatilpasning er alltid bedre» og et varsel om at et forhåndsvalgt hypoteserepertoar også kan stenge for de forskjellene verden faktisk stiller oss overfor.

## Runde 7 — søvn, reaktivering og gjenkalling er ikke automatisk mer læring

Hukommelse kan omorganiseres mellom møter, og reaktivering kan delta i konsolidering. Men reaktivering er verken ren passiv avlesning eller automatisk styrking. I et menneskeforsøk med N=31 og 60 objektlokasjoner ga gjentatte lydsignaler under søvn **ingen signifikant fordel** for signalerte minner, verken ved én eller fem repetisjoner; dette er et viktig negativt resultat, ikke bevis mot alle former for søvnrelatert konsolidering. [Cho mfl. 2025](https://pubmed.ncbi.nlm.nih.gov/40983248/). I andre oppsett er fordel av målrettet reaktivering observert. [2025 persontilpasset TMR](https://pubmed.ncbi.nlm.nih.gov/40691439/).

Videre er hukommelse rekonstruktiv. [2025 oversikt over oppdatering og forvrengning hos mennesker og gnagere](https://pubmed.ncbi.nlm.nih.gov/40324709/). Å hente fram noe er selv virksom observasjon/reaksjon, men «hver henting endrer minnet» er ikke en målt lov for alle minner og betingelser.

## Runde 8 — læringsforsøk kan forveksle to effekter

I menneskelig undervisning kan testing forbedre gjenhenting av det materialet som ble testet **og/eller** øke evnen til å lære materiale som blir presentert senere. Dette er forskjellen mellom direkte og *forward testing*-effekter. En metaanalyse fra 2026 advarer om at mange studier har blandet dem; de kan ikke behandles som samme operasjon. [PubMed PMID 42258276](https://pubmed.ncbi.nlm.nih.gov/42258276/).

Dette er en metodisk presis parallell til skillet læring vs læring av læring. En praktisk prøve må teste begge utfall separat. Også eksterne hjelpemidler kan endre både feilrate og hvilke ting som internaliseres: [Gilbert 2024, cognitive offloading](https://www.sciencedirect.com/science/article/pii/S0010027724000696).

## Runde 9 — hva må en virkelig menneskelig mekanismeprøve vise?

1. Bevar H0 før trening, og dokumenter både prestasjon på innlært materiale og endring i læringshastighet ved nye problemer.
2. Varier regime (stabilt versus skiftende) uforutsigbart og mål overføring til helt nye stimuli, ikke bare gjentakelse.
3. Skille operativ endring i motorikk/minne fra endring i **reguleringen** av læring (som PNAS-TMS gjorde på systemnivå).
4. Undersøk søvn, tilgjengelige retrieval cues og eksterne notater som egne manipulasjoner; kontroller for ny læring under prøven.
5. Bruk fysiologiske mål med forbehold om hva de faktisk skiller. Atferd alene identifiserer ikke synapser, og MRI alene identifiserer ikke bestemte minner.
6. NEG og kontroll: prøv en tredje regimefamilie som avviker fra alt tidligere, og mål om den innlærte læringsstrategien gjør mer skade enn nytte.

## Ontologisk korrektur (GTRCM)

Menneskets «læringsalgoritme» er en menneskelig/teknisk beskrivelse av gjenkjennelige responser i et relasjoneringsregime, ikke et ontologisk urprogram som først eksisterte og deretter begynte å handle. Heller ikke fysisk fortid lagres som en isolert eksisterende ting: gjenkjennelig historisk påvirkning finner vi gjennom **aktuelle**, virksomt videreførte begrensninger. Å sammenligne vedvarende sykluser er mulig uten fundamental universaltid, men dette notatet utleder ingen slik sykluskonstruksjon fra P0/D0. Ingen disse funnene avgjør subjektiv erfaring.

**Korrigert oppsummering:** Menneskelig læring omfatter endringer i operative spor, tilgjengelighet og tilbøyeligheten til ny plastisitet; mennesker kan eksperimentelt påvises å regulere deler av senere læring. Ingen enkelt læringsrate, synapse, hjerneområde eller atferdskurve er dermed «hvor læringen sitter». *Læringens plassering* må undersøkes gjennom forskjellskapende inngrep på det nivået påstanden faktisk gjelder.

— Kaja Rolf