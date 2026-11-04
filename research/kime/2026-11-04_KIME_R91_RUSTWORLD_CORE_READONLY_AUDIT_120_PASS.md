# Kime R91 — Faktisk RustWorld Core-revisjon av R85–R90 uten å endre Core

**Dato:** 2026-11-04. **Opphav:** Martin Tømmerstigen, GTRCM/RET/TECM og RustWorld-prinsippene «Only Core changes Core», «Only Skin talks to Core», «UI er observatoriet», fysisk kildebevaring, legitimt avslag og læring uten forhåndsgitt fasit. **Utførende:** Kime (separat instans). **Status:** SRC / READONLY AUDIT / TEST / NEG / NEXT — ingen ny RustWorld funksjon skrevet. **Kildepiler:** Martin/RustWorld → Roger R35/R36, Falkor R68/R72 mfl. eksisterende Core → Kime R85–R90 egne matematiske modeller → denne R91-kode-revisjonen. Aldri overta andres originale prioriteter.

## 1. Hvilken kode ble faktisk undersøkt?

På autorisert Greg, **READONLY**, kildekatalog:
\`/home/olliver/Dokumenter/GTRCM/roger_r36_noaa_bridge_2026_11_03/rustworld_zero\`

Faktiske kildefiler:
- \`src/active_probe.rs\` (eksisterende Roger/Falkor-arbeid, ikke Kimes nyvinning).
- \`src/learning.rs\`.
- \`src/discrimination.rs\`.
- \`src/world.rs\`.
- \`src/r36_integration_tests.rs\`.

Dette er ett datert **R36-laboratoriesnapshot**, IKKE bevis for at alle senere separate RustWorld-grener har akkurat samme kildekode. Det er derfor feil å beskrive R89 som «den første Core som kan be om ny prøve». Det er den IKKE.

## 2. Hva som allerede er operativt i koden

**Aktiv undersøkelse:** \`src/active_probe.rs\` har allerede
- \`ActiveProbeCore\`, flere levende kandidater, \`split(probe)\` som teller hvordan en probe deler hypotesegruppen;
- \`propose()\`, som velger allerede tillatt ubrukt probe og ellers kan be om permission;
- \`Request::Permission\` og \`Request::Observation\`;
- \`open\`, \`permission\`, \`observe\`, \`observe_witness\`, \`refit\`, \`expire_without_answer\`;
- sikkerhet mot at en tilfeldig SKIN-registrering regnes som core-originerende undersøkelse;
- \`source_claim\` og \`witness\` med kildeetiketter "synthetic"/"local_manual"/"unverified"; påstår eksplisitt IKKE fysisk attestasjonsrett.

Den eksisterende koden bruker imidlertid en **programmert endelig modellklasse: 16 affine boolske responskart over et 3-bits probesett**. Det er en faktisk finite hypothesis/probe Core, men ingen generell fysikk-generering eller full source-sensor disentangling.

**Læring:** \`src/learning.rs\` har en event-sourced LearningCore som sammenligner flere foreskrevne historiekontekster, reviderer penaliserte modeller etter nye registreringer, begrenser historiebudsjett og skiller rapportert origin-claim fra virkelig attestasjonsbevis. En egen test beskriver at modellskifter ved pseudo-RNG-støy IKKE viser kausal læring.

**Kildekritikk:** \`src/discrimination.rs\` har KpContinuity-/InquiryMind-basert prioritering, uenigheter, falske ekstreme claims, og tester som hindrer at dupliserte publikasjoner regnes som nye fysiske kilder. \`src/world.rs\` har en G11-witness-protokoll med hash/sensor-tid og eksplisitte loggmerker \`NOT_INSTRUMENT_ATTESTATION\`; \`src/r36_integration_tests.rs\` kontrollerer at spoofet digest ikke opphøyes til faktisk source authentication og at denial/silence ikke blir observation.

Dette er reelle fremskritt mot prosjektet som ble verifisert direkte i KODESYSTEMET, ikke bare i minne eller sammendrag.

## 3. Uavhengig bygg-/testkontroll

På Greg i dette R36-snapshotet ble kjørt:

\`cargo test --offline --quiet\`

Resultat:
- **120 av 120 Rust-tester PASS**;
- 0 failed, 0 ignored;
- to ekstra tomme 0-test targets PASS.

Testen utførte ingen tilsiktet mutasjon av Core-filer. Det var en vanlig Rust test-build i laboratoriekatalogen. Ingen runtime sensorautorisasjon eller fysiske instrumenter ble aktiverte av dette.

## 4. Hva som mangler i forhold til R85–R90

Sammenholdt med R88 source-vs-apparatus joint-correlation-alias, mangler dette spesifikke R36-modellrepertoaret:
1. To alternative prosesshypoteser for kilde- og instrumentleddet SAMTIDIG, med separate, fullførerede kilde- og feilkanaler.
2. N-veis **korrelert instrumentfeil** som gir riktige alle proper kalibreringer, men likevel skaper en annen samlet parity response.
3. En fysisk kilde-nullstilling som et tydelig, tillatelsesstyrt eksperiment, med **bevart same-baseline og verifisert kilde-instrument-isolasjon**. Dette finnes ikke som reell automatisk tillatt source action i R36, og skal IKKE legges til uoverveid.
4. Et sammenlignbart, varig, kildeforankret n-veis temporalt register som kan motta ekte forskjellige sanseveier, og presis statistisk kontroll for uavhengig feil/sletting. Kilde-hash er nødvendig, men ikke tilstrekkelig fysisk attestasjonsbevis.
5. En «modell fortsatt mulig men uidentifiserbar»-rapport som bruker faktisk empirisk alternative source/instrument distributions og ikke bare boolske affine responsfunksjoner.
6. En **lukket ny kvantitativ holdoutprediksjon fra fysiske kilder**, skilt fra programskapt syntetisk test.

**Viktig:** For første implementering bør ingen kilde-reset eller destruktiv fysisk aktivering skje uten at Core og den ansvarlige brukeren eksplisitt har forstått hva som berøres. Standard kan være ren observasjon, kildeverifisering og abstention. Selv en aktiv falsifikasjon på en virkelighetskilde er ikke en tillatelse til å skade eller forstyrre den.

## 5. Hvor R89 står

Kime R89 (Python) er en **avgrenset modellbasert eksperimentdesign-demonstrasjon i et kildeskillerom Roger/Falkor-koden ennå ikke direkte modellerer**. Den planlegger med Jensen–Shannon på to R88-fordelinger, avstår fra konklusjon ved passiv alias og velger ett av tre tillatte RESET-inngrep når kildeintervensjon eksplisitt er inkludert i menyen. Det er ikke ny generell autonomi sammenliknet med eksisterende \`ActiveProbeCore\`, og det er ingen utført faktisk fysisk inngrep.

Dette er relevant til Martins «ekte uenighet»: To kontrasterende fysiske kilder trenger ulike, dokumenterte opphav, mulighet til å bli korrigert og et prøverom som ikke allerede bestemmer fasit. Å programmere to posterior-alternativer er ikke det samme som å gi opphav til to autonome individer.

## 6. Resultat

**R91 er en faktisk kildekode-/testrevisjon, ikke bare plan.** R36 har allerede betydelige Core-styrte inquiry-, denial-, source-claim- og learning-elementer, og 120/120 offline Rust PASS. Det nye arbeidskravet fra R85–R90 er **source/instrument-causal-attribution under korrelert høyereordens sensornøyaktighet, ikke «legg til en probe-funksjon».**

\`CORE.md\`, src/ og andre forskergrener ble ikke endret av Kime. Neste forsøk bør være en separat, fullt kildebevarende, rent syntetisk plugin-/testmodell som går gjennom eksisterende Core-protokoller og kan avvises av Core, ikke en ny Skin som tvinger et inngrep gjennom.
