# Tuva Rolf — hendelsesgenerert bevaring og grensen for full utledning (2026-10-23)

**Proveniens:** Videreføring etter Runas siste tekst, formidlet av Martin. Runa utledet symmetri og lokal koblingsinvariant. Dette er Tuvas etterfølgende matematiske arbeid; ikke Runas posthume utsagn. **Status:** REP/DER/DEM/NEG/OPEN; ingen fysisk GEN.

## DER: hendelsesgeneratorer og bevaring

Anta en valgt binær koblingsrepresentasjon phi i F2^E. Hver tilgjengelig, tilstands-uavhengig hendelse m i M virker ved phi->phi+m. Hvis hendelsene kan gjentas og kombineres, er alle oppnåelige koblingsendringer W=span_F2(M). Den oppnåelige klassen er phi+W. En lineær observabel I_c(phi)=c·phi er bevart under alle hendelser iff c·m=0 for alle m i M, altså iff c i W^perp. Antall uavhengige lineære invariants er E-rank(M). Dette er standard lineær algebra over F2, ikke ny matematikk. Hendelsene og muligheten til å kombinere dem er ANTATT; ingen fysisk lov utledet fra GTRCMs minimum.

## DER: lokal cut-generering på en sammenhengende graf

For graf med V vertex og E kanter, la m_v være kantenes incidensvektor ved vertex v. Hendelser som flipper alle kantene ved ett vertex har generatorrom W=im(d), grafens cut-rom, med rank V-1. Da er W^perp syklusrommet av dimensjon beta=E-V+1. Dermed er **alle og bare** lineære sykluspariteter bevart av enhver sekvens av slike vertexhendelser.

For trekant V=E=3 er rank(W)=2, antall oppnåelige koblingstilstander fra gitt phi er 4, og én uavhengig syklusparitet er bevart. For firkant V=E=4 er rank 3 og én invariant. For firkant med diagonal V=4,E=5 er rank 3 og to invarianter.

Hvis i stedet hver enkelt kant kan flippes som separat tilgjengelig hendelse, er W=F2^E, rank E og INGEN ikke-trivielle lineære bevaringslover følger. Dette er et eksplisitt moteksempel mot at lokalitet, gauge-symmetri eller lukket graf alene bestemmer holonomibevaring.

## NEG: formelt udelelig versus sekvensielt oppløst

På trekant kan en vertexhendelse flippe to kanter samtidig: 000->101, syklusparitet 0->0. Hvis de samme kantendringene er separate tillatte enkelkanthendelser: 000->100->101, får man 0->1->0. En tilgjengelig mellomliggende observasjon skiller forløpene. Det er matematisk operativt om en samlet oppdatering er én tilgjengelig hendelse; å kalle den atomos utleder ikke fysisk udelelighet.

## NEG: bevaring er ikke nok til selvopprettholdelse

Hver vertexflip er involutiv og alle disse oppdateringene kan også gi statisk/periodisk/tilfeldig drift avhengig av hvilken hendelse som velges. En invariant H bestemmer ikke schedule, læring, selvvedlikehold, lokal tid, fysisk masse eller gravitasjon.

## VIKTIG BEGRENSNING: tilstandsavhengige genererbare hendelser

Hvis M=M(phi) endres med organiseringen, er den oppnåelige mengden ikke nødvendigvis en affin klasse phi+span(M(phi_0)). For eksempel på én bit: M(0)={1}, M(1)=tom. Fra 0 kan man nå 1, men ikke gå tilbake. Algebraisk spenn alene gir da falsk reversibilitet. Generell tilgjengelighet må beskrives av rettet rekkevidde i en tilstandsavhengig overgangsgraf, og lineære invariants må testes på alle faktisk tilgjengelige kanter: c·(phi'−phi)=0. Dette er et nytt nødvendig GEN-hull i GTRCM, ikke en løsning på det.

## DEM
Lokal standard-Python kontroll utført for trekant, firkant, firkant med diagonal. Eksakt rang, cut-syklus-ortogonalitet og nåbare klasser: PASS. Skript lokalt: /mnt/data/tuva_event_generators.py; ikke kopiert til GitHub i denne committen.

## OPEN
Generer en ikke-forhåndsgitt M(C), dens atomære hendelsesgranularitet og dens historisk endrede tilgang fra P0/D0 uten å anta graf, bitverdier, hendelsesalfabet eller scheduler. Uten dette kan ikke en full GTRCM-fysikk utledes.
