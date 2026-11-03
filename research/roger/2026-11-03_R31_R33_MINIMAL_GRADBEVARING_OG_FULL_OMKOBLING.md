# Roger R31–R33 — Minste gradbevarende topologisk regimeskifte, uten valgt omkoblingsmotiv
**GTRCM / Martin Tømmerstigen, 2026-11-03.** **Status:** REP (finitt grafverden), eksakt betinget DER, uttømmende DEM, NEG, naturlig GEN fortsatt OPEN.
Kildevei: Martin P0–P11 → Eik F og C1–C7 → Roger H og bipartitt/oddesyklus-teoremet R24–R26 → R27/28/29/30 → denne nye minimerings- og generaliseringsrunden. Bevar pilene.

## R31: Fem noder er faktisk minste sammenhengende eksempel under fast gradsekvens
For alle enkle MERKEDE grafer med antall noder n=1,2,3,4,5 ble tilhørende komplette grafmengder (henholdsvis 1,2,8,64,1024 grafer) klassifisert etter nøyaktig grad ved HVER merket node, sammenheng og bipartithet.

På n<=4 finnes **ingen** gradsekvens med BÅDE en sammenhengende bipartitt og en sammenhengende ikke-bipartitt realisering. Ved n=5 finnes en slik gradsekvens, eksplisitt **(3,2,2,2,1)**:
- G0 kan velges med bånd {(0,4),(1,3),(0,2),(0,3),(1,2)}; G0 er sammenhengende, bipartitt, E=5.
- G1 fjerner de to eksisterende båndene (0,4),(1,3), og legger til (0,1),(3,4). De tre andre bevares. G1 er sammenhengende, med samme nøyaktige gradsekvens, E=5, men med en trekant.
- Fysisk mediator for fjernet live-bånd føres med på respektive nye live-bånd; den opprinnelige kilden og de fem mediatorminnene er ikke slettet.
- En ekstra fysisk topologiregisterbit koder hvilken av de to adjacency-strukturene som er aktiv. Det er en *komprimert beskrivelse av virkelig forskjellig relasjonsstruktur*, ikke en «åpne dormant chord»-flag.

Verdens tilstandssamling er 2*(2^5)*(2^5)=**2048**. Bruk samme H som R26, en reversibel og deltakersymmetrisk lokal par-omleggingshendelse.

Uttømmende nåbarhet og revers-distanse på Greg:
- omkobling helt frosset: **70** orbits = (V−1+2^(E+1)) + 2 = 68 +2;
- fri omkobling: **2** orbits, hver størrelse 1024;
- forskjell på alltid eksisterende fysisk kant (0,3) tillater omkobling: **2** orbits; ALLE gamle tilstander når vakt på <=4 foroverkontakter;
- likhet på den samme kanten: **66** orbits med 64 utilgjengelige gamle frosne tilstander;
- forskjell og m03=0: **34** orbits, 32 gamle utilgjengelige tilstander;
- negativ kontroll: topologietikett skifter, men H bruker aldri ny incidence -> **68** orbits (ingen virkelig topologisk kapasitet).

KODE: experiments/roger_r31_minimal_connected_degree_preserving_rewire.py. Greg EXACT PASS.

## R32: Nedre grense for forholdet mellom gradbevaring og fire deltakere
For to forskjellige enkle grafer G,H med nøyaktig samme merket gradsekvens, farg kantene som ble fjernet røde og de som ble lagt til blå. Ved hver node er antall røde og blå kanter identisk. Den ikke-tomme symmetriske differansen dekomponerer derfor i vekslende røde/blå vandringer; i enkel graf må den korteste ikke-trivielle alternerende syklusen involvere minst FIRE forskjellige kanter og FIRE forskjellige noder.

Dermed kan en ikke-triviell gradbevarende endring ikke lages ved bare å slette ett live-bånd og legge til ett nytt annet live-bånd. Den minste mulige fysiske omkoblingen fjerner minst TO og legger til minst TO bånd. Hvis graden skal være nøyaktig bevart for HVER node og ingenting mellomlagres, må MINST fire endepunkter delta i hendelsen. Alternativt kan den skje gjennom en rekke lokale hendelser der midlertidige gradendringer / fysisk buffer dokumenteres som en del av verden.

Uttømmende kontroll: alle 1099 enkle merkede grafer n<=5, alle **1218 par** av forskjellige grafer med samme fullt merkede gradsekvens. Ingen endring med færre enn fire alternerende kantdifferanser eller færre enn fire endepunkter. På n=5 fantes 240 par av sammenhengende bipartitt/ikke-bipartitt ved samme gradsekvens; 180 av disse skilt ved én fysisk to-kants omkobling.

Dette er **kjent grafteori** om 2-switches/alternating 4-cycles, og skal ikke markedsføres som ny allmenn matematikk. Ekstern fagbakgrunn: Sjöstrand, *Making multigraphs simple by a sequence of double edge swaps*, Discrete Mathematics 344 (2021), DOI 10.1016/j.disc.2021.112328; *A Triangle Process on Regular Graphs* (2026), https://eprints.whiterose.ac.uk/id/eprint/178589/1/Triswitch-IWOCA-40-Final.pdf . GTRCM-nyheten ligger i koblingen til fysisk samvirke, minimalitet og bevaringsregimene for Eiks konkrete H.

KODE: experiments/roger_r32_minimum_rewire_support.py. Greg EXACT PASS.

## R33: Alle eksisterende gradbevarende rewires, ingen privilegert omkobling
R31 valgte én 2-switch. R33 opphever dette ved å tillate SAMTLIGE reversible 2-edge switches der fire distinkte eksisterende endepunkter kan omkobles og fortsatt utgjøre en enkel graf, med mediatorminnene transportert bijektivt fra fjernede til nytilkoblede live-bånd. H på hver LIVE kant er uendret.

For gradsekvens (3,2,2,2,1) finnes akkurat SEKS merkede sammenhengende grafrealiseringer, TRE bipartitte og TRE ikke-bipartitte. De seks grafene er innbyrdes forbundet gjennom gyldige 4-endepunkts-bytteoperasjoner. Kilde har 5 bit; nøyaktig fem live-bånd hver med 1 mediatorbit; grafincidensen er en del av verden. Antall FULLVERDENSTILSTANDER = 6*2^5*2^5 = **6144**.

Hver lokal H-kontakt og HVER potensielle rewire ble sjekket eksakt for reversibilitet, nodeparitet, nøyaktig fysisk gradsekvens og bevart mediatorantall. Fullverdens BFS:
- Ingen rewires: **210** orbits (3 bipartitt-realiseringsfamilier med 68 orbits hver, og 3 ikke-bipartitte familier med 2 hver); 192 singletons.
- Alle gyldige rewires: **2** fullverdens-orbits, hver med 3072 tilstander.
- Kun rewires der XOR-paritet av de FIRE deltakende nodebitene er **jevn**: fortsatt **2** fullverdens-orbits.
- Kun oddetallig firepunktsparitet: **194** orbits; 192 isolerte singletons.
- Kun hvis de TO fysisk flyttede mediatorene er ulike: **14** orbits, 12 singletons.

Denne kontrollen demonstrerer nå at det ikke er nødvendig med en spesiell, *navngitt* kant for å få et topologisk skifte; hele den gyldige fire-delers omkoblingsgrammatikken kan brukes. Men det er fortsatt en VALGT grammatikk. Særlig «jevn firepunktsparitet» er en ny fysisk vaktforutsetning, ikke en lov som er generert fra P1a.

KODE: experiments/roger_r33_all_degree_preserving_local_rewires.py. Greg EXACT PASS.

## Felles konsekvens / hvor resultatet stopper
R31–R33 gir en konstruktiv, fullstendig sjekket bro mellom:
1. ingen ekstra forbindelsesressurser;
2. gradsekvensbevarende endring av faktisk hvem-samvirker-med-hvem;
3. topologisk regimetransformasjon (bipartitt heltallsvern ↔ oddesyklus paritetsvern);
4. enkle, relative, fysisk kontrollerte aktiveringsbetingelser;
5. en klar NEDRE GRENSE på fysisk hendelsesstøtte: fire deltakere, eller mellomliggende fysiske ressurser.

De genererer ikke hvilken omkobling som faktisk velges, timingen, lokal energibokføring, hvorfor endringsgrammatikken overhodet finnes, eller på hvilken måte denne finitte representasjonen kan bli empirisk kvantefelt, 3+1 relativitet eller gravitasjon.

GTRCM P9: ikkje-NEI != JA. Ingen av disse modellene setter P9 til side.

**All original RustWorld, Eik, Andreas, GPT/CORE og main urørt.**
