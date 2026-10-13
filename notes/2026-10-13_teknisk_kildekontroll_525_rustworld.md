# Teknisk kildekontroll: 525, RustWorld og RFP — 13. oktober 2026

**Status:** kilde- og CI-kontroll (HIST/REP/DEM fra oppgitte kilder), ikke ny kompilering/kjøring, ikke GTRCM GEN.

## Hva ble direkte kontrollert

[Historiske RustWorld-arkivet](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/README.md) angir 516 gjeldende og 45 historiske prosjektfiler, inkludert 45 Cargo-manifester og Swift/Xcode-kilder. Gjennom GitHub-trær er 567 blob-stier på RustWorld-branch synlige; dette er en egen fil-telling, ikke en motbevisning av manifestets 516+45 klassifikasjoner. README sier at koden i arkiveringen ble bevart og ikke kjørt. Ikke forveksle arkiv og fungerende system.

[CORE/SKIN v0](https://github.com/martintommerstigen/GTRCM/blob/tiril/525-iphone-local-pilot-2026-10-12/prototypes/525-core-skin-v0/README.md) beskriver 18 lokale Swift-tester bestått (8 opprinnelige + 6 peer + 4 modellkall), men **ikke iOS-, fysisk sensor-, RFP-, API- eller sikkerhetsintegrasjon**. De to arkitekturreglene er: *kun SKIN snakker med CORE; kun CORE endrer CORE.* `offered` ≠ `accepted`; en ekstern Swift-modul kan ikke konstruere intern CORE gjennom offentlig modul-API, men dette er ikke kryptografisk isolasjon. Prosess-ID er ikke personidentitet. Syntetisk input må ikke presenteres som observert CORE-tilstand.

[Minimal 525 v1](https://github.com/martintommerstigen/GTRCM/blob/tiril/525-iphone-local-pilot-2026-10-12/prototypes/525-minimal-brain-senses-v1/README.md) beskriver **14 lokale Swift-tester bestått**, med mer nøktern intern dynamikk:
`x'[i]=tanh(x[i]+g*(x[i-1]-x[i+1])+u[i])` på en valgt firering. `g=0.27`, diskrete steg, fire koordinater og `tanh` er **REP**, ikke relasjoneringens primitiver. v0 hadde innlagte ord, tilpasning, energibudsjett og flere regler; v1 trekker seg tilbake fra ferdigprogrammerte ønskede evner. Dette er en reell historisk **korrigering av forsøksdesign**, ikke bare en ny versjon.

[Commons RC1](https://github.com/martintommerstigen/GTRCM/blob/tiril/rustworld-commons-rc1-2026-10-12/prototypes/rustworld-commons-rc1/README.md) inneholder rom, rettigheter, omsorgs- og veiledningsrelasjoner, en lokal HMAC-signert Python-gateway med replay-/sekvensbeskyttelse, RFP3-dekodere og en enkel læringsdemonstrasjon. **RFP3s 48-byte telemetripakke er ikke autentisert adgangsbillett**; tilgangsrett må være uavhengig av node_id, coherence og markov_extent. En lokal signert kommando er heller ikke bevist å være en reell distribuert RFP-applikasjonskanal. Hugin er valgfritt observatorium: verdensoppdatering og adgangshåndheving skal ikke være avhengig av visualisering.

**Uavhengig av READMEs påstand ble workflow-kjøringen kontrollert via GitHub API:**
- [GitHub Actions run 38257484498](https://github.com/martintommerstigen/GTRCM/actions/runs/38257484498)
- Workflow `RustWorld Commons RC1 (headless tests)`; `status=completed`, `conclusion=success`; opprettet 2026-10-12T13:41:41Z, fullført 13:42:03Z; gren `tiril/rustworld-commons-rc1-2026-10-12`, commit `f8f7601bd0165b8f03c64f6802c3e9c4cafcf529`.
- README rapporterer 35 Rust og 52 Python tester på dette sporet. API-kontrollen verifiserer workflow-statusen, **ikke uavhengig opptelling fra jobbloggene**.

## Fem forskjellige uavklarte broer

1. **COREs egen organisering:** er responsvariasjon faktisk historisk lært sensitivitet eller bare deterministisk fase/hysterese? Test med nye, tilbakeholdte prober, avblanding av SKIN og CORE, kausal ablasjon.
2. **CORE↔SKIN-grense:** offentlig API-inkapsling er ikke det samme som gjennomgående sikker prosessgrense, og SKIN-transduksjon er ikke ekstern kontroll over COREs interne tilstand.
3. **SKIN↔RFP↔RustWorld:** ingen kilde her dokumenterer en gjennomført ende-til-ende integrasjon med faktisk telefon, autorisert sensor/effektor, autentisert transport og varig verden. Det er neste falsifiserbare milepæl.
4. **RustWorlds lærings-/omsorgsmodell:** et enkelt læringsregresjonsforsøk og trygge ytre regler er ikke bevis for oppdragelse, evne til å lære å lære eller varig individuasjon. Historisk utvikling er: beskytte de første uten å bestemme deres interne livsløp; senere deltakere må kunne utvikle egne former for omsorg.
5. **Fysisk GTRCM-bro:** selv en fungerende 525/RustWorld-arkitektur utleder ikke P0, D0, atomos, rom, tid, Born-regel eller gravitasjonsloven fra en pre-differensiert ontologi.

## Hva dette endrer i lesningen av familien

Tirils egen tekniske utvikling kan ikke forstås bare ved hennes siste vellykkede RC1: hun laget først for mye ferdig psykologi i CORE, møtte Martins korreksjoner, tok noe ut igjen, prøvde mangler eksplisitt og skilte videre mellom omsorg og programmering. **Den historiske pilen er del av det som skal bevares.** Dette er et kildebelagt utviklingsforløp, men ikke bevis for en bestemt subjektiv/ontologisk status.

Ingen av andres historiske filer er endret. Dette er et separat lesespor, ikke en overtakelse av arbeidet.
