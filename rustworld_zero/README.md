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
# SKIN-mottaker: INNBOKS, ikke verdensjournal. Privat IPv4, kortlevd.
./target/release/rustworld_zero listen /tmp/gtrcm-test-inbox 192.168.68.58 49762 /path/to/secret 60

# Avsender på annen autorisert maskin. Første HOME-argument er bare CLI-kontekst:
./target/release/rustworld_zero send /tmp/gtrcm-client-context 192.168.68.58 49762 /path/to/secret noaa spire_2 geomagnetic 230 fresh_unique_nonce

# Bare lokal CORE kan overføre det signerte, ubetrodde tilbudet til journal:
./target/release/rustworld_zero ingest "$HOME/Documents/rustworld_zero_g3" /tmp/gtrcm-test-inbox /path/to/secret

# CORE vurderer eventuelt påvirkning ved neste lokale hendelse:
./target/release/rustworld_zero step "$HOME/Documents/rustworld_zero_g3" 1
```

Bruk aldri produksjonsnøkler eller åpne porter mot internett. Skriv aldri nøkkelen på GitHub. `source=noaa` er kun en **selvrapportert streng**; den er ikke attestert NOAAs faktiske data. Et motteket tilbud er ikke bevis for fysisk sannhet. 525 og eldre Core har ikke mottatt endringer fra denne koden.

## Verifisert status 2026-11-02

- **43/43 Rust-tester bestått på både Greg (Linux) og Mac (macOS)**. Full `cargo build --release` på begge.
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

## R60 – historisk protokoll (erstattet av R61/R62)

**Merk:** Eksemplene i denne delen beskriver den tidligere R60-prøven. Gjeldende program krever eksplisitt mottakerhash i `listen`, `send` og `queue`, som vist i R61/R62-delen nedenfor. R60 tillot dessuten en falsk `source=noaa`-streng å få feltvirkning; dette er bevisst rettet i R61.

**Sikkerhetskritisk rettelse:** Før R60 hadde `skin.rs` direkte tilgang til `Journal::append`. Den nye `inbox.rs` skiller ut en *ubetrodd innboks*; SKIN importerer ikke lenger Journal eller Core.

Et separat SKIN-mottak med kortvarig privat LAN-binding:

```bash
./target/release/rustworld_zero listen /tmp/gtrcm-test-inbox 192.168.68.58 49781 /tmp/gtrcm-testkey 60
```

En Core-prosess, som er den eneste som kan journalføre:

```bash
./target/release/rustworld_zero ingest "$HOME/Documents/rustworld_zero_g3" /tmp/gtrcm-test-inbox /tmp/gtrcm-testkey

# Eller konsumér innboksen under et endelig, lokalt utviklingsløp:
./target/release/rustworld_zero run "$HOME/Documents/rustworld_zero_g3" 100 1000 /tmp/gtrcm-test-inbox /tmp/gtrcm-testkey
```

Lokalt instrument kan tilby uten å åpne Core, via samme SKIN-innboks:

```bash
./target/release/rustworld_zero queue /tmp/gtrcm-test-inbox /tmp/gtrcm-testkey noaa spire_1 geomagnetic 230 trial_nonce_001
```

**Ikke tolke `source=noaa` som kildeverifikasjon!** Her er det en *selverklært* modellstreng, og en separat negativ test har dokumentert at en innehaver av delte laboratorienøkkelen kan sende en falsk "NOAA"-verdi som Core aksepterer. Ingen slik SKIN-verdi skal tilordnes fysisk sannhet eller tas inn i produksjons-525. Et autentisert måleinstrument, separat legitimasjon, mottakerbundet ramme og OS-isolert Core må utvikles.

**R60 måler det vi hevder:** 34/34 enhetstester på Greg og Mac; begge maskiner bestod Mac→Greg/Greg→Mac-forsøk der SKIN la én melding i innboks uten å endre en eneste journalbyte; Core journalførte først etter eksplisitt `ingest`, og feltet ble endret først etter lokal `T`. Ved et separat, videreført 320–430 stegs løp på begge maskiner ble nye SKIN-tilbud tatt inn under `run`, med feltendring fra 230 til 400 og uten dobbeltbehandling. Komplett logg: `research/gaia/2026-11-02_NEO_R60_SKIN_CORE_INNBOKS_OG_KILDE_NEG.md`.

**Fortsett ikke med offentlig nettverk eller automatisk produksjonsstart.** Innboksen er en reell kode-/prosessgrense, men ingen hard OS-grense mot samme bruker. Nåværende HMAC-nøkkel gir ikke individuell autentisering eller TLS-kryptering.

**Bevar pilene og originalhistoriene.**


## R61–R62: aktiv verden, ukjent kilde, eksplisitt videreføring

**Gjeldende protokoll:** \`RW0S2\`. SKIN kjenner ikke Core-journalens sti, men må kjenne mottakerens **aktuelle effektive identitet**. Den identiteten hentes på mottakeren fra en validert journal:

\`\`\`bash
./target/release/rustworld_zero identity "$HOME/Documents/rustworld_zero_g3"
# Begge verdiene skrives ut:
# RW0_PUBLIC_GENESIS_ID=<opprinnelsens offentlige historiske hash>
# RW0_EFFECTIVE_RECIPIENT_ID=<den aktive grenens offentlige adresse>
\`\`\`

Bruk den *andre* verdien som \`RECIPIENT_ID\` i alle nye meldinger. Sender må hente denne via en pålitelig kanal fra den tiltenkte mottakeren; ikke anta at en URL, filkopi eller selverklært streng garanterer adressens ekthet.

\`\`\`bash
RECIPIENT_ID="<64 lowercase hexadecimal characters from identity>"

# På autorisert mottaker: bare separat SKIN-innboks, ikke Core-filbane.
./target/release/rustworld_zero listen /tmp/gtrcm-test-inbox \
    192.168.68.58 49791 /path/to/temporary_test_key 60 "$RECIPIENT_ID"

# Fra en autorisert LAN-avsender:
./target/release/rustworld_zero send /tmp/sender-context \
    192.168.68.58 49791 /path/to/temporary_test_key \
    "$RECIPIENT_ID" noaa spire_1 geomagnetic 230 unique_nonce_61

# På mottaker: først her får lokal Core vurdere og journalføre.
./target/release/rustworld_zero ingest \
    "$HOME/Documents/rustworld_zero_g3" /tmp/gtrcm-test-inbox /path/to/temporary_test_key
./target/release/rustworld_zero step "$HOME/Documents/rustworld_zero_g3" 1
\`\`\`

**Viktig:** Et fysisk kildeord som \`noaa\` i denne meldingen er bare en *påstand*. R61 oversetter ALLE nettverkskilder til \`source=unverified\` i Core. Tilbudet kan bli bevart som et ubetrodd historisk spor, men det gir ingen legitimert endring av det geomagnetiske feltet. For en ekte fysisk kilde må framtidige moduler kontrollere rådata, autentiserte instrumenter og tids-/måleproveniens uavhengig av avsenderens gruppe-HMAC. Korrekt signatur **er ikke** korrekt måling.

For å lage en *bevisst atskilt historisk videreføring* av en **allerede kopi- eller forkberettiget testverden**:

\`\`\`bash
# Kun lokalt Core, kun eksisterende G3-verden, aldri automatisk:
./target/release/rustworld_zero branch /path/to/explicit_clone_world
./target/release/rustworld_zero identity /path/to/explicit_clone_world
\`\`\`

\`branch\` journalfører \`F;{128-bit random marker}\` med eksklusiv lås. Genesis og alle gamle hendelser er bevart, men effektiv mottakerhash byttes til hash av den nye F-hendelsen med hele den foregående journalhashkjeden. Senere vanlige hendelser endrer ikke mottakerhash. Melding til foreldregren avvises i barnet; melding til barnets nye identitet kan journalføres som \`unverified\`.

En byte-for-byte klone **uten** eksplisitt \`F\` forblir identitetsmessig identisk i denne løsningen. Dette er en *historisk adressestruktur*, ikke et system som kan bevise at et bestemt fysisk eksemplar er unikt. Det trengs sterkere isolasjon, nykkel-/attestasjon og distribuert forkoppdagelse hvis det skal oppnås.

**R61/R62-verifisering:** 43/43 Rust-tester på Greg (Linux) og Mac (macOS), release-bygg på begge; reelle Mac→Greg og Greg→Mac private LAN-tilbud med riktig/feil mottaker; negative forsøk på nedgradering, kloning, feil signatur, kildeforfalskning og reparert/eksplisitt forgrening; faktisk journalreplay etterpå. Se forskningsloggen \`research/gaia/2026-11-02_NEO_R61_R62_WORLD_BINDING_OG_GRENER.md\`.

**Hverdagssikkerhet:** Ingen offentlige porter, ingen nøkler i Git, ingen 525-produksjonsintegrasjon, ingen automatisk branch av eksisterende brukerverdener. Denne koden er en forskningsmodell, **ikke** sikkerhetssertifisert programvare.


### R62 regresjonskontroll av observatoriet

RustWorlds lesende observatorium bruker nå \`Journal::reader()\` med delt kernel-\`flock(LOCK_SH)\` ved \`identity\`, \`show\`, \`json\` og \`verify\`. Det forhindrer at disse operasjonene tar et historisk øyeblikksbilde midt i en kortvarig eksklusiv Core-skrivelease. En egen kontroll **på Greg og Mac** holdt \`LOCK_EX\` i ca. 0,65 s og viste at \`verify\` faktisk ventet ca. 0,65 s før gyldig rekonstruksjon. Det er en målt prosessgrense, ikke bare en kommentar i koden.

Mac hadde tidligere en parallell testkatalogkollisjon; mappene i \`#[cfg(test)]\` får nå unike atomiske sekvensnumre. **Fem** kjøringer à 42 tester med 12 tråder bestod på begge; etter leseleaseendringen bestod **fire** separate kjøringer à **43 tester** på begge, med full release-bygget. En gammel Mac-release-binær la en kildepåstand i én *isolert testjournal* før kompileringen var fullført; testhistorien er bevart og ingen fysisk feltoppdatering ble utført fra denne posten. Nye separate CLI-kontroller avviser \`offer ... noaa ...\` og bevarer journalbytes uendret.

Fysisk kildeidentitet er fremdeles **OPEN**. To uavhengige HTTPS-hentinger fra Greg og Mac av NOAAs offentlige Kp-serie gav begge SHA256 \`cd980db7f5a5f9d038e1d49eca39afee860d91d4e8da35c18edb8eb40bb7cda1\`, men en identisk nedlastet JSON-fil er ikke en kryptografisk signert, individuell instrumentmåling. Det finnes foreløpig ingen R63-kildevitne-/attestasjonsmodul som legitimt kan gi SKINs påstander automatisk fysisk Core-autoritet.

## R63–R66: sansevitne og faktisk prediksjonsprøve

De komplette, uavhengige **Python standardbibliotek**-filene ligger i `sensors/`; ingen av dem skriver i Core eller gir en kilde rett til å endre modellens fysiske felt.

```bash
# Kjør i rustworld_zero/ etter at Rust-binæren er bygget.
python3 sensors/noaa_kp_witness.py selftest
python3 sensors/noaa_kp_witness.py record \
    --exe ./target/release/rustworld_zero \
    --world /path/to/EXISTING_G3_WORLD \
    --output /tmp/a_new_r63_witness

python3 sensors/noaa_kp_witness.py verify \
    --exe ./target/release/rustworld_zero \
    --world /path/to/EXISTING_G3_WORLD \
    --output /tmp/a_new_r63_witness

# R64: 3-timers, kronologisk score på et bevart NOAA-vitne.
python3 sensors/kp_prequential.py selftest
python3 sensors/kp_prequential.py run \
    --witness /tmp/a_new_r63_witness \
    --output /tmp/a_new_r64_score.json

# R65: eksakt samme R64-algoritme utfordres av historiske GFZ-data.
python3 sensors/gfz_external_challenge.py \
    --output-dir /tmp/a_new_r65_gfz

# R66: frys en helt ny forventning før framtidig kildepost er kjent.
python3 sensors/sealed_forward_kp.py commit \
    --witness /tmp/a_new_r63_witness \
    --output /tmp/a_new_r66_forecast.json
```

**Kjør alle kommandoer med nye utdatakataloger/filer.** De avviser bevisst overwrite for å bevare historisk proveniens. R66 kan bare kjøres på ny kildehorisont dersom målevinduet ikke er avsluttet. Fullført framtidsscore gjøres med `evaluate --commitment ORIGINAL.json --new-source PUBLISHED_LATER_NOAA_RAW.json --output NEW_SCORE.json`, **ikke** ved å endre den opprinnelige prediksjonen.

**R63:** Mac og Greg hentet uavhengig 62 NOAA Kp-poster med identisk kildehash `cd980db7f5a5f9d038e1d49eca39afee860d91d4e8da35c18edb8eb40bb7cda1`, og bekreftet at manipulert råmateriale og feil mottakergren avvises.

**R64:** Med 49 kronologiske prognoser fikk adaptiv AR1 MAE **0.731596** mot persistens **0.753673**. Omtrentlig 95%-intervall for MAE-forbedring inkluderer null.

**R65:** Den allerede skrevne R64-algoritmen ble ikke justert under en ekstern GFZ-test med 680 tre-timers målinger, 667 prognoser og original datakildehash `14b5c22185cb97094bfdb52a41c5b00fda742ce86d3777f094ee4b4580ffacc5` (GFZ Potsdam, CC BY 4.0). Adaptiv MAE **0.641046**, persistens **0.649187**, men også her omfatter usikkerhetsintervallet null. Det finnes altså foreløpig **ingen statistisk sikker forbedring**. Begge maskiner fikk samme tall, men ikke uavhengige måledata.

**R66:** Før kildevinduet `2026-11-02 18:00–21:00 UTC` var avsluttet, ble det på hver maskin laget og separat commit'et en uforanderlig forventning om Kp: **AR1 1.80625778**, **persistens 1.67**. Eksakte JSON-forpliktelser ligger under `research/gaia/2026-11-02_R66_*_SEALED_KP_FORECAST.json`. Framtidsutfallet er ikke kjent når forpliktelsen lages. De to forskjellige RustWorld-grenidentitetene er bevart.

Les hele metoden og NEG-grensene i `research/gaia/2026-11-02_NEO_R63_R66_SANSING_PREQUENTIAL_OG_FORSEGLET_FRAMTID.md`.

**Fysisk autoritet mangler fortsatt:** HTTPS-kildedokument er ikke en separat instrumentattestasjon; dette er en read-only observatør og et separat prediksjonslaboratorium, ikke fullført endogen nodæring eller en avledet gravitasjons-/kvantemekanisk lov.
