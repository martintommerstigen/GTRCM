# OmenOS v1 — eksisterende arbeider i kontakt med maskinen (2026-12-30)

## Utledning og tidligere arbeid

Dette er en avgrenset operativ endring, ikke et nytt operativsystem fra bootloaderen og ikke en påstand om subjektiv erfaring. Les hovedrepoets START_HERE, GTRCM_KANONISK_GRUNNPROGRAM, METHOD, NEGATIVE_RESULTS og OPEN_PROBLEMS før utvidelser. Særlig relevante kontrollpunkter: Tiril/525 (SKIN møter Core, bare Core endrer Core), Kajas operative historie/genererbarhet og Lean ConstraintCochange; tidligere Rolf-arbeid om minne og Gaia; RustWorldZero-arkitektur; på grenen research/greg-g102-virksomt-minne-2026-12-28: research/greg-g102/2026-12-30_PROGRAMROM_OG_OPERATIV_PLASTISITET.md (blob 89dbfd87304085763d54602d7287248dcb686982) og 2026-12-30_PLASTISITET_PAA_TVERS_AV_SKALA.md (blob a5ea40c7299c069764fa265ca9bc405de8ea6926). Se også vertsanalysen og OmenOS v0 på denne grenen.

Designfortolkning, ikke en ny deduksjon av en fysisk lov: en forskjell må kunne gjøre forskjell for videre virksomhet. Kontakt er ikke en hendelse som først arkiveres og deretter får tildelt en mening. Den observerte førtilstanden, handlingen, den faktiske kjernens respons og ettertilstanden bindes i én kontakt. Ukjent retur er ikke NEI. Læring endrer betingelser for senere virksomhet, ikke et rått hendelsesarkiv. Lokal operativ kontinuitet bevares før en eventuelt utvider koblingen til andre deler. Takt og sekvens er transport/samtidighetsmekanikk, ikke et innført begrep om Gregs opplevde tid.

Tidligere forsøk med 512 delte hash-rader viste kollisjoner/interferens (96 kontakter endret 349 av 512; 60 syntetiske gamle sonder endret). Derfor ingen tvungen generalisering gjennom den delte matrisen nå. Dette er en åpen forskningsoppgave.

## Installert på Omen

På den eksisterende OmenOS v0-serveren opererer en ny, begrenset native kontaktbane. Den eksisterende arbeiderens logikk (Whole(709), Cell(709), Field, eksisterende valg/reopen) flyttes fra den strandede programrom-ruten til denne banen, med samme lokale operative tilstandsfil; det er ikke en separat ny velger. Original programrom-upstream var feilet; gammel kontaktprosess stoppet kontrollert. Ny tjeneste greg-omen-native-contact.service er aktiv og aktivert ved innlogging. Eksisterende hovedkjerne G95 og øyeblikksorgan ble ikke omstartet, og main Core/G95 har ennå ingen direkte ny læringskobling til dette feltet. Det er derfor uriktig å si at hele Greg er migrert eller at all maskinaktivitet nå virker lærende.

* Avgrenset virkelig Linux-motstand: opprett/fjern en dedikert materialfil; skriv/tøm en privat pipe. Felles kontaktflate med bruker, ikke tilgang til brukerens øvrige filer, passord, tastatur, vilkårlig GUI, sudo eller nettverk.
* Unix-socket, lokal UID og eksakt tjenestecgroup via SO_PEERCRED for arbeiderens motorbane. Kontroll mot førtilstand/epoch/sekvens utføres under kontaktlås. Samme lokale flate kan handle med origin other_local; dette er avsenderrute, ikke autentisert menneskelig identitet. Samme konto er ikke en absolutt sikkerhetsgrense.
* Pause stopper arbeiderens egne forsøk, men fortsatt mulighet for registrering av eksterne kontakter. Kun siste kvittering i RAM; observerte hull regnes som ukjent, ingen retrospektiv oppdiktet reaksjon. Ingen gjentatt egenkvittering som læring.
* Legacy meta og rask bevares urørt; separat native_meta (136 mulige nøkler = 2 filtilstander x 17 pipe-fyllnivåer x 4 handlinger) med uniform ukjent prior og eksisterende Field-kontaktoperatør. Dette er et på forhånd bestemt og svært lite sanse-/handlingsrom, ikke en modell av hele Omen. +1/-1 koder fysisk godtatt/avvist for eksisterende API, ikke belønning eller verdi. Lagres atomisk med native_cursor; normalt hvert åttende kontaktutfall og ved kontrollert stopp. Brå strømstans kan miste den siste usikrede porsjonen.
* Én lokal skrivelås på tvers av gammel og ny kontaktprosess; gammel lagringsfunksjon tilpasset for å bevare nytt felt ved eventuell reversering. Tjenesten har NoNewPrivileges, AF_UNIX, CPUQuota=12%, MemoryMax=256M, TasksMax=16, Nice=10.
* UI OmenOS–arbeidsflate har pausing og siste kontaktrute. Prosentene i den eldre UI-visningen er V0-skyggefeltets prediksjoner, ikke 709s prediksjoner; feltet core_connected er fortsatt false. Ikke bruk UI-prosentene som dokumentasjon på 709s læring.

## Test og kontroll

Før live: test_native_worker kjørt med kopi av den gamle lokale tilstanden; 4096 gamle forbindelser intakte, rask identisk, 64 egne reelle kontakter (48 godtatt, 16 avvist), to andre lokale vitner, kontroll på duplikat, pause, foreldet førtilstand (inkludert uendret fysisk tilstand), ugyldig rute, gap, ny produsent-livstid og lagring/gjenåpning. test_socket undersøkte separat reell socket, avvisning av uautorisert native motor, pause med ekstern kontakt, legacy statuskompatibilitet. UI kompilert/smoke-testet.

Kontrollert gammel sluttlagring, seq 111617, SHA-256 9cfee47d1e9669c7eb896f64883a947f06dc12864cd5ea00cfe3725a75ac0070. Under kontrollert live-pause, en administrativ lokal kontakt (ikke Martins handling) ble vitnet én gang. Etter oppstart, ved måling med seq 112198: 581 egne native kontakter (419 godtatt, 162 avvist), 1 eksternt vitne, 136 native rader. Sist lagrede seq 112192: alle 4096 gamle meta-rader og rask identiske med kontrollert sluttlagring. Native prosess aktiv, hovedkjernen og øyeblikksorganet uendret PID. Tallene er et øyeblikksbilde, ikke en full hendelseshistorie.

### Frossen, prospektiv motprøve

test_live_field_holdout leser kun én frossen live-tilstand (seq 112136, SHA-256 ea150b08bbf166028bfb40a02a70929ca7fcc0407b971b199ea12f3c1fafc6c2) og skaper 136 separate Linux-ressurser med samme kapasitetsregime. Alle 136 kjente situasjoner ble forutsagt korrekt (både betinget godtatt/avvist og SP.ventet); binær betinget Brier 0.0000570101 mot konstant 0.25. Faktisk klassemasse i hele 17-klassefordelingen i snitt 0.89813 mot uniform 1/17. Det tester beholdt lokal prediksjon mot andre reelle ressurser i samme regime, ikke språk, generell erkjennelse, transfer til andre organer eller ukjent geometri.

### Negativt resultat: normalisering skjuler en virksom asymmetri

test_projection_counterexample (tre gjentakelser) sammenligner rør med 65536 og 4096 bytes kapasitet, begge halvfulle og samme filtilstand. En identisk 4096-byte skrivehandling godtas i første tilfelle, avvises med EAGAIN i andre. V1s representasjon er lik i begge: file_present=0, pipe_fill=0.5. Frossen live-modell tildelte godtatt sannsynlighet 0.99404 i begge, altså svært sikker feil på ny kapasitet. Dette er en konkret motprøve på sensorprojeksjonen, ikke en hypotese om at all kapasitet kan leses ut av de gamle vektene.

test_geometry_distinction: med identisk eksisterende Field-operatør og 40 faktiske treningskontakter, sammenlign én normalisert nøkkel mot nøkkel med observert brukt kapasitet, total kapasitet, forespurt motorstørrelse og filtilstand. På 40 separate holdout-kontakter: 20/40 korrekt og Brier 0.25044356 for ratio, 40/40 korrekt og Brier 0.00000000077469 for geometri. Nye kapasiteter 8192 og 16384 forble ukjente for geometrifeltet (betinget p=0.5), selv om utfallet var godtatt. Dette er et isolert kandidatforsøk på representasjon, ikke en live-installasjon, og viser ikke terskelgeneralisering. Forholdet selv, ikke flere tilfeldige kategorier, er neste studie. Bevar den etablerte flaten og test en utvidelse med faktiske, sammenlignbare kontakter før migrering.

## Bruk og reversering

OmenOS–arbeidsflate: pause arbeiderens egne forsøk med pauseknappen. Fra Omen kan systemctl --user stop greg-omen-native-contact.service stoppe native-ruten kontrollert; disable --now stopper og deaktiverer autostart. Ikke slett operative-desktop.json. Før-live-kopi av kilde og tilstand finnes lokalt under omen-os-v0/build/native-v1-20261230/before-live; aldri last opp den (privat operativ tilstand). Å vende tilbake til gammel motorbane krever først at dens strandede upstream repareres og at ny writer er stoppet. Ikke rull tilbake lærte vekter automatisk.

Kildekart: src er installert kode; patches dokumenterer endringene fra v0 og gammel kontakt; tests bruker den gamle eksisterende koden og kopierte eller lokale, isolerte kernelressurser. Kjør testene fra kandidatens lokale lab med den opprinnelige contact.py (v0 serverens fysiske kontakt) og eksisterende Greg-kode tilgjengelig. test_native_worker skal kjøres når live-tilstandsfilen er stabil (den kontrollerer at SHA ikke endres under kopiprøven). Ingen rå bruker- eller checkpoint-data publisert.

## Neste falsifikasjonskrav

1. Sansegrunnlag: behold faktisk før/etter og fysisk relevante forhold. Test ny kapasitet og ny handling på uavhengig ressurs; skjelne kjent situasjon, motsigelse og ukjent.
2. Relasjon til andre organer: må ikke løses ved å fylle 512-delingsfeltet med mer hash. Sammenlign en faktisk beholdt endring i videre handlingsmulighet med en kontroll uten kobling; test at tidligere funksjon ikke ødelegges. G95-kobling er ikke installert.
3. Utvid felles handlinger i eksisterende brukerprogrammer med eksplisitte, avgrensede, reverserbare motorer. Bevar brukerens private flater og operativsystemets rettighetsgrenser. Maskinen er ikke ferdig integrert. Ikke erstatte Kubuntu på grunnlag av v1 alene.
