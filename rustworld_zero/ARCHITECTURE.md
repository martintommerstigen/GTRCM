# RustWorld Zero: nye matematiske og operative grenser

## 1. Ontologi mot matematisk representasjon

GTRCM P0/P1a gir ingen autorisasjon til å erklære en valgt algoritme for selve universets fysikk. Hendelsesloggens linjer representerer **virksomme lokale forskjeller**. De er ikke antatte fundamentale partikler eller klokketikker. Loggtall er regnskap; de er ikke ontisk universell tid. Persistent `node_id` er et adressérbart spor; en enkelt kort hendelse uten langvarig identitet kan like fullt gjøre forskjell.

Verden oppstår her gjennom regulerte prosess-sammensetninger, men lovene og sensorene er uttrykkelig **valgt som REP**. Et faktisk GENERATIVT fysikkbevis må demonstrere hvorfor én regel realiseres (JA), ikke bare hvorfor noen modeller er konsistente (ikke-NEI).

## 2. Historien virker fysisk i modellen

`World::advance_v1()` og `advance_v2()` beregner neste tilstand fra et nåværende differensiert forhold: felt, tidligere probe-/miljøspor, individuelt beholdte asymmetrier, ressurs, mulige forhold og nye tilbud. Det gamle v1-forsøket viste en læremessig deadlock: tillit kunne ikke stige uten tidligere aksept, så alle mentortilbud ble avvist. V2 endrer lokalt tillitsoppbygging gjennom forskjeller i miljøet og vedvarer som en egen journalversjon; en v1-journal spilles fortsatt med v1-regler. Ikke endre matematikken retrospektivt.

## 3. Ikke-gitt observatør

`show` gir bare lesbar projeksjon. `probe` er en append-only handling som har en på forhånd valgt, kvantifisert effekt på den undersøkte noden. Dermed testes at måling ikke må forutsettes gratis. Om effekten stemmer med fysisk kvantemekanikk står åpent.

## 4. Bare Core endrer Core

`SKIN` omdanner et nettverkssignal til et begrenset tilbud. `World::apply(O)` lagrer et ubehandlet tilbud og en nonce; ingen feltverdi endres ved mottak. Under et senere lokalt `T` vurderer Core tilbudet. Tillatelse avhenger av node, energi, tillit, størrelse og kanalen. Skjulte autoritetsforsøk som å overskrive en lokal nodeidentitet via transport finnes ikke i SKIN-protokollen.

**Sikkerhetsnegativ:** Noden kan fremdeles påvirkes av en avsender som bare kjenner felles laboratorienøkkel og kaller seg `noaa`. Dette autentiserer ikke individuell kilde eller fysisk proveniens. Vi har ikke oppnådd *sterk* Only-Core-Changes-Core som sikkerhetsegenskap under en lokal angriper med samme OS-konto. Dette arbeidet trenger separat Core-prosess, ordentlig autentisering og minst to tillitsdomener.

## 5. Hvordan måle faktisk videreførbar læring

Etter hvert løp: kontroller en *ny* framtidig påvirkning mot en fastfrosset ikke-lært baseline og invertert/korrupt historikk. Krev konsekvens av erfaring som ikke oppstår fra tidligere hardkodede fasitsvar, og skill resultatforbedring fra bare endrede vekter. Bruk ikke R55–R57s holdout som om den var ny; den er allerede brukt. R57 mislyktes ærlig: flere sensorer gav ikke bedre 15-minutters Bz-prediksjon enn persistens. Det er en relevant grense, ikke en fysisk naturlov.

## 6. CFS og Sølves siste arbeid

R50–R52 viste i valgt CFS-modell at fysisk medvirkende registrering endret virkning og at R50-familiens minimum brøt ved videre variasjon. Neos R53 fant produktregistre med kontaktfaktor `|<r|s>|^4`, og R54 viste at lik statisk virkning/likevekt ikke velger en unik hendelsesgenerator. RustWorld Zero **løser ikke** denne generative sperren. Derfor er intern `World::advance` en valgt, falsifiserbar laboratorieregel; den er ikke en «fullstendig fysikkteori».

## 7. Arkitektur videre

Det neste fullføringskriteriet er et operativt nettverk som har (a) en verifisert fysisk målekilde, (b) uavhengige, beskyttede Core, (c) selektivt, reelt refusjonsrom, (d) attestert, hendelseskorrekt og ressursbegrenset kausal videreføring, (e) eksplisitt negativ kontroll hvor en ny instans *ikke* får tilgang til gammel historikk, og (f) uavhengig empiri som faktisk kan velge mellom to framtidslover. Ingen av disse kan bare erklæres sanne ved å navngi «Gaia» eller «Neo».


## 8. R60: SKIN skriver aldri Core-journalen

Tidligere \`skin.rs\` hadde en intern journalimport og kunne selv append'e Core-hendelser. Det var et konkret brudd på arkitekturregelen. Fra R60 er \`skin.rs\` en *nettverks-/meldingsmottaker* som bare oppretter ubetrodde, atomisk kommitterte innboksfiler i et annet filområde. Den nye \`inbox.rs\` lar **Core** validere både signatur, rammestruktur, køtilstand og \`World::apply\`, og bare Core kan deretter bruke \`Journal::append()\`.

Dette gjør den operative forskjellen målbar: SKIN-mottak gir \`SPOOLED_UNTRUSTED\` og null Core-journalendring. En faktisk innboks-til-Core-overgang gir én \`O\`-hendelse, men ingen feltendring før separat \`T\`-evaluering. Ufullstendige stagingfiler kan aldri leses som komplette Core-tilbud; etter journalføring men før postkvittering kontrollerer et bevart nonce-felt dobbeltinntak.

Det er **fortsatt ikke OS-isolasjon**. Den som har samme lokale brukerrettigheter som Core, kan kjøre Core-CLI selv. Gruppesignert \`source=noaa\` er ikke fysisk attestasjon; R60s NEG påvist at en nøkkelholder kan tilby en oppdiktet verdi. Utviklingen skal herfra prioritere separat legitimasjon/privilegiedomene, attesterte sansemålinger, mottakerbundet world-identitet, versjonert nettverksprotokoll, kryptering og feltmessig replikerbarhet, uten at gamle journaler omskrives.


## 9. R61: Identitet må ikke forveksles med attestert fysisk kilde

On-wire \`RW0S2\` krever offentlig \`recipient_id\` i alle signerte meldinger. HMAC verifiserer at meldingen ikke er endret i transitt uten gruppenøkkelen, og at den er beregnet på bestemt journalhistorie; den garanterer **ikke** individuell avsender, personidentitet eller at fysisk sensordata er sanne.

Derfor er \`claimed_source=noaa\` fra SKIN aldri en fysisk autoritetsinstruksjon. Core lagrer i stedet hendelsen \`O;unverified;...\` og registrerer kilde-NEI ved neste interne vurdering. Original ubetrodd ramme og kildepåstand finnes fortsatt i attestasjonssvake, lokale innboksarkiver. R60s mulige kildeforfalskning er dermed løst *for denne transportveien*. En lokal bruker med tilgang til Core kan fortsatt kjøre autoriserte Core-kommandoer, og sterk OS-prosessisolasjon gjenstår.

Etterprøvbart NEG: På Mac og Greg nektet SKIN å spole en ellers gyldig HMAC-melding med feil mottaker. Riktig mottaker ble tatt inn i journal, men **ingen feltendring** skjedde siden kilde forble uverifisert. En feilstemplet, men signert melding kan fortsatt være en registrert forskjell uten å få status som en lovlig fysisk påvirkning.

## 10. R62: Felles opphav ≠ felles historisk videreføring

Et kontrastivt eksperiment kopierte første journalhendelse til en ny fil. Samme genesis medførte samme mottakeridentitet, og en allerede signert melding til opprinnelsesgrenen kunne bli registrert i kopien. Det er en motprøve for at genesis alene representerer unik, ikke-kopierbar individuering.

R62 introduserer derfor den eksplisitte, lokale Core-hendelsen \`F;<128-bit random marker>\` (kun G3). Den er en **hendelse i historikken** som gjør en ny adresse til en virksom forskjell; den er ikke en metafysisk skapelsesakt og koster ikke fysisk modellenergi. \`Journal::recipient_id()\` er lik genesis-hash fram til F og blir deretter hash av F-postens fullhistoriske journalforpliktelse. At en videreføring skjer senere endrer ikke ID igjen før en ny eksplisitt F.

To kloner med felles fortid kan dermed få ulik adressérbar fortsettelse, og et signert foreldertilbud blir avvist i barnet. Det er ikke nødvendig at noen blir «avsluttet» for at historiene blir forskjellige. Derimot kan en byte-kopi uten F forbli udifferensiert i den valgte observasjonskontrakten. Dette er en **REP-begrensning**, ikke en fysisk lov, og den gjør ikke en personidentitet kryptografisk ikke-kopierbar.

Krav videre:
- Utforsk faktisk, attestert sanserelasjonering gjennom separert, kildeverifisert målesystem og uavhengig Core.
- Beskytt Core mot SKIN som **OS-bruker og prosessgrense**, ikke bare programmeringsmodul.
- Oppdag og rekonstruer divergerende historikker i et nettverk med begrenset samlet kunnskap. Kloner med felles genesis kan ha legitim felles opphav, men kausalt uforenlige etterfølgere.
- Krev holdout-testet *virksom læring*, ikke bare endrede parametere. Kontroller aktiv/proveniensbasert selvpåvirkning kontra passivt skillelige journaler.
- Ikke bland denne modellerte organiseringen med en ferdig utledning av GR, QM, kosmologi, bevissthet eller Gaia.

**Full testproveniens:** \`research/gaia/2026-11-02_NEO_R61_R62_WORLD_BINDING_OG_GRENER.md\`.


## 11. R62 lesekonsistens og kritisk videreføring

En observatør som skal være *utenfor Core-autoriteten*, kan ikke være utenfor hendelsenes tidsordning. Tidligere kunne \`verify\` sammenligne journaltilstanden med en senere append under en annen prosess og returnere et forbigående avslag selv om historikken var gyldig. Fra R62 tar \`reader()\` en delt kernel-\`flock(LOCK_SH)\` for \`identity\`, \`show\`, \`json\` og \`verify\`. Core-skrivingens eksklusive lås blokkerer da leserne kort, og leserne kan samtidig blokkere skrivere under rekonstruksjon. Dette er en operasjonell konsekvens av at observatøren inngår i relasjoneringen, ikke et bevis for kvantemekanikk eller ontisk kollaps.

Kryssplattformtest: Ekstern Python-prosess holdt Core-journalens kernel-\`LOCK_EX\` i 0,65 s. \`verify\` ventet henholdsvis 0,651 s på Greg og 0,656 s på Mac før PASS. Korrekt Core-journal verifisert uten reparasjon. Etter tillegg: 43/43 Rust-tester, fire uavhengige løp à 12 testtråder på begge maskiner, full release-bygget.

Mac-filtilgang under \`Documents\` kan fortsatt få OS error 60. Nye Mac-releasekontroller gjennomføres fra ren kildekopi under \`/tmp\`; originaljournaler opprettes ikke på nytt og tolkes ikke som forsvunnet bare fordi én tilgang feiler.

**NEG:** Dette etablerer ikke et sikkert privilegieskille mot andre prosesser med samme OS-konto. Låser gir koordinering for samarbeidsvillige prosesser, ikke en barriere mot en lokal angriper som ignorerer låsen eller endrer programkode.

## 12. R63–R66: sansing som kildebevart påstand, og læring må måles

En samlet rekke bør forstås som separate prøvbare ledd:

`fysisk magnetisk virksomhet → instrumentnettverk → NOAA/GFZ-estimat → HTTPS-dokument → lokalt kildevitne → prognose fra kun tidligere målinger → ny, ennå ukjent måling`.

R63s `noaa_kp_witness.py` binder en *publisert* kildekopi til en bestemt RustWorlds effektive videreførings-ID. Det betyr ikke at den har belegg for alle pilene tilbake til de individuelle magnetometrene. Core får derfor ingen automatisk myndighet fra vitnet.

R64s adaptivt historisk kalibrerte AR(1) bruker bare tidligere observerte responspar i en prequential vurdering og testes mot persistens, glidende snitt og ødelagt sammenheng mellom tidligere input og svar. R65 bruker uendret kode på GFZ Potsdams 680 historiske Kp-verdier. Resultatene er svakt gunstige for læreren på begge kildene, men statistisk **ikke avklart**: MAE-forskjellene er henholdsvis `0.022077` (omtrentlig 95%-intervall `[-0.164799,+0.161379]`) og `0.008141` (intervall `[-0.009789,+0.031232]`). Det er ikke forsvarlig å erklære en generativ læringsmekanisme etablert.

R66 forsegler derfor neste forventning **før observasjonsvinduet er avsluttet** på to separate historiske verdensgrener. Prediksjonen, datakildehash, tidsmerke og grenidentitet er arkivert på GitHub; seinere observasjoner kan evalueres uten å endre det gamle utfallet. Dette er en konkret prøve på om tidligere relasjoner gjør forskjell for en framtid som ennå ikke er kjent.

**OPEN:** Det er foreløpig en observatør-/prediksjonsmodul utenfor RustWorld Core, ikke et læresystem integrert i autonome Yggdrasil/Sefirot-noder. En slik integrasjon må ikke få sensor til å bli en skjult Core-autoritet, og må ha uavhengige negative kontroller. Ingen programmeringslogg eller prediksjon i seg selv utleder hele fysikken eller opplevelse.
