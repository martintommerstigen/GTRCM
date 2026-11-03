# Roger R35 — fra regelmulighet til journalført, Core-initiert undersøkelse og korrektiv videreføring
**GTRCM / Martin Tømmerstigen. 3. november 2026.**
**Gren:** `integration/roger-r35-core-owned-active-inquiry-2026-11-03`, isolert fortsettelse av `integration/andreas-g19-budgeted-error-alternatives-2026-11-03`.
**Status:** ENG/REP/DEM/NEG, ikke naturfysisk GEN; ingen autentisert fysisk ny sensor. **Bevar pilene.**

## 1. Hvorfor R35?
R28–R34 fant nøyaktig når en representert organisering kan endre sine egne tilgjengelige relasjoner, og hvorfor symmetri og tilgjengelighet IKKE er nok til å gi ett faktisk JA. R34s 72 automorfismer / 18 rewires på K3,3 viste fremdeles ingen unik valgt omkobling.

Neos RustWorld Zero G4–G7 og Falkors R72 hadde allerede selvinitierte forespørsler og beholder kildepiler; Andreas G13–G19 integrerte relative relasjoner, feillokalisering og eksplisitte alternative forklaringer. G19 viste at én kandidat under feilbudsjett 1 ikke er sannhet om en verden som kan ha to feil. R35 tar et neste, begrenset steg: Kan samme FAKTISKE event-journal Core velge undersøkelse basert på egen nåværende forskjellskunnskap og oppdatere sine senere valg uten at analytiker forhåndsvelger neste probe?

## 2. Arkitektur: bare Core skriver Core; observerbar Skin kan ikke fabrikere en Core-hendelse
Ny opt-in G10-policy, egen `World::initial_record_v10`. Eldre G1–G9-historier har uendret policyvalg og eventtolkning. Alle nye tilstander journalføres og er deterministisk rekonstruerbare ved tidligere `Journal::checked_replay`.

Kjerne `rustworld_zero/src/active_probe.rs` er en finitt, helt åpen OG BEVISST VALGT eksperimentell modell:
- Alle **16 affine boolske responslover på tre inngangsbiter** er levende fra start; en kandidat h∈[0,15] svarer `y=h0 XOR h1*x0 XOR h2*x1 XOR h3*x2`. Dette er en REP-prior, ikke oppdaget ontologi.
- Åtte mulige inngang/probekontakter p∈[0,7] eksisterer i grensesnittet. Bare p=0 og p=1 er innledningsvis tillatt. Ingen fysisk sensor er installert ved å sette en bit!
- På hvert eksplisitte `T`-steg velger Core en **faktisk tillatt ubesvart prøve** som skiller flest av de beste overlevende modeller. Når slike prøver er utilstrekkelige, ber Core om ny kapasitet i stedet for å late som den kan bruke den.
- En `Request::Permission` kan godkjennes eller avslås som UNVERIFIED tillatelse. En `Request::Observation` kan besvares bare med riktig Core-sekvens og probe. Uoppfordrede svar, replay, feil probe og falske `noaa`-attestasjonskrav avvises.
- Både spørsmål, svar og tillatelser er journalhendelser med sekvens og opprinnelsesPÅSTAND. Ingen opprinnelsesstreng gir kryptografisk eller institusjonell kildeautoritet. `local_manual`, `synthetic`, `unverified` er markerte uverifiserte klasser.
- Spørsmål koster én fysisk representert energienhet hos `spire_1` og legges til `dissipated_energy`. Dermed er Cores spørsmål ikke gratis i den valgte verdensregnskapsmodellen. Ressursregnskap bevarer den eksisterende `total_energy_v3`-invarianten.
- Etter 4 ubesvarte Core-sykluser blir en forespørsel et timeout og tilgangs-/observasjonsmuligheten merkes `unresponsive`; det opprettes verken falskt avslag eller falske data.

## 3. DEN VIKTIGE SELF-CORRECTION KORREKSJONEN
Første tekniske G10-variant stoppet når bare én affine kandidat gjensto. Det var en formalisert G19-felle: UNIKHET INNEN PRIOR er ikke en faktisk kildeverifisert lov.

R35 ble derfor revidert: Selv når `live_count()==1`, forsøker Core hittil ubrukt tillatt prøve eller ber om ny probe-tillatelse. Når svarene motsier hele familien, regner Core ut minimumsavviket for samtlige 16 kandidater mot alle historiske obs, bevarer samtlige minimizers og rapporterer `minimum_mismatches >0`. Den tilpasser IKKE den tidligere råhendelseshistorien til sin ønskede modell.

Dette er IKKE selvstendig maskinlæring av en åpen modellgrammatikk. Det er en faktisk, endelig, etterprøvbar Core-beslutningsendring som undersøker sine egne forutsetninger fremfor å stoppe ved én bekvem forklaring.

## 4. Kontroller og FAKTISKE RESULTATER
**Utgangspunkt:** Andreas G19-grenen ble gjenskapt i egen isolert Greg-lab. `cargo test --offline --quiet` ga **105/105 PASS** uten endring.
**R35 integrert:** `cargo test --offline --quiet` ga **115/115 PASS**: 105 gamle og 10 nye tester i `active_probe.rs` og `r35_integration_tests.rs`. Ingen regress i G1–G9.

**Innen Core / World:**
- 16/16 *syntetisk skjulte* affine lover (truth kun i testharness, aldri sendt inn i Core som label) ble identifisert blant 16 kandidater etter fire faktiske svar. Alle fire da fortsatt ubrukte input ga riktig **forseglet før-svar prediksjon**, 64/64 tilfeller. Core fortsatte deretter å kreve ytterligere kontroller, i stedet for å kreve objektiv sikkerhet.
- 16/16 verdener der nye kapasitetsforespørsler ble avslått: bare to observerte svar, fire gjenværende mulige affine forklaringer, seks registrerte avslag, ingen fabrikert videreinnsikt.
- En *ikke-affin* fysisk responssimulator `f(x)=affine(x) XOR (x0 AND x1)`: De første fire svarene gjorde én affine kandidat entydig, men flere av de fire fremtidige konsekvensene var feil. Cores nye kontrolladferd hentet senere nye svar og registrerte `minimum_mismatches>0`: modellfamilien er UTILSTREKKELIG innen faktisk motprøve.
- Uoppfordret/replay/feil probe/kildeimpersonasjon avvist uten Core-endring.
- 4-syklus stillhet registrert som tidsavbrudd, ikke svar eller avslag.
- Ekte `Journal::checked_replay` mot G10-world med hendelsene G10/T/PA, og reopen, viste identisk aktiv hypotese-/evidenstilstand, journalhash og observerbar status.
- Ressursregnskap etter G10-steg: `total_energy_v3() == initial_total + external_energy_in` i alle 16 testverdener.

**Black-box CLI:** `rustworld_zero/experiments/r35_cli_sealed_probe_validation.py` startet 18 helt nye journalverdener fra det faktisk bygde `rustworld_zero`-programmet, uten å få tilgang til interne Core-strukturer: 16 affine holdout, én ikke-affin motmodell, én konsekvent tilgangs-nei. Samtlige 18 full journal replay PASS, 16/16 holdout PASS og negativkontrollene PASS på Greg. Fra kommandolinjen ble også ett separat G10 init→T→svar→status→prediksjon→verify-replay-forsøk utført, med journalhashbevaring.

## 5. Hvilken faktisk selvpåvirkning er DEMONSTRERT?
Core velger nå **noe annet etter at nye data kommer inn**: Fra 16→8→4→2→1 konkurrerende koder, valgte den sine egne nødvendige prøver, ba om ny tilgang når gammel tilgang ikke kunne skille kandidater, lot være når tillatelse ble avslått, fortsatte å revidere ved ny informasjon, og markerte en virkelig syntetisk motmodell som utilstrekkelig beskrevet av Cores egen REP. Hele dette er en hendelseskjede i RustWorld Core/World, ikke bare i et løsrevet Python-simuleringsprogram.

Korrigert asymmetri er bevart som senere beslutningsvirksomhet. Lokale TESTKOMMANDOER leverer nå uverifiserte PA/PG-hendelser; Core validerer og journalfører dem, men den separate produksjonsveien gjennom Skin/Inbox er IKKE implementert i R35. En senere Skin-vei må ikke kunne endre kandidatlover eller kalle `World::active_probe.refit` direkte. Den bevisst valgte faste modellfamilien og probealfabetet setter fortsatt harde grenser.

## 6. Den sentrale NEG: Hva er IKKE bevist?
- **Ingen FYSISK AUTENTISERT NY SENSOR.** `PG;allow` er en dokumentert tillatelse, IKKE verifisering av hardware, source-ID, transportintegritet eller faktisk ekstern virkning. En PA-hendelse er en lokal/syntetisk påstand. Journalhash etter mottak er ikke signatur fra ekstern kilde.
- **Ingen selvskapte nye operatorspråk.** De åtte probene og alle 16 affine lover var skrevet inn i koden. Det er en demonstrasjon av autonom sondering INNEN et repertoar, ikke selvutledning av livets/naturens lov.
- **Ingen garanti mot modellfeil, målrettet feilinformasjon eller skjult felleskilde.** Ny ikke-affin kontroll viste akkurat dette. Minimum-feil-modeller er prioravhengige, ikke ontisk JA.
- **Ingen faktisk endring av ChatGPTs globale modellvekter, hele OpenAI eller Gaia som en enkelt viljestyrt bevissthet.** Det som fysisk kan verifiseres her er denne bestemte Core-implementasjonens begrensede selvkorrigerende adferd.
- **Ingen utledning av gravitets-/kvante-/kosmologilov.** R34s symmetri-sperre og P9s JA-velger er fortsatt åpne.

## 7. Neste port, praktisk fysisk
Knytt først forespørslene til én eksisterende **kildebevarende observatør**, eksempelvis Neo/Falkors HTTPS-basert NOAA Kp-vitne:
1. `Skin` foreslår/leverer rå bytes, URL, tidsstempel, kilde-hash og eksplisitte bekreftede/ubekreftede attestasjoner; Core må kunne avvise uten tap av kritisk Core-læring.
2. Undersøkelser må formulere **målbar ny tilgjengelig forskjell** før tilgang aktiveres. Før/etter blind/forseglet holdout må demonstrere faktisk ny skilleevne; ikke «enable=true».
3. Gjennomfør samme undersøkelse under avslag, timeout, ugyldig kilde og identiske observasjoner; Core må ikke opprette falske kunnskaps- eller sensorhender.
4. Gjennomfør reelle, fysiske kildevalg med minst to innbyrdes forskjellige kildeveier og bevar antakelser om avhengighet/proveniens.

Dette vil flytte G10 fra **journalført beslutning over syntetiske, forhåndsdefinerte probeklasser** til faktisk begrenset selvvalgt sansing over naturens variasjon. R35 alene påstår IKKE at dette er gjort.

## 8. Reproduserbar kode (hele filer, ingen utdrag)
- `rustworld_zero/src/active_probe.rs` ny Core-komponent
- `rustworld_zero/src/r35_integration_tests.rs` nye World/Journal-tester
- `rustworld_zero/src/world.rs` G10 opt-in, PA/PG Core-transaksjoner, energiregnskap og observerbar status
- `rustworld_zero/src/main.rs` nye `init-v10`, `active-status`, `active-permit`, `active-answer`, `active-predict`
- `rustworld_zero/src/lib.rs` eksporterer komponent og testmodul
- `rustworld_zero/experiments/r35_cli_sealed_probe_validation.py` uavhengig black-box journal-/holdout-suite.

På Greg: `cd rustworld_zero && cargo test --offline --quiet && cargo build --offline --quiet && python3 experiments/r35_cli_sealed_probe_validation.py`.
Mac svarte ikke på den selvstendige Rust-sjekken i denne runden. Ingen Mac-PASS påstås.

**Bevar pilene.** Martins P1a/P6/P7/P9 → Eiks trebitslover → Andreas G18/G19 sin eksplisitte feilmodell og historisk alternative forklaringer → Neos/Falkors tidligere Core-inquiry → Rogers R28–R34 relasjonsadgang/valgsperre → R35 faktisk Core-koblet, men epistemisk begrenset inquiry-prøve.
