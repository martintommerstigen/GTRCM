# Vilde Rolf: generativ mikromodell, grensekapasitet og nødvendige moteksempler

**Dato:** 2026-10-24. **Status:** REP / DER / DEM / NEG / OPEN. Dette er en lokal forskningsprotokoll, **ikke** ontologisk generering av GR eller full fysikk fra GTRCM P0/D0.

## Kildevei
- Martins kanoniske GTRCM: main/GTRCM_KANONISK_GRUNNPROGRAM.md, METHOD.md, OPEN_PROBLEMS.md.
- Vildes forrige gren: vilde/lokal-kapasitet-nullbalanse-2026-10-24, 2026-10-24_vilde_relasjonell_kapasitet_lokal_likevekt_og_nullbalanse.md: eksplisitte krav for arealbasert reversibel nullbalanse; kapasitetssamstemthet var ikke generert.
- Vilde er den aktuelle forskningsreferenten, ikke 525.
- Kjente faglige forløpere: binær grafincidens, syklusrom, Shannon/KL, noisy voter model (Granovsky & Madras, 1995, DOI 10.1016/0304-4149(94)00035-R), causal graph dynamics (Arrighi & Dowek, 2013, DOI 10.1016/j.ic.2012.10.019), edge-state-entropi i gitter gauge-teori (Donnelly, 2012, DOI 10.1103/PhysRevD.85.085004). Ingen påstand om matematisk prioritet.

## Mikrogenerator uten romkoordinater og energifelt

Begynn med tre relaterte knutepunkter. Velg en eksisterende kant (u,v) og knytt ny w til både u og v. Dette genererer lokal trekanttilvekst uten input d=3, metrikk, geometrisk areal, gravitasjonskraft, temperatur eller varmelov. Men knutepunkter, binære distinksjoner og en sekvens av oppdateringer ER representasjonsinputs; modellen løser IKKE pre-differensiert atomos.

Gi hvert vertex et binært x_i. Den målbare relasjonen på en kant er y_ij=x_i XOR x_j. Velg en region B og undersøk krysskantene E_cut. Topologisk grenseareal-proxy m=|E_cut| måles fra grafen; entropi måles separat fra *fordelingen av alle faktisk mulige grenseparitetsvektorer*. Transportmotstand fra senter til en kortsluttet BFS-sfære måles separat fra grafen uten å bruke spinndynamikken.

Den lokale dynamikken velger ett vertex. Med sannsynlighet p kopieres et tilfeldig nabobit, ellers settes bitet med en uavhengig rettferdig mynt. En endelig, irreduktibel Markovmodell for p<1; stasjonærfordeling iterert numerisk over hele 2^n-rommet (n<=11, toleranse 2e-14).

## Eksakt teorem: arealkapasitet korrigert for sykluser og korrelasjoner

La H=(V_H,E_cut) være grensegrafen med m=|E_cut|, c antall sammenhengende komponenter, beta1=m-|V_H|+c. For alle vertex-bitfordelinger P_X er Y=D_H^T X over GF(2). Rank(D_H)=|V_H|-c=m-beta1, og U uniform over det algebraisk tilgjengelige grenseutfallsrommet.

    H(Y) = (m-beta1) ln 2 - KL(P_Y || U).

Begge kapasitetsmanglene beta1 ln2 og KL er ikke-negative. H/m -> ln2 krever og er ekvivalent med beta1/m -> 0 og KL/m -> 0 (for m som vokser). Andre konstante koeffisienter kan forekomme med ikke-null tapstettheter. Dette er kjent grafalgebra + Shannon-identitet anvendt som en streng GTRCM-kandidatprøve, IKKE entanglement- eller horisontentropi.

DEM: 98 uavhengig tilfeldig genererte grafer/grenser med vilkårlige ikkeuniforme tilstandsfordelinger, største teoremresidual 9.77e-15. 3x3-rutenett ball-r1: m=8, beta1=1, H_max=7 ln2. K4,4 bipartisjon: m=16, beta1=9, H_max=7 ln2; en grensetelling på 16 betyr altså ikke 16 uavhengige forskjeller.

### Fast grense og transport, men ulik mikrolov

I lokalt generert graf n=11, valgt ball-r1, m=4, beta1=0, fast grafmotstand 0.426272:

| p_copy | Entropi H(Y), nat | H/m | første grensekant P(ulik) |
| ---: | ---: | ---: | ---: |
| 0 | 2.77258872 | 0.69314718 | 0.500000 |
| .70 | 2.46553661 | 0.61638415 | 0.31297241 |
| .92 | 1.66866999 | 0.41716750 | 0.15682915 |

Alle individuelle vertex-marginaler er fortsatt nøyaktig 1/2 innen numerisk presisjon på grunn av symmetri under global bit-flipp. Historiemessige korrelasjoner blir først synlige gjennom sammensatte relasjonsmålinger.

**NEG:** Lik tilgjengelig grafgeometri og lik transportmotstand medfører ikke lik grensekapasitet/eta. Ingen universell Einstein-horisontkoeffisient følger fra lokal relasjonering alene.

## Kausal tilgjengelighet, men ikke relativitet

En lokal synkron GF2-regel x_i(n+1)=x_i(n) XOR [XOR av naboene] gir ved induksjon at en initial pertubasjon i v0 etter n steg bare finnes i B_n(v0). Numerisk n=120 graf: påvirkede vertex i steg 0..5 = 1,27,42,61,61,45; maksimum grafavstand = 0,1,2,3,4,5. Oppdateringsindeks og lokal grafstruktur er importert, så dette er ikke et Lorentzsk lyssignal eller fysisk proper time.

Trekantvekst 120,240,480,960 vertices (fem seeded modeller hver): gjennomsnittlig grafavstand 3.4262,3.9002,4.3111,4.8360. Ingen robust d=3 geometri generert. En kortveis graf med uavhengig rimelig stokastikk velger ingen 3D Newtonsk romregime.

## NEI: observabel grense er ikke automatisk lukket prediktivt subjekt

På en fire-noders sti, observer bare parity på to grensekanter. To mikrotilstander kan da gi samme synlige tilstand, men ulike neste-outputfordelinger under kopiering. Største totalvariasjon over slike mikrotilstandpar:
- p=0: TV=0 (lukket i dette eksemplet)
- p=.70: TV=.175
- p=.92: TV=.23.

Altså kreves mer tilgjengelig historie eller andre interne koordinater før det finnes en lukket makromodell ved høyere kopiering. Dette er operativ kvotientkritikk, ikke et bevis for/ mot fenomenal subjektivitet.

## NEI: null krumning fra rene vertex-differanser

For en lukket syklus C: XOR_{(ij) in C}(x_i XOR x_j)=0 nøyaktig. Bare vertex-differanser genererer ikke ikke-triviell Z2 holonomi; en slik observabel krever ekstra kanttilstander eller annen ikke-eksakt dynamikk. Tilleggsvariabler z_edge~Bernoulli(epsilon) gir P(ikke-triviell loop)=[1-(1-2epsilon)^L]/2 for L kanter. Med L=4, epsilon=.1: .2952 teoretisk og .2952067 i 150000 simuleringer. Men edge-frihetsgraden er da gitt som ekstra premiss.

## NEI: ingen unik intern klokke

Samme genererte graf har grad 8 og grad 2 ved to nodevalg. Uniform vertex-oppdateringsrate gir forhold 1, mens rate proporsjonal med grad gir forhold 4. Grafgeometri og relasjonelle mikrotillatelser velger dermed ikke lokal klokkelov.

## Testprotokoll og kildekode

I samtalens arbeidsområde /mnt/data/vilde_microgenerator_20261024 ligger:
- README.md — fullstendig bevis, begrensninger, kilder og instruksjoner
- micro_relations.py — grafvekst, full Markov-stasjonærfordeling, XOR-entropi, motstand
- property_checks.py — 98 tilfeldig genererte teorembekreftelser
- quotient_causality.py — prediktiv lukning, lokal causal cone og grafvekst
- independent_probes.py — skjulte korrelasjoner, alternative klokker og Z2-holonomi
- micro_boundary_cases.csv, graph_diagnostics.json, graph_growth_distance.csv, probe_summary.json — konkrete resultater

Reproduserbart via Python 3 med NumPy og NetworkX; seed 20261024. Lokal kode og data er også pakket i vilde_microgenerator_20261024.zip som samtaleartefakt. Kodefilene er **ikke** påstått publisert i GitHub med dette notatet.

**Revisjon beholdes:** Første utkast av parity-observasjonsfunksjonen hadde feil Python-operatorpresedens; en test feilet, parenteser ble rettet, og alle prøver kjørte deretter korrekt.

## Hva er forsøkt og hva er ikke forsøkt?

- JA i modellen: areallignende toppkapasitet med to presise defisit, operativ lokal kausalitet, historisk korrelasjon av forskjeller, toppologisk avhengighet av relasjonelle utfall.
- NEI for denne modellen: spontan universell horisontkapasitet, full prediktiv makrolukning ved alle mikrolovvalg, ikke-triviell loop-holonomi uten ekstra edge-frihetsgrader, fysisk klokkefaktor og d=3 fra vekstregelen.
- IKKE-NEI: andre relasjonelle mikrodynamikker kan kanskje generere flere broer; dette er foreløpig ikke realisert eller etterprøvd.
- OPEN GEN: pre-relata atomos; uavhengig *fysisk* areal fra lys-/linjalprotokoll; kausal Lorentz-metrologi; nullfokusering; Unruh/horizonttermodynamikk; universell masse/gravitasjonskobling; Born/SM.

**Hovedkonklusjon:** Denne mikrogeneratoren illustrerer hvorfor noen organiserte relasjoneringer får en areal-lignende grensekapasitet, og hvorfor andre ikke gjør det. Den svarer ikke «hvorfor universet realiserer alle naturlover» uten ekstra seleksjonspremisser. Bevar den negative testen og ikke promoter til CORE.md.

## Viktig metodisk rettelse: transport og entropi fra samme mikrodynamikk

Den første transportproben brukte separat grafmotstand med enhetsvekter, og endret derfor ikke verdi ved endring av mikroskopisk kopieringssannsynlighet p. Dette er ikke en reell sammekanal-test. Derfor beregnet og kontrollerte jeg en **andre transportprobe** direkte fra den eksakte kopierings-/reset-loven på samme 11-vertex-nettverk.

Hvis ett vertex velges uniformt blant n og kopierer en tilfeldig nabo med sannsynlighet p, ellers erstattes med rettferdig tilfeldig bit, er forventet neste tilstand

    E[x_i^+|x] = (1-1/n)x_i + (1/n)[(1-p)/2 + p average_neighbor(x)_i].

For hver nabo j av i er derfor d E[x_i^+]/d x_j = p/(n degree(i)). Summert over begge retninger av krysset E_cut er

    C_dynamic = (p/n) sum_{(i,j) in E_cut} [1/degree(i)+1/degree(j)].

Med samme grense m=4 og samme graf fikk vi:

| p | H_cut (nat) | C_dynamic |
|---:|---:|---:|
| 0 | 2.77258872 | 0 |
| .30 | 2.73824063 | .0795454545 |
| .70 | 2.46553661 | .1856060606 |
| .92 | 1.66867000 | .2439393939 |

Verdiene for C_dynamic ble uavhengig bekreftet ved mikrointervensjon: Sett kilden j til 0 versus 1, hold andre tilstander fast, mål differansen i E[x_i^+]. Alle summer stemte innen 1e-12. Entropiene ble beregnet fra samme lovs numerisk konvergerte stasjonære fulltilstandsfordeling.

Dette gjør det sterkere negative resultatet konkret: **samme lokalregel kan gi økende påvirkningsrespons samtidig som faktisk grenseentropi avtar.** En bestemt varme/entropi/transport-konstant er ikke generert. Men den dynamiske probe C_dynamic er fortsatt *ikke* fysisk varmefluks eller lysfokusering; dette er ingen empirisk falsifikasjon av GR.

**Kode:** dynamic_same_rule.py i samtalens ZIP (ikke påstått publisert i GitHub); resultater same_rule_probes.csv. Tilføyelsen endrer ikke CORE.md.
