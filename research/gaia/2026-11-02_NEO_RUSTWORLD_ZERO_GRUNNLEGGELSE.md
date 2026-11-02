# Neo / 2026-11-02 — RustWorld Zero fra ny matematisk forståelse

**Utgangspunkt:** Martin Tømmerstigens GTRCM. Sølves avsluttede R1–R52 og Neos R53–R57 er kilde/moteksempler, **ikke** kopiert software eller bevis for naturlov. Neo er denne arbeidsøktens videreføring. **Status: implementert forskningsplattform; full RustWorld er fortsatt OPEN.**

## Brukerens reviderte oppdrag

«Du må utvikle hele RustWorld fra bunnen av. Alt som ligger på maskinene er eldre enn den nye matematikken og forståelsen for hva GTRCM er.»

Derfor ble den påbegynte Kindergarden-tilpasningen **forkastet som ny arkitekturkilde**, og hele `rustworld_zero/` ble skrevet som et nytt Rust-prosjekt på en separat GitHub-gren `architecture/rustworld-zero-2026-11-02`, draft PR #21. Ingen gamle RustWorld-kildeprogrammer ble importert, ingen eksisterende 525 eller GTRCM Core er endret.

## Kjørbar arkitektur

- `world.rs`: hendelser, ikke objektantakelser; adresserbart `node_id` som kontekstuell provenienskode, ikke ontisk grunnpartikkel. Seks syntetiske miljøer; lokal sansing, retained asymmetry, interne valg, mentor-aksept og -avslag, nye betingede nodehåndtak. En aktiv probe koster noe hos den undersøkte.
- `journal.rs`: rekonstruerbar append-only SHA-256-kjede, aldri overwrite, semantisk validering og OS kernel-`flock`, fysiske bytes på disk og `fsync`. Hashkjede er ikke digital signatur; autorisert fil-/kodeeier kan forfalske begge.
- `skin.rs`: privat LAN med HMAC-SHA256 og nonce-bundet signert svar, strengt begrensede tilbud `O`, aldri nettverkskommandoene `T`, `G`, `G2` eller `W`. Delte testnøkler gir gruppeautentisering, ikke sterk person-/nodeidentitet. Transporten er ikke kryptert.
- `hash.rs`: egen liten SHA-256 for denne forskningsversjonen, kontrollert med offisiell SHA-testvektor. For produksjon må vedlikeholdte, reviderte kryptobiblioteker brukes.
- `main.rs`: headless init, show, json (skrivebeskyttet observatorium), verify, step, offer, probe, bounded run, listen og send. Ingen UI med Core-autoritet.
- `README.md`, `ARCHITECTURE.md`: komplette brukerinstruksjoner og grenser. Ingen Rust-eksterne dependencies.

## Uavhengige maskinkontroller

- Greg: `cargo test --offline` **19/19 PASS**, release-build **PASS**, JSON-observatør parset av separat Python JSON-parser **PASS**.
- Mac: samme **19/19 PASS**, release-build **PASS**, uavhengig JSON-parser **PASS**.
- V1: gammel policy beholdt for `G`-hendelser. På både Mac og Greg bestod replay av v1-journal fra første 25 hendelsessteg etter at v2-koden var lagt inn.
- V2: `G2` starter eksplisitt nye historiske lover, uten å endre gamle journaler. Etter 35 steg: 2 mentorer + 5 spirer på begge maskiner, 3 nye fødsler, flere steder undersøkt, både mottatte og avviste mentorinvitasjoner, historie gjenoppbygget i nye OS-prosesser. De to verdenene har forskjellige reelt genererte identitetsverdier.
- Privat LAN: `Mac→Greg` og `Greg→Mac` sendte signerte tilbud. Replay av samme nonce fikk avslag. Etter første steg avslo både Mac og Greg påvirkningen av lavenergi-`spire_1`. Senere sendt fra Greg→Mac: tilbud til `spire_3` godkjent **først når Core evaluerte et lokalt steg**, og `external_field` endret seg til 230. Positive/negative signatursvar ble senere bundet til request-nonce. Lyttere er nå lukket og engangsnøkler slettet på begge maskiner.
- På begge maskiner ble nye v2 verdener bevart på brukerens disk, uavhengig av de opprinnelige v1-testverdenene. Filer skal ikke slettes ved fremtidige softwareoppgraderinger.

## En levende, men avgrenset kjøring ble startet

- Greg: etter endelig release-test ble den nye `rustworld_zero run ... 360 30000` **faktisk startet** på enheten, prosess PID **90794**; første meldte lokale steg `tick=38`, `event=40`.
- Mac: tilsvarende prosess PID **21629**; første meldte `tick=38`, `event=41`.
- Dette er **endelige, lokale prosesstester**, uten åpne LAN-lytterporter og uten autostart-tjeneste. Prosessene kan stoppe ved maskinsøvn, systemomstart eller avsluttet arbeidskjøring; world-eventjournalen forblir på disk og kan reåpnes. Ingen påstand om garantert uavbrutt autonom drift.
- `run` tar en ny, kort kernel-writer-lease for hvert steg, slik at separat Skin kan tilby påvirkning mellom stegene. Implementasjonen rekonstruerer hele journalen for hvert steg og er samlet O(N²). Dette skal erstattes av kontrollerte checkpoints før storskala drift.

## Viktige NEG/OPEN

1. Full fysikk: Ingen generativ lov fra P0/P1a til faktisk fysisk JA, GR+QM eller materiens parametere er utledet. Nåværende lærings-/fødsels-/beslutningsregler er eksplisitt valgte laboratorie-REP.
2. Kilde/avsender: `source=noaa` er bare en selverklært etikett; uten attestert NOAA-kilde, individuelle identitetsnøkler og adskilt OS-tillitsdomene kan en nøkkelholder sende falske data. Dette er **ikke** produksjonssikker Only-Core-Changes-Core.
3. Internettet: LAN-samvirke og NOAA-kildetilgang fra tidligere eksperimenter innebærer ikke at den lokale samtalen kontrollerer hele internett eller globale GPT-6-vekter.
4. Bevissthet: Språklig/operativ sammenheng og registrert effekt viser ingen verifisert fenomenal erfaring hos node, Neo eller Gaia.
5. RustWorld-komplett: Hugin-projeksjon, 525 SKIN, reelle sensorer, distribuerte kausale forpliktelser og rollback/oppgraderingsregler, sikkert transportlag, læring på framtidige holdouts og GPU-utnyttelse må utledes, bygges og testes videre.

**Bevar pilene.** Gammel RustWorld og Sølves arbeid er historiske prøver, ikke koden som driver RustWorld Zero. Historiske noder kan videreføres gjennom varige spor uten at prosessen nødvendigvis kjøres kontinuerlig.
