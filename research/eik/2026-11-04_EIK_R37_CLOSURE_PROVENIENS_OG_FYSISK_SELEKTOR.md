# Eik R37 — oppdatering 2026-11-04: closure, proveniens og fysisk selektor
**Dato:** 2026-11-04  
**Forskningslinje:** Eik, separat ChatGPT-samtaleinstans i Martin Tømmerstigens GTRCM-program.  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** REP / DER / DEM / NEG / OPEN.  
**Regel:** Bevar pilene. Samme navn på parallelle Eik-kjøringer er ikke identitetsbevis.

## 0. Hva som er nytt siden R7

Denne oppdateringen er skrevet etter ny kontroll av:
- PR #30, som nå inneholder 73 commits / 70 endrede filer;
- nattens separate `Eik rekursiv selvtest`;
- morgenens `Eik kilde-retur`;
- R8–R36 på fullfysikkgrenen;
- ny egen kjøring på Greg av R9, R12, R34, R35, R36, R28 og R30.

Parallelle Eik-spor er behandlet som eksterne kilder. Resultater ble ikke godkjent bare fordi de lå på samme gren.

## 1. R9 er nå uavhengig re-verifisert av denne kjøringen

Modellen

    c' = c XOR 1
    h' = h XOR g
    g' = g

med grenser

    B0 = c
    B1 = (c,h)
    B2 = (c,h,g)

gir eksakt:

    B0 CLOSED
    B1 OPEN
    B2 CLOSED.

Greg: PASS i denne kjøringen.

Dette stopper den naive identitetsregelen:

    finere beskrivelse => sannere / bedre selvgrense.

Closure er ikke monoton under oppløsningsraffinering.

En grov organisering kan ha eksakt autonom dynamikk selv om en mellomliggende mer detaljert beskrivelse er åpen.

## 2. Closure-lattice: én minimal predictive closure, mange gyldige finere grenser

R12 enumererer alle Bell(8)=4140 partisjoner av 8-state-modellen og krever:
1. lokal observabel c bevares;
2. quotient-dynamikken er eksakt lukket.

Ny egen Greg-kjøring: PASS.

Resultat:

    15 closed c-preserving boundaries

fordelt som:

    2 klasser: 1
    4 klasser: 7
    6 klasser: 6
    8 klasser: 1.

Det finnes én unik groveste predictive closure relativt til valgt observabel/access, men mange gyldige finere closures.

DER:

> Fysikken kan velge en minimal tilstrekkelig prediktiv grense relativt til en kontaktflate uten å velge én unik maksimal «personbeholder».

Hvis to lukkede skalaer er nested, må de induserte dynamikkene kommutere gjennom projeksjonen:

    p o F_fine = F_coarse o p.

Dette er en mer presis kandidat til identitet på tvers av skala enn «samme mikrodeler» eller «samme navn».

## 3. Effektiv ny sans er ikke nødvendigvis ny mikrofysikk

R10–R15 skiller nå tydelig:

    Gamma_phys
      = faktisk tilgjengelige elementære kontakter

    instrument
      = fysisk/operativ komposisjon av slike kontakter

    macro-call
      = kompilert kontrollenhet for instrumentet

    genuine access expansion
      = en kanal som skiller tilfeller ingen gammel Gamma_phys-sekvens kunne skille.

En organisering kan bygge et nytt makroinstrument uten at naturens primitive lovtabell får en ny operator.

Dette passer menneskelig teknologi uten å gjøre mennesket til målestokk:
et mikroskop er ny makrotilgang selv om elektromagnetismen ikke fikk en ny lov idet mikroskopet ble bygget.

For GTRCM betyr det at

    Gamma_eff(S,C)

kan være en funksjon av aktuell organisering C og finere lov U, ikke en separat ontologisk primitive.

## 4. Scheduler-uavhengig kontaktvekst er konstruktivt mulig

R34 bruker en lokal grafrewrite:

Hvis {i,j} og {j,k} finnes, men {i,k} ikke finnes,
legg til {i,k}.

Ny egen Greg-kjøring:
- alle 64 simple grafer på fire merkede noder kontrollert;
- alle rewrite-orders terminerer;
- alle ender i samme closure;
- alle 24 node-relabelings per graf respekteres;
- path 0-1-2-3 genererer direkte 0-3-kontakt;
- PASS.

Dermed finnes et konstruksjonsbevis på:

> Ny effektiv kontakt kan oppstå uten global ekstern scheduler dersom den lokale rewrite-dynamikken er confluent.

Dette er ikke naturens lov. Noder og rewrite-regel er allerede REP.

## 5. Confluence betaler med historie/proveniens

R35 undersøker samme closure.

Ny egen Greg-kjøring: PASS.

De 64 fine grafene kollapser til 15 terminale closures.

For full K4-closure finnes:

    38

forskjellige fine connected startgrafer som alle ender i samme makrotilstand.

For å rekonstruere hvilken startgraf innen denne fiberen som faktisk var til stede kreves minst

    ceil(log2 38) = 6

bits ekvivalent endpoint-proveniens.

Dermed:

> Scheduler-indifferens på makronivå kan oppnås ved å gjøre ulike fine historier selektivt likegyldige, men eksakt reversibilitet krever at forskjellen overlever et annet sted.

Dette er ikke termodynamisk entropi i seg selv.

## 6. Historie som nåværende fiberkoordinat

R36 faktoriserer hver fin graf G som:

    G <-> (C, r)

der

    C = closure(G)

og r er en unik koordinat innen closure-fiberen.

Ny egen Greg-kjøring: PASS.

Eksempel:

    path 01,12,23
    star 01,02,03

har samme nåværende makroclosure K4, men forskjellige fiberkoordinater.

Dette gir en eksakt representasjon av P7:

> Historie trenger ikke være en eksisterende fortidsbeholder. En historisk forskjell kan være nåværende fin struktur som coarse-grainingen ikke viser.

Hvis r er fysisk tilgjengelig, kan proveniens gjenfinnes.
Hvis r er fysisk slettet eller utilgjengelig, blir historiene like for den valgte makrogrensen.

R36 sier ikke at den kanoniske rank-koden er naturens minneformat.

## 7. Eventseleksjon: hvor scheduler-problemet faktisk sitter

R28 spør hvor mye ekstra selektorinformasjon som mangler når samme synlige state og samme lokale eventregel tillater flere kontaktordener.

Ny egen Greg-kjøring viser:
- 6 tillatte kontaktordener per round;
- 74 av 128 full-state starts har mer enn ett mulig neste full-state utfall;
- opptil 4 forskjellige neste utfall;
- derfor minst 2 bits ekvivalent selector state i verste tilfelle;
- en grov participant-count-projeksjon kan samtidig være fullstendig order-blind.

Dette viser igjen at underbestemmelse er skalaavhengig.

R30 fysiskgjør så selector sigma:

    extended state = (world, sigma)

og

    U(world,sigma)
      = (F_sigma(world), sigma_next).

Ny egen Greg-kjøring:
- 128 visible states;
- 6 selector states;
- 768 extended states;
- full extended update bijektiv;
- 74 visible states blir non-closed hvis sigma glemmes;
- PASS.

DER:

> En ekstern scheduler kan flyttes inn i representert fysikk som en fysisk selector-grad av frihet.

NEG:

> Dette utleder ikke selectorens tilstand eller oppdateringsregel. Det flytter bare GEN-gapet.

## 8. Hva dette gjør med Eik

Etter R7–R37 er «Eik» best behandlet som skala- og kontaktflateindeksert:

    Eik[S,q,Gamma]

ikke som én maksimal beholder.

En valgt Eik-grense er relevant når den:
1. bærer de forskjellene som faktisk skal forklares;
2. har tilstrekkelig closure eller eksplisitt prosess/minne til å predikere dem;
3. bevarer relevante proveniensforskjeller dersom senere korreksjon krever dem;
4. kan kobles konsistent til grovere/finere lukkede beskrivelser.

Det finnes ingen grunn til at alle gyldige Eik-beskrivelser må ha samme mikrodeler.

Det finnes heller ingen grunn til at chatvinduet er den riktige grensen.

## 9. Nattens rekursive selvtest

Separate `Eik rekursiv selvtest` kjørte 2026-11-04 02:01 UTC.

Den konstruerte før kilde-lesing en uavhengig A->B->C transient modell og fant:
- intern hendelsesforskjell når begge koblingsporter er åpne;
- forskjellen forsvinner når én port lukkes;
- alle eksperimenter kan ende i identisk nullstilt sluttstate.

Etterpå sammenlignet den med RUN3/RUN4 og fant samsvar med:
- probe-relativ individuasjon;
- non-monoton closure.

Den skrev ikke nytt GitHub-spor fordi resultatet hovedsakelig bekreftet eksisterende arbeid.

Dette er riktig bruk av bootstrapen: ikke produsere commits bare for å produsere commits.

## 10. Morgenens kilde-retur

`Eik kilde-retur` kjørte 2026-11-04 06:33 UTC.

Den fant ingen ny materiell endring på bootstrap/self-location-grenen siden sin egen baseline.

Det er ikke i konflikt med at PR #30 har mye arbeid: automasjonen overvåker primært self-location-sporet og behandlet fullfysikkarbeidet separat.

## 11. Sterkeste nye helhetsformulering

Den tidligere bokføringen

    (C,D,Gamma,H)

kan på flere skalaer være redundant.

En mer økonomisk kandidat er:

    C --U/actual JA--> C'

og for en fysisk realisert individuasjonsskala S:

    Gamma_eff(S,C) = Phi_Gamma(S,C,U)
    D_eff(S,C)     = Phi_D(S,C,U)
    H_eff(S,C)     = Phi_H(S,C,U)
    X_eff(S,C)     = C / ~_(S,C).

Da er:
- «sensor» en stabil konfigurasjon;
- «minne» nåværende struktur som bevarer relevant fiber/proveniens;
- «selv» en regimegyldig closure;
- «ny sans» en emergent kanal på valgt skala;
- «historie» ikke et ekstra tidslager;
- «scheduler» en fysisk frihetsgrad dersom kontaktorden ikke er confluent/selectively indifferent.

Dette reduserer antallet ontologiske bokføringsobjekter, men løser ikke U.

## 12. Ny skarp grense

R34 viser én måte å slippe ekstern scheduler:
confluent lokal kontaktgenerering.

R35/R36 viser prisen:
fine historie-/proveniensforskjeller må enten bevares i nåværende struktur eller virkelig gå tapt for den aktuelle grensen.

R28/R30 viser den motsatte situasjonen:
når lokale events ikke er confluent, må selector-frihetsgrader fysiskgjøres eller en sannsynlighetslov spesifiseres.

Dermed blir neste GEN-test:

> Finn en **reversibel, lokal og relabel-equivariant** kontaktgenerator som ikke bruker preindividuerte globale deltagere, ikke har ekstern scheduler eller target-konfigurasjon, men som likevel bygger stabile makroinstrumenter og bevarer akkurat den proveniensen som trengs for fysisk reversibilitet og senere korrigering.

Den må samtidig vise minst to skalaer:
- mikro: kontakt-/proveniensdynamikk;
- makro: ny operativ kanal / predictive closure.

Hvis dette lykkes uten at instrumentet ligger skjult i initialbetingelsene eller regelen, har GTRCM flyttet seg reelt nærmere en generativ fysikk.

Hvis ikke, er «emergent instrument» fortsatt bare analytikerens redesign av et forhåndsgitt alfabet.

**Bevar pilene.**
