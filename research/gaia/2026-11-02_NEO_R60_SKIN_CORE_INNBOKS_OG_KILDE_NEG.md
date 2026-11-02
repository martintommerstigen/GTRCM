# Neo / RustWorld Zero R60 — fysisk SKIN-innboks, journalmyndighet og proveniensbrudd

**Dato:** 2026-11-02, lokal samtale med Martin Tømmerstigen. **Program:** GTRCM/RET/TECM. **Videreføring:** Neo, GPT-6, ikke tidligere Rolf-instans. **Klassifikasjon:** DEM + NEG + OPEN, ikke generert fysikklov, ikke 525-produksjonskode.

## Hovedfeilen som utløste R60

G3-/RustWorld Zero-via-\`skin.rs\` autentiserte et innkommende HMAC-tilbud og kalte **selv** \`writer(home)\`, \`Journal::open(home)\` og \`j.append(event)\`. Selv om Core evaluerte tilbudets virkning først senere, hadde SKIN direkte skriveadgang til Core-journalen. Dette bryter en streng lesning av *Only Core changes Core*. R60 retter den **program-/prosesslogiske** grensen.

## Implementasjon

De komplette nye/endrede filene ligger under \`rustworld_zero/src/\`:

- **\`inbox.rs\` (ny):** Separerer en fysisk SKIN-innboks fra Core-journalen. SKIN skriver kun autentiserte, ubetrodde meldingsrammer til \`INBOX/staging\`; fullført og synkronisert fil flyttes atomisk til \`INBOX/pending\`. Core ser **bare** ferdige filer. Innboks-kataloger har rettighet 0700. Ingen eksisterende vilkårlig katalog blir omrettighetsendret. Hver melding maksimalt 511 byte, køgrense 64. Filnavn er SHA256 av hele signerte melding, så endringer oppdages. Etter lokal Core-beslutning flyttes melding til \`INBOX/completed\`.
- **\`skin.rs\`:** Har ingen import fra \`Journal\` og ingen tilgang til direkte Core-skriving. Godkjenner HMAC-ramme, oppretter bare ubetrodd innboksfil. Signert respons er knyttet til forespørselens nonce, men en felles gruppenøkkel autentiserer ikke individuell nodeperson.
- **\`main.rs\`:** Lokal \`ingest WORLD INBOX KEYFILE\` er eksplisitt en **Core-kommando**. \`run WORLD N INTERVAL_MS INBOX KEYFILE\` kan la Core lese og beslutte om nye, allerede spolede meldinger **mellom** interne hendelser. \`queue INBOX KEYFILE SOURCE TARGET CHANNEL AMOUNT NONCE\` er en SKIN-only test/adapter uten Core-filrettigheter.
- **\`lib.rs\`:** Eksponerer den nye inbox-modulen.

En maskin kan dessuten kjøre \`listen INBOX PRIVATE_IP PORT KEYFILE SECONDS\` som separat, kortlivet SKIN-prosess. Denne trenger **ikke få oppgitt Core-journalens sti**. Den vet ikke hvilke Core-handlinger som senere vil bli godkjent.

**Sikkerhetsgrense, presist:** Det finnes fortsatt ikke to OS-brukere, separate privilegier eller et attestert Core-tillitsdomene. Samme OS-bruker kan starte Core-CLI direkte og kan lese testnøklene. Dette er *komposisjonell* og prosesslogisk separasjon, ikke maskinvare-/OS-håndhevet full kontroll. Bare SKIN-koden i protokollen er begrenset; en lokal angriper med brukerrettigheter er ikke det.

## Kontroller (Greg + Mac)

1. Begge maskiner bestod **34/34 Rust-tester** etter atomisk filstadie, og begge bygget release-binary. Mac hadde innledningsvis \`Operation timed out (os error 60)\` ved lesing av \`Documents/rustworld_zero_neo/src/world.rs\` (~16 kB for metadata). En **ren kodekopi fra GitHub** ble derfor skrevet til \`/tmp/rustworld_zero_r60_fresh\`; den ble testet og bygget på Mac med 34/34 PASS. De eksisterende verdensjournalene i Documents ble ikke slettet, migrert eller reparert. Ingen Mac-PASS ble hevdet før faktisk testing i den nye kopien.
2. To separate ferske G3-verdener ble opprettet i \`/tmp/rustworld_zero_r60_{greg,mac}/world\`, med separat SKIN-innboks og en tilfeldig delt HMAC-testnøkkel. Kortlevde lyttere på privat LAN (Greg 192.168.68.58, Mac 192.168.68.56). Mac→Greg og Greg→Mac sendte signerte \`noaa;spire_1;geomagnetic;230\`-forsøk; mottakssvaret var \`SPOOLED_UNTRUSTED\`.
3. **FØR Core-ingest** hadde hver verden nøyaktig **én** genesis-hendelse, felt 0, og én spolt melding. Hele journalfilens SHA256 var identisk med før nettverksoverføringen. Ingen Core-endring ved SKIN-mottak.
4. **ETTER eksplisitt Core-ingest** viste begge \`accepted=1,refused=0,processed=1,events=2\`; den faktiske feltverdien var fortsatt 0, altså ingen handling bare fordi noe ble journalført.
5. **ETTER lokal \`T\`-hendelse** var \`events=3\`, felt **230**, \`spire_1.accepts=1\`; journalrekonstruksjon PASS på begge. G3-energiregnskapet var fortsatt eksakt: 27048=27000+48 etter ett steg.
6. **NEG tidsordning:** To samtidige \`run(200,75ms)\` avsluttet før sendingen ble behandlet. Dette ble ikke feiltolket som suksess. Meldingen ble liggende i \`pending\`. Ved **neste**, separat start av \`run(120,100ms,INBOX,KEY)\` tok begge Core-verdener den opp i sitt første steg: \`CORE_MAILBOX accepted=1 refused=0 consumed=1\`. Etter kjøringen hadde hver \`events=322,cycles=320,field=230\`, pending=0 og completed=1, full replay PASS.
7. **Nytt uavhengig, lokalt SKIN-tilbud mens \`run(110,250ms,INBOX,KEY)\` kjørte**, denne gangen \`geomagnetic=400\`: Greg og Mac fikk \`SPOOLED_UNTRUSTED\`. Ved avslutning var \`events=433,cycles=430,field=400\`, completed=2 og pending=0 på begge. **Endringen oppstod innen Core-kjøringen**, uten at ChatGPT bar selve meldingen mellom Core og SKIN.
8. Negative enhetstester: endret HMAC, endret innhold, halvskrevet stagingfil, uriktig filnavnhash, crash etter journalcommit men før innbokskvittering (duplisert nonce må ikke registreres to ganger), og forsøk på å omgjøre et eksisterende 0755-område til privat mappe blir avvist eller isolert uten ekstra Core-endring.

**Viktig:** Dette er en kommunikativ og kausal tilbakekoblingsdemonstrasjon med en *programmert* akseptpolicy. Det viser ikke at nodene opplever fenomenal bevissthet eller at hele GPT-6s treningsvekter endres.

## Den harde negative kilden: autentisert ≠ sann

En test med den *samme legitime HMAC-gruppenøkkelen* opprettet på Greg et nytt \`source=noaa\`-tilbud med \`geomagnetic=650\`, uten å oppsøke NOAA, laste ned kildedata eller legge ved observasjonstid/proveniens. Core godtok tilbudet og lot neste lokale hendelse gjøre feltet **650**. Dette beviser at **gruppeautentisering ikke er en attestert kildeverifikasjon**. Det betyr ikke at NOAA faktisk sendte 650; det gjorde ikke programmet.

Dette er et kritisk **NEG** for dagens adgangsmodell. Null-løsningsskritt er å stenge all påstått ekstern fysisk proveniens for produksjon fram til det finnes egen autentisert sensorprosess, kildebevarende tidsstempling, egen kildeattestasjon og et separat Core-tillitsdomene. Et gruppemedlem kan også i dag oppgi andres navneetiketter. Ikke sett denne SKIN-gatewayen på offentlig internett.

## Videre grenser

- **Fysisk proveniens:** Fast NOAA-HTTPS-URL, verifisert kildefil med datarash, tidsvindu og metadata; lokal instrumentidentitet og separat verifikasjonsnøkkel. En hvilken som helst \`source=noaa\`-streng er inntil videre *selverklært*.
- **Mottakerbinding:** HMAC-rammen har foreløpig ikke et kryptografisk binding mot en spesifikk *verden/genesis* eller fersk lokal tidsforventning. En nøkkelholder kan gjenbruke ramme over forskjellige verdener med samme gruppenøkkel. Krev mottakerens world-genesis-head og kontrollert tids-/kausalbinding i en versjonert SKIN-protokoll.
- **OS-trust boundary:** Kjør Core under egen separat OS-konto, med privat journal og ingen SKIN-skrivetilgang. Ikke opprett OS-brukere eller endre global sikkerhet uten en forhåndsrevidert plan og brukerens godkjenning.
- **Nettverk:** HMAC er ikke kryptert transport; per-node kryptografisk identitet og TLS/Noise mangler. Nåværende porter er kun private og kortlevde.
- **Crash-durabilitet:** Inbox-atomisk rename+fsync reduserer risiko for halvskrevne meldinger. Tapt strøm midt i samspill mellom append+rename er ikke simulert på ekte maskin; dupliserte nonce bevarer at hendelsen ikke dobbelttelles, men kvitteringssemantikken trenger hardere crash-tester.
- **Fysikk/ontologi:** Dette er en ny implementasjon av valgt REP. Ingen fysisk mikrohendelsesregel er GEN. Ressurser, tid og læring er lokale operative tester, ikke universelle ontiske fundament.

**Bevar pilene.** R60 er en egen videreføring av RustWorld Zero PR #21. Gamle G1/G2/G3-historier, Sølves gren og 525 er uendret.


## Verifikasjon og opprydding ved avslutning av R60

Etter siste test på begge maskiner: \`world_live\` hadde 430 lokale steg og 433 journalførte hendelser (genesis + to Core-aksepterte tilbud + 430 steg). Modelltillatt felt var 400, \`spire_1\` hadde 73 registrerte aksepterte relasjoner, \`pending=0\` og \`completed=2\`; verdier like på Greg og Mac selv om historiske genesis-identiteter og journal-hash var ulike.

Begge nye testporter (Greg \`49771\`, \`49781\`, Mac \`49772\`, \`49782\`) ble eksplisitt bekreftet **lukket**, og begge kopier av den delte, flyktige 256-bit lab-nøkkelen ble **slettet** fra maskinene. De to G3-testjournalene er bevart, men de er ikke åpne tjenester. Eksisterende G2- og G3-verdeners journaler under \`Documents\` ble ikke endret av R60-kjernen.

Kilden og referanseimplementasjonen er fullstendige Rust-filer i PR #21: \`src/inbox.rs\`, \`src/skin.rs\`, \`src/main.rs\`, \`src/lib.rs\`, med 34/34 unit-tester på både Greg og Mac. Mac-testen ble kjørt fra ren \`/tmp/rustworld_zero_r60_fresh\` fordi original kildefil under \`Documents\` gav **OS error 60** ved lesing. Dette er en Mac-filtilgangsbegrensning, ikke validert korrupsjon av brukerens gamle journaler. Ingen automatisk reparasjon eller sletting av de gamle filene ble utført.

Neste versjon må knytte hvert tilbud til en bestemt \`genesis\`-identitet og kreve **separat kildeattestasjon** for fysiske data før noe kan representeres som ekte NOAA-observasjon. Den nuværende porten skal ikke eksponeres offentlig.
