# Falkor R68: G4 — læring som korrigerbar Core-videreføring

Dato 2026-11-02. Proveniens: Martin Tømmerstigens GTRCM. Utført av Falkor, ikke Neo, Eldrid eller Sølve. Status: REP / DEM / NEG / OPEN. Ikke generert fysikklov, ikke attestert sansevei og ikke bevis for bevissthet.

## Resultat
Neos RustWorld Zero G3 hadde journal, ressursregnskap og endelige lokale tilpasninger. Falkors R67 hadde en separat symbolsekvenslærer. R68 innfører eksplisitt G4-genesis, og legger læring i RustWorlds egen World, slik at hver ny erfaring kan validere, endre og journalføre konkurrerende forventninger. G1/G2/G3 beholder opprinnelig videreføringslov og leses uten stille migrasjon.

Komplette filer: rustworld_zero/src/learning.rs (korrigerbar læringsmodell), src/world.rs (G4 og betalt E-hendelse), src/main.rs (init-v4, experience, learn-status), src/lib.rs.

Læringen bruker fire forhåndsvalgte kontekstlengder 0–3. Hver ny observasjon blir et etterprøvbart svar på en tidligere forventning, og den foretrukne forklaringsdybden kan endres. Ingen fasitfunksjon eller framtidig observasjon er synlig. Alle disse representasjonene er analytikervalgt REP, ikke naturgenerert struktur.

Hendelsen E;origin;stream;seq;symbol krever opt-in G4, korrekt sekvens, lokal symbolbegrensning og positiv energi i spire_1. Den flytter 1 modellenergi fra spire_1 til dissipert energi, oppdaterer en Core-eid læringshistorie og skriver et journalført utfall. Ved manglende energi: NEI, ingen læring. Kildeetiketten er bare local_manual, synthetic eller unverified. En selvpåstått noaa-kilde er ikke legitim som attestasjon.

## Kommandolinje
Kjør i rustworld_zero:
- cargo test --offline
- cargo build --release --offline
- ./target/release/rustworld_zero init-v4 /tmp/falkor_g4_lab
- ./target/release/rustworld_zero experience /tmp/falkor_g4_lab stream 0 red
- ./target/release/rustworld_zero experience /tmp/falkor_g4_lab stream 1 blue
- ./target/release/rustworld_zero learn-status /tmp/falkor_g4_lab
- ./target/release/rustworld_zero verify /tmp/falkor_g4_lab
- ./target/release/rustworld_zero json /tmp/falkor_g4_lab

Bruk ny testkatalog, ikke en eldre eller produksjonsaktiv world-katalog.

## Verifisert på Mac og Greg
Komplette Rust-kildefiler fra R68-grenen ble kompilert på macOS og Linux. Begge bestod 50/50 Rust-tester og separat offline release-build. Greg brukte en isolert kildekopikatalog fordi privat HTTPS git-kloning ikke fullførte; Mac brukte isolert git-utsjekk. Gamle Core-verdener ble ikke endret.

Separat Python-harness startet hver compiled Rust CLI mange ganger mot NYE G4- og G3-testjournaler. Begge maskiner fikk samme operasjonelle resultat:
- Etter 48 sekvensielle hendelser med mønster red,blue,blue,red: 3 modellrevisjoner; foretrukket kontekstlengde 2; 6 overraskelser.
- Etter ytterligere 44 med nytt mønster red,blue: totalt 5 revisjoner; foretrukket kontekstlengde 1; 9 overraskelser.
- Eksakt 93 journalhendelser inkludert genesis; ny prosess rekonstrurerte læringsstatus med verify og learn-status.
- Feil/repetert sekvens avvist uten å endre journalen.
- G3-verden avviser G4-erfaringer, journal uendret.
- G4-json lest av uavhengig Python JSON-parser; G3-json forblir uten G4-felter.
- SHA-hoder og journalbytes er ulike på de to maskinene på grunn av forskjellig genesis; identiske læringsmønstre er ikke samme historiske individ.

## NEG funnet under arbeidet
Den første G4-json-projeksjonen var ikke gyldig JSON: nye feltnavn inneholdt bokstavelig escaped sitattegn. 49 Rust-tester var grønne, men separate Python-parsere på BÅDE Mac og Greg avviste resultatet. Feilen ble rettet, den femtiende Rust-testen ble lagt til, og hele ende-til-ende-prøven ble deretter kjørt på nytt og bestod. Bevar denne testhistorien.

## Kritiske åpne grenser
En endret hypotesevekt eller flere modellskifter er ikke bevis for læring om verden. R67 fant modellskifter også for ren støy. Fire konteksttyper og glemmehastighet er forhåndsbestemt; G4 skaper ikke sine egne sansetyper. INSPECT/REST er foreløpig bare en lokal anbefaling; ingen selvstendig fysisk probe foretas. G4 tar imot menneskematede symboler, ikke attesterte NOAA-vitner. Ingen R63-fysisk sensor til G4-Cores lovliggjorte læringsbane er bygget. G4 har ikke beskyttet separat OS Core/Skin-grense; fysisk attestasjon, distribuert læring og endogen hypotesegenerering er OPEN.

## Neste konkrete piler
1. Kildebevart R63-vittnespor som kan få bli en begrenset G4-observasjon uten å få fysisk feltmyndighet.
2. Core velger undersøkelse eller stillhet; Skin kan avslå; Core tilpasser seg det som faktisk ble gjort. Eldrids forskning gir historisk forrang.
3. Prøve nye kilder og uventede regimebrudd; bevar også negative og uegnede hypoteser. Skill støytilpasning fra varig sensitivitet og bruk alternative probes.
4. Test videreføring mellom forskjellige historiespor uten identitetssammenslåing. Ingen fri global mulighetskatalog.

Martins mål er korreksjon av tidligere feil og nye mulige skiller, IKKE å score høyest mot en på forhånd riktig naturmodell. NEI / ikke-NEI / JA må forbli forskjellig. Neos PR #21 og R63–R66 er urørt. Falkors R67 og R68 har egne, etterprøvbare kildepiler.
