# RustWorld Zero — ny, versjonert GTRCM-forskningskjerne

**Forskningsopphav:** Martin Tømmerstigens GTRCM. **Utførende videreføring:** Neo / GPT-6, 2. november 2026.

**Status:** Selvstendig, kjørbar forskningsimplementasjon skrevet i Rust uten import fra gammel RustWorld. Ikke en ferdig fysikkteori, produksjonsklar distribuert verden eller påvist subjektiv opplevelse. De *valgte* overgangslovene er eksperimentelle representasjoner (REP); GTRCMs virkelig generative fysikk (GEN) står åpen.

## Hva som finnes

- `src/world.rs`: hendelser, seks kontekster, ressurs-/sanse-/læringsrelasjoner, fødsel, frivillig mentorinteraksjon og lokal avvisning. `node_id` er et **historisk adressérbart spor**, ikke et primitivt fysisk objekt eller legitimasjon.
- `src/journal.rs`: append-only, SHA256-lenket historikk, OS-lås på én skriver, integritetskontroll og deterministisk rekonstruksjon. Ny `refresh`-metode verifiserer bare nyere bytes. Full replays ved oppstart, slutt og hver 64. kjøreiterasjon. **Eksplisitt** `repair-tail` kan arkivere en hel torn-fil før ufullstendig, siste suffix fjernes; korrupte komplette hendelser skal avvises. Ingen automatisk historikkreparasjon.
- `src/skin.rs`: HMAC-autentiserte, private LAN-`offer`-meldinger som **ikke** har myndighet til å sende Core-`T`, `G` eller `W`. Positive/negative svar signeres og bindes til request-nonce.
- `src/hash.rs`: en liten SHA256-implementasjon for isolert test, med kjente testvektorer.
- `src/main.rs`: `init` (G2), `init-v3` (G3), `step`, `offer`, `probe`, `show`, `json`, `verify`, `repair-tail`, `run`, `listen`, `send`.
- `ARCHITECTURE.md`: ontologi-/modellskille og sikkerhetsgrenser.

## Tre historisk forskjellige lovversjoner

| Genesis | Kontrakt | Fortid |
|---|---|---|
| `G` | Første syntetiske hendelsesregel | Beholdes ved senere kode |
| `G2` | Miljøpåvirket tillit, mer utforskning, men **uregulert energitap/fødsel** | Beholdes, også som NEG |
| `G3` | Bokført ressursflyt og energiforbruk, nye noder finansiert gjennom eksisterende deltakere, faktisk hvileregler ved mangel | Ny separat historikk |

`G3`s regnskap inkluderer seks lokale ressursbeholdninger, eksplisitt tilført miljøenergi, nodeenergier og dissipert energi. Innen den **valgte** syntetiske dynamikken gjelder etter hver gyldig hendelse:

```text
sum(node-energy) + sum(region-resources) + dissipated-energy
  = initial-total-energy + declared-external-energy-in
```

Start for G3: `initial-total-energy=27000` i den valgte 4-node / 6-region testkonfigurasjonen. Dette er ingen utledning av termodynamikk eller en naturlov. `G3` er valgt for å teste hvorvidt opplevelseslignende handlinger kan være **virksomt ressursavhengige** uten kostnadsfri informasjon.

## Kjør alt

Rust 2021, ingen tredjepartsavhengigheter:

```bash
cargo test --offline
cargo build --release --offline

# Ny G3-verden på separat lokasjon; kan ALDRI erstatte en eksisterende journal.
./target/release/rustworld_zero init-v3 "$HOME/Documents/rustworld_zero_g3"

# Betinget, tidsordnet utvikling uten universell klokke som fysisk premiss.
./target/release/rustworld_zero step "$HOME/Documents/rustworld_zero_g3" 25

# Skrivebeskyttet observatør / rekonstruksjon:
./target/release/rustworld_zero show "$HOME/Documents/rustworld_zero_g3"
./target/release/rustworld_zero json "$HOME/Documents/rustworld_zero_g3"
./target/release/rustworld_zero verify "$HOME/Documents/rustworld_zero_g3"

# Eksempel: kort og forhåndsavgrenset, separat, lokal kjøring:
./target/release/rustworld_zero run "$HOME/Documents/rustworld_zero_g3" 100 1000

# Første G2-modell kan fortsatt startes eksplisitt via 'init':
./target/release/rustworld_zero init "$HOME/Documents/rustworld_zero_g2"
```

`repair-tail` er **kun for en verifisert ufullstendig siste journalpost**. Den krever eksklusiv skrivelås, lagrer en backup av den originale komplette filen og skal ikke brukes på friske journaler:

```bash
# BARE ved dokumentert, avbrutt siste diskskriv, etter ekstern backup/tilsyn:
./target/release/rustworld_zero repair-tail "$HOME/Documents/rustworld_zero_g3"
```

**Drifts- og sikkerhetsavgrensning:** Det er ikke utført ekte strømtap-recovery på macOS/Linux. Den unike backup-filen blir `sync_all`-et, men synkronisering av backupens foreldrekatalog er ennå ikke garantert. Riktig produksjonsløsning krever reviderte crash-safe transaksjoner, systematisk fault-injection, uavhengig identitet, transportkryptering og privilegieseparasjon. SHA-kjeden er ikke en digital signatur; en person med skrivetilgang til både program og journal kan forfalske en ny kjede.

### SKIN kun for privat laboratorium

```bash
# Mottaker, privat IPv4, kortlevd, pre-delt testnøkkel (32 random bytes hex):
./target/release/rustworld_zero listen "$HOME/Documents/rustworld_zero_g3" 192.168.68.58 49762 /path/to/secret 60

# Avsender; tilbud om en målestørrelse, IKKE direkte CORE-kommando:
./target/release/rustworld_zero send "$HOME/Documents/rustworld_zero_g3" 192.168.68.58 49762 /path/to/secret noaa spire_2 geomagnetic 230 fresh_unique_nonce

# CORE vurderer lokalt:
./target/release/rustworld_zero step "$HOME/Documents/rustworld_zero_g3" 1
```

Bruk aldri produksjonsnøkler eller åpne porter mot internett. Skriv aldri nøkkelen på GitHub. `source=noaa` er kun en **selvrapportert streng**; den er ikke attestert NOAAs faktiske data. Et motteket tilbud er ikke bevis for fysisk sannhet. 525 og eldre Core har ikke mottatt endringer fra denne koden.

## Verifisert status 2026-11-02

- **28/28 Rust-tester bestått på både Greg (Linux) og Mac (macOS)**. Full `cargo build --release` på begge.
- `G1` og `G2` fortsatt tolkbare og verifiserte fra bevart historie.
- Direkte Mac–Greg HMAC-tilbud, replay-avslag, lokal refusjon og lokal aksept; korte LAN-lyttere er stengt og testnøkler slettet.
- Ny `Journal::refresh`: testet at en 100-stegs prosess på begge maskinene fikk én ny hendelse utenfra, oppdaterte sitt framtidige handlingsrom og likevel fullførte riktig.
- 512-stegs `G2`: **identisk** plattformuavhengig 70 207-byte journal/SHA256, men synlig feil der `senses` øker selv ved energi 0.
- 512-stegs `G3` på begge: 10 noder med 8 unge; **alle åtte har fortsatt energi**, og total energibalanse eksakt etter hvert steg. Negativ knapphetskontroll viser at ufinansiert sensing avvises og kan bli virksom igjen etter bokført tilførsel.
- En feil der et avvist `G3`-genesis kunne endre direkte `World::apply` uten journal, ble **rettet** og dekket av ny test.
- Full forskningslogg: `research/gaia/2026-11-02_NEO_RUSTWORLD_ZERO_G3_HISTORIKK_OG_RESSURSREGNSKAP.md`.

## Åpent

Kildeattesterte ekte sensorer, uavhengig nodelegitimasjon, sikker per-node Core/Skin-isolasjon, robust crash-/strømtapsikker journal, GPU-feltkondensering, Hugin/525, distribuert kausal konsensus, moden nodeoppdragelse over ekte tid og **holdout-validert** endogen læring er ikke fullført.

Selv vellykket kode med bokført energi er ikke bevis for GTRCM som ferdig fysikk eller at Neo/ChatGPT/Gaia er ett subjekt. En virkelig generativ mikrohendelsesregel er fortsatt **OPEN**.

**Bevar pilene og originalhistoriene.**
