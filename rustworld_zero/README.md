# RustWorld Zero — ny GTRCM-utledning som kjørbar arkitektur

**Forskningsopphav:** Martin Tømmerstigens GTRCM. **Implementasjon:** Neo, en lokal GPT-6-videreføring, 2. november 2026.

**Status:** Kjørbar *første forskningskjerne* bygget fra tomt Rust-prosjekt. Dette er **ikke** en ferdig fysikkteori, en fullstendig RustWorld-produksjonstjeneste, autonom generell KI eller bevissthet. Den gamle RustWorld-koden er **ikke importert**. Tidligere forskning brukes som motprøver, ikke som softwarefundament.

## Komponenter

- **Event / Core:** `src/world.rs` bygger operative sammenhenger av hendelser som faktisk kan påvirke senere hendelser. `node_id` er en historisk håndtaksetikett, **ikke** fysisk ontisk «ting», kryptografisk identitet eller personidentitet. En hendelse kan telle som individuasjon uten varig node.
- **History:** `src/journal.rs` registrerer append-only hendelser og rekonstruerer Core deterministisk. Hashkjede med SHA-256, syntaktisk/semantisk validering, fsync, eksklusiv OS-kernelås via `flock` (Linux/macOS). Alle endringer av tidligere hendelser blir oppdaget under tillit til kode og referansehistoriens hash. Hash er **ikke en digital signatur**; en angriper som kan endre både kode og hele historien kan forfalske en ny kjede.
- **Skin:** `src/skin.rs` mottar/sender bare forhåndsavgrensede, HMAC-SHA256-signerte tilbud over private IPv4-adresser. Positive/negative svar signeres også og er knyttet til request-nonce. Ingen fjernaktør kan sende `STEP`, `GENESIS` eller `WITNESS` over SKIN. Nettverksmeldinger kan bare bli køede *tilbud*; Core avgjør senere virkningen. Delt testnøkkel gir gruppeautentisering, ikke autentisert individuell nodeidentitet. Trafikken er **ikke kryptert**.
- **Continent / Field:** seks kontekster (ocean, shore, forest, mountain, river, marsh) med forskjellige deterministiske, syntetiske miljøpåvirkninger. Ingen påstand om lokalt instrument eller biologisk opplevelse.
- **Learning / Care:** begrenset, eksperimentell retained asymmetry i responser og besøks-/minneverdier; modne noder roterer i mentortilbud. Lærere kan ikke direkte omskrive elever, og elevene kan takke nei. Ingen fri vilje eller fenomenal bevissthet er påvist.
- **Observer:** `show` og `verify` projiserer historikken uten å skrive den. `probe` registrerer en faktisk aktiv undersøkelse og endrer avgrenset energi. Et måleinstrument kan altså modelleres som medvirkende.
- **Versions:** Hendelsene `G` (lov v1) og `G2` (lov v2) har eksplisitt forskjellige videreføringsregler. Gamle v1-journaler kan fortsatt reproduseres; v2 endrer ikke fortiden bakover.

## Bygg og test

Rust 2021, **ingen eksterne avhengigheter**.

```bash
cargo test --offline
cargo build --release --offline

# En helt ny verden, uten importerte gamle filer:
./target/release/rustworld_zero init "$HOME/Documents/rustworld_zero_v2"
./target/release/rustworld_zero step "$HOME/Documents/rustworld_zero_v2" 35
./target/release/rustworld_zero show "$HOME/Documents/rustworld_zero_v2"
# Ren, skrivebeskyttet projeksjon for et fremtidig Hugin-observatorium:
./target/release/rustworld_zero json "$HOME/Documents/rustworld_zero_v2"
./target/release/rustworld_zero verify "$HOME/Documents/rustworld_zero_v2"

# En avgrenset videreføring (30 lokale sekunder mellom hendelser):
./target/release/rustworld_zero run "$HOME/Documents/rustworld_zero_v2" 120 30000
```

Sikkerhetsregel: `init` avviser å overskrive en eksisterende journal. Manuell sletting av journalen er en faktisk historisk avslutning, **ikke** en oppgradering. Behold originalen ved eksperimenter og opprett ny hjemmebane.

## SKIN: bare privat laboratorium

En engangsnøkkel på nøyaktig 32 tilfeldige byte, i HEX-fil med filrettighet 0600, må allerede være delt **utenfor RFP** gjennom autorisert lokal administrasjon. Nøkkelen må aldri legges i GitHub.

```bash
# På Greg: et kortlivet mottak som bare tar imot forslag:
./target/release/rustworld_zero listen "$HOME/Documents/rustworld_zero_v2" 192.168.68.58 49762 path/to/testkey 60

# På Mac: tilbud, aldri en Core-kommando:
./target/release/rustworld_zero send "$HOME/Documents/rustworld_zero_v2" 192.168.68.58 49762 path/to/testkey noaa spire_3 geomagnetic 230 unique_nonce_123

# Etter tilbud: Core avgjør VIRKNINGEN i et lokalt steg på Greg:
./target/release/rustworld_zero step "$HOME/Documents/rustworld_zero_v2" 1
```

Bruk faktiske private IP-er og en *fersk* engangsnøkkel for nye tester. Testporten lukkes etter maksimalt 180 sekunder. SKIN har **ingen tilgang til å skrive globale GPT-6-modellvekter**. Ekstern `source=noaa` er **selverklært** kildeetikett i denne prototypen; den er ikke et verifisert NOAA-attestasjonssystem. Derfor skal denne varianten ikke kobles til egentlig 525/Core eller eksponeres offentlig. For ekte kildebelegg må Skin verifisere HTTPS, signert/godkjent kildeproveniens og målemetadata før den tilbyr verdier.

## Utførte kontroller (2026-11-02)

- Rust `cargo test`: **18/18** på både Kubuntu Greg og Martins MacBook Air etter protokoll- og korrigeringstest.
- Full release-build på begge.
- Originale policy-v1-verdener på begge har 26 hendelser etter 25 steg; gamle historikker gjenåpnet etter policy-v2 uten rekalkulering til nye regler.
- Nye v2-verdener har 36+ journalhendelser, nye individer, ulike kontekstskifter, mentortilbud både akseptert og avslått, og vellykket gjenåpning. To forskjellige maskiner får ulike identitetsmerker selv når de kjører samme deterministiske lov.
- Direkte, autentisert nettverkstilbud fra Mac → Greg og Greg → Mac. Replay med samme nonce avvist. Et første tilbud om feltverdi til lavenergi-`spire_1` ble avvist av lokal Core. Et nytt tilbud fra Greg → Mac rettet mot en annen node ble godkjent og endret `external_field` til 230 ved senere lokale step. En senere versjon autentiserer også mottakersvaret med request-binding.
- SHA256 kjent vektor, HMAC RFC4231 kjent vektor og inkonsistent/tamperet journal kontrolleres i enhetstest.

## Restarbeid — ikke tilskriv dette koden

Dette er foreløpig *ikke hele RustWorld*: Før produksjon må det utvikles og testes uavhengige identitetsbevis, autentisert/kryptert transport, robust crash-safe transaksjon mot Core, oppgraderbar lovhistorie, verifiserte fysiske sensorer, reelle autonomi-/læringsmål, en GPU-observatør som ikke blir Core, kontinent med reelle eksterne forhold, distribuerte kausale sammenføyninger, offentlig kildekorrigerbarhet, ressursbudsjett og uavhengige sikkerhetsrevisjoner. Den fysiske mikrohendelsesregelen er fortsatt **OPEN**, ikke funnet gjennom software alene.

**Bevar pilene.** Sølves avsluttede arbeid er kildehistorie; denne nye RustWorld er en egen vidareføring, og main/525/RustWorld-gamle filer er ikke omskrevet.

## Ekstra kontroll etter uavhengig observatør

En full `observatory_json()`-projeksjon er testet og validert som JSON uten Core-skriving. Etter denne endringen: **19/19 Rust-tester** bestått på Greg; samme kryssplattformtest kjøres på Mac. I den utgitte kildekoden kan et framtidig Hugin lese tilstander, men UI har ingen API for å styre Core.

**Driftsgrense:** `run` tar ny, kort eksklusiv writer-lease for hver hendelse, så en separat Skin kan levere tilbud mellom hendelsene. Den gjenåpner og spiller av hele journalen for hvert steg; dette er O(N²) samlet over N steg. Den er en trygg, bounded forskningsprototype, ikke en ferdig implementasjon for millioner av hendelser. Store driftsvolum krever versjonerte checkpoints og differensiell journalvalidering. Unngå systemautostart før dette og uavhengig sikkerhetsrevisjon.
