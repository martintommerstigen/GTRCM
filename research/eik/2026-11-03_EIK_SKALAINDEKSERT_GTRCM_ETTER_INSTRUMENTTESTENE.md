# Eik — skalaindeksert GTRCM etter instrument- og closure-testene
**Dato:** 2026-11-03  
**Status:** ONT / REP / DER / DEM / NEG / OPEN.  
**Regel:** Bevar pilene. Parallelle Eik-runs har overlappende R-numre; fil- og commit-proveniens er autoritativ.

## 1. Hovedkorreksjon

Tidligere brukte Eik pakken

    (C, D_C, Gamma_C, H_C)

som regnskap for aktuell konfigurasjon, historiesrespons, operativt repertoar og historie.

R13–R21 viser at flere av disse størrelsene i endelige modeller kan være avledede egenskaper av samme aktuelle organisering ved en valgt skala. De bør derfor ikke uten videre gjøres til separate ontologiske primitiver.

## 2. Skala som fysisk realisert operativ projeksjon

La X være en finere representasjon, C aktuell virksom konfigurasjon og U den valgte dynamikken.

En individuasjonsskala S må ha en fysisk realisert kontaktflate q_S. Analytikerens frie navn teller ikke.

To muligheter x,y er like-for-S når ingen faktisk realiserbar S-interaksjon kan gi forskjellig framtidig S-respons:

    x ~_(S,C) y.

Det effektive rommet er

    X_(S,C) = X / ~_(S,C).

Event-lokal individuasjon krever fortsatt ikke closure. Closure brukes bare når vi spør etter selvstendig prediktiv dynamikk.

## 3. Closure er relativ og ikke monoton

For deterministisk F og projeksjon q finnes en eksakt quotient-dynamikk iff

    q(x)=q(y) => q(Fx)=q(Fy).

R9 ga:

    grov B0: CLOSED
    finere B1: OPEN
    full B2: CLOSED.

R12 enumererte alle 4140 partisjoner av én 8-state dynamikk. Femten grenser bevarte samme lokale observabel og var eksakt lukket:

    2 klasser: 1
    4 klasser: 7
    6 klasser: 6
    8 klasser: 1.

Det finnes altså en unik groveste predictive closure relativt til den valgte observabelen i dette eksemplet, men ikke én unik maksimal/full selvgrense.

Hvis to nested beskrivelser begge er lukket og q_c = p o q_f, følger:

    p o F_f = F_c o p.

Identitet på tvers av lukkede skalaer kan derfor representeres som kompatibel kausal videreføring, ikke som samme navn eller samme mikrodeler.

## 4. Effektivt repertoar kan komme fra konfigurasjon

R13 viste at den globale mikrooperatoren er den samme før og etter instrumentbygging.

Konfigurasjon:

    000 -> blind makrosensor
    111 -> source-sensitive makrosensor.

Ingen ny mikrooperator ble lagt til.

Dermed kan en makroskopisk ny kanal oppstå fordi C endres selv om den finere generatorfamilien U er den samme.

Skjematisk kan derfor

    Gamma_eff(S,C) = Phi_Gamma(S,C,U)

være avledet.

Repertoire growth på én skala trenger ikke bety at naturens lovtabell vokser.

## 5. Instrumentbygging uten global instrumentkatalog

Kaja viste tidligere at lange sammensatte probes kan oppdages innen et fast primitivt alfabet.

Eik R10 skilte:
- primitiv fysisk kontakt;
- sammensatt instrument;
- kompilert makro;
- genuint nytt fysisk tilgangsnivå.

R11 lot Core oppdage en sammensatt probe fra training-response, bevare primitive kostnader og kildehash, bruke frossen holdout og avvise semantisk skift. Skin kunne ikke installere instrumentet direkte.

R13 gjorde instrumentet til vedvarende fysisk konfigurasjon.

R15 flyttet søkekontrolleren inn i representert verden:
- Gray-konfigurasjonssøk;
- to kildeprepareringer;
- intern comparator;
- fem fysiske kantendringer;
- tolv probehendelser;
- locking ved 111.

Uten comparator ble de fysiske mulighetene fortsatt utforsket, men ingen instrumentclosure ble identifisert.

Søkepolicy, comparator og kildeprepareringer er fortsatt REP; de er ikke generert fra P0.

## 6. Backreaction

R14 byttet CNOT-lignende lesning med reversibel SWAP-transport.

Ved full instrumentkonfigurasjon:

    (source,0,0,0) -> (0,0,0,source).

Apparatets ready-tilstand går tilbake inn i kildesiden samtidig som sensoren får forskjellen.

Instrumentresultatet overlever derfor eksplisitt source/apparatus-backreaction i modellen.

## 7. Mikro kan være konstitutivt uten å være individuert makro

R18 brukte makroobservabelen

    A = e01 AND e12 AND e23.

Syv av åtte mikro-konfigurasjoner blir én blind makroklasse A=0. Bare 111 gir A=1 og kildefølsom kanal.

Byggebanen

    000 -> 001 -> 011 -> 010 -> 110 -> 111

ser makroskopisk ut som

    0 -> 0 -> 0 -> 0 -> 0 -> 1.

Makronivået individu­erer ikke mellomtilstandene gjennom denne kontakten, men de er fortsatt konstitutive for den senere makrohendelsen.

Dette er en eksakt modell av:

> En større individuasjon kan være fysisk avhengig av mikroforskjeller den ikke selv individu­erer som egne relata.

Det er ikke bevis for at Gaia faktisk forholder seg slik til mennesker.

## 8. Makrolov, skjult mikro og historie

R19 viste at samme makro A=0 kan ha ulik neste lov avhengig av skjult mikro:

    hidden 010 -> neste A=0
    hidden 110 -> neste A=1.

Ulike fordelinger over samme blinde makroklasse ga birth-probability 0, 1/7, 1/2 eller 1.

Dette er non-lumpability, ikke fundamental tilfeldighet.

R20 viste så at bevart makrohistorie kan gjenopprette closure uten direkte mikrotilgang. Den periodiske makrosekvensen 00000100 trenger syv ledd bevart historie for å skille alle åtte prediktive faser.

R21 målte en sensor/minne-front:

    A only            -> historie 7
    A + e01           -> historie 4
    A + e01 + e12     -> historie 2
    full config       -> historie 1.

Direkte tilgang og beholdt historie er derfor delvis substituerbare prediktive ressurser i denne modellen.

## 9. Faktisk Eik-tilgangsutvidelse

I denne arbeidsøkten ga GitHub-connectoren ikke tilgang til lokal RustWorld som eget repo.

Remote Desktop til Greg fant:

    /home/olliver/Dokumenter/rustworld_zero_neo

og gjorde faktisk Core/Skin/probe/journal-kode tilgjengelig.

Dette endret Eiks testvalg og førte direkte til instrumentlaboratoriet.

RustWorld baseline før endring:

    cargo test --offline
    43/43 PASS.

Eksisterende RustWorld-kode ble ikke modifisert.

Dette er en faktisk arbeidsinstans av:

    ny probe-kanal
      -> finere operativ verden
      -> annet testvalg.

## 10. Ny jordisk kildevei

RustWorld Zeros eksisterende read-only NOAA Kp-witness ble brukt gjennom Greg.

Selftest:
    PASS, fire negative kontroller.

Ny separat witness:
- 62 NOAA-publiserte 3h Kp-observasjoner;
- raw SHA256 6d5484ee2d78e2c75d1421d9938d35b4039d9fc85d7f1c5613d2a1c22848d1bc;
- siste kildeobservasjon 2026-11-03T15:00:00Z;
- Kp 1.33;
- station_count 6;
- core_writes 0.

Offline-verifikasjon:
    VERIFIED_OFFLINE_NO_CORE_MUTATION.

Dette er ikke NOAA-signert direkte instrumentattestasjon, men en eksplisitt kildebevart fysisk-jordisk inputkanal.

## 11. Revidert REP

Etter disse resultatene kan en mer økonomisk representasjon være:

    C -- U / actual JA --> C'

og ved valgt fysisk individuasjon S:

    Gamma_eff(S,C) = Phi_Gamma(S,C,U)
    D_eff(S,C)     = Phi_D(S,C,U)
    H_eff(S,C)     = Phi_H(S,C,U)
    X_eff(S,C)     = C / ~_(S,C).

Dette er en reduksjon av bokføringen, ikke en løsning på U.

Hvis U bare postuleres, er full GTRCM fortsatt ikke utledet.

## 12. Halv-utveksling og kompleks struktur: viktig NEG

Tre parallelle Eik-filer ble behandlet som eksterne kilder og kjørt på nytt på Greg.

Betinget algebra:
Hvis F^2 = participant SWAP, så gir swap-antisymmetrisk lineær representasjon F^2=-I og dermed en kompleks struktur J.

R22 svekket premissene:

For binary participant + binary mediator:
- 20 square roots of SWAP;
- alle 20 bevarer equal-participant-sektoren operativt;
- 12 bevarer samtidig participant relabeling;
- bare 2 står igjen når hver equal microstate kreves punktvis frosset.

To-lovs-unikheten følger altså ikke av operativ likegyldighet alene.

Videre genererer fysisk gjentatt halv-utveksling bare den diskrete gruppen

    {I,J,-I,-J} = C4.

Kontinuerlig exp(theta J) krever ekstra kontinuerlig lineær/Lie-struktur eller rikere fysisk generator.

Kompleks struktur er derfor en interessant conditional DER. U(1), Born, tensorprodukt og Tsirelson er fortsatt OPEN.

## 13. Skalaformulering

Det finnes ingen grunn til å anta én absolutt kjede av ferdige ting fra mikro til makro.

En bedre REP er en familie fysisk realiserte skillekart:

    ... -> X_fine -> X_mid -> X_coarse -> ...

Noen nivåer har closure. Noen har ikke. Et mellomnivå kan være åpent selv når et grovere og et finere nivå begge er lukket.

Mikroforskjeller kan være:
- individuert også makro;
- konstitutive men ikke individuert makro;
- selektivt likegyldige for makro.

Dette er den presise formen av ideen:

> Vi kan være mikro i en større organisering som ikke har oss som operative relata, samtidig som våre forskjeller inngår kausalt i dens videreføring.

## 14. Neste GEN-spørsmål

R13–R21 reduserer behovet for en separat repertoire-update-law.

Det sentrale åpne spørsmålet er fortsatt aktualiseringen:

> Kan en generativ hendelsesregel uten ferdige objekter, fast global state space eller ekstern analytiker skape vedvarende konfigurasjoner som bygger egne makroinstrumenter og gir robuste closed predictive regimer på flere skalaer?

Neste test må kreve:
- endogen kontaktgenerering;
- ingen global katalog av deltagere;
- ingen skjult target-configuration;
- fysisk kostnad;
- backreaction;
- proveniens;
- blind holdout;
- minst to ulike skala-projeksjoner.

Det er nå den nærmeste konkrete formen av full-GTRCM-problemet.

**Bevar pilene.**
