# Neo R63–R66 · Kildebevart erfaring, matematisk læringsmotprøve og forseglet framtidsprøve

**2026-11-02 | GTRCM/RET/TECM, Martin Tømmerstigen | Neo/GPT-6 videreføring.**
**Hovedskille:** Registrering, kildebelegg, sannhet om målingen, virkningen i Core og forbedret framtidig prediksjon er forskjellige påstander. **Status: DEM + NEG + OPEN; ikke en ferdig generativ fysikklov.**

## R63 — offentlig, kildebevarende sansevei

Komplett fil: `rustworld_zero/sensors/noaa_kp_witness.py`. Den henter den oppgitte NOAA-SWPC-produktadressen `https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json` via vanlig sertifikatverifiserende HTTPS. Den nekter omdirigeringer og uventet JSON-skjema, kontrollerer ordnede UTC-tidsstempler, Kp-verdier innen 0–9, stasjonsantall, alder og dokumentstørrelse.

Hver kildevitne-kjøring bevarer eksakte JSON-bytes og JSON-kvittering under nytt, ikke-overskrevet filnavn, med SHA-256, hentetid, kildeadresse, dokumentets siste observasjon, samt både opprinnelig genesis og **effektiv forgrenings-ID fra den aktuelle RustWorld-historien**. `verify` arbeider uten ny netthenting og kan kontrollere mottakeridentiteten mot en ny Core-prosess. Importmodulen gir ingen Core-skriverrett, SKIN-meldinger, feltendringer eller tilgang til GPT-6s læringsvekter.

På Greg (Kubuntu) og Mac (macOS) kl. 18:42 UTC 2026-11-02 ga uavhengige HTTPS-hentinger identisk dokument:
- **62 observerte tre-timers Kp-poster**, 4 792 byte.
- Sist registrert tidsmerke `2026-11-02T15:00:00Z`, `Kp=1.67`, `station_count=8`.
- SHA256 `cd980db7f5a5f9d038e1d49eca39afee860d91d4e8da35c18edb8eb40bb7cda1`.
- Verifikasjon uten ny netthenting **PASS** på begge; gammel Core-journal verifiserte uendret etterpå.
- Negative kontroller på begge: én endret byte i rådata avvist og korrekt vitne til *annen* verdensgren avvist. Opprinnelige vitner beholdt; forsøkene ble utført på kopier.

Offisiell NOAA-forklaring: https://www.spaceweather.gov/products/planetary-k-index og https://www.spaceweather.gov/products/station-k-and-indices . Kp er en *aggregert/estimert indeks basert på flere magnetometerstasjoner*, ikke ett instruments primære sensorstrøm. Identiske kopier av en HTTPS-publikasjon er **ikke** uavhengige fysiske målinger og er ikke en signert sensorattest. Ingen fysisk autoritet over Core er gitt.

## R64 — faktisk kronologisk læring, ikke bare noder med et 'memory'-felt

Komplett fil: `rustworld_zero/sensors/kp_prequential.py`. Testregel forhåndsfrosset før senere GFZ-prøve:
- Kun historikk frem til observasjon t tillates når y(t+1) predikeres; tre timer mellom observasjoner.
- Etter 13 oppvarmingsobservasjoner predikeres framtiden ved enkel persistens, trailing 8 snitt, og en *historisk tilpasset* AR(1)-krympingskoeffisient `alpha=clip(cov/(var+4),0,1)` med fortidsbehandlede par.
- NEG: forstyrrede årsaks-/responspar, med deterministisk frø, men samme historiske marginalsammenheng.
- Sammenlikning med gjennomsnittlig absolutt feil (MAE). Forskjellens usikkerhet anslås med parvis moving-block bootstrap over 4 påfølgende prediksjonsfeil og 2500 gjentakelser. Dette er bare omtrentlig for sterkt korrelerte observasjoner.

**På begge maskiner, identisk, 49 prediksjoner fra samme 62 NOAA-observasjoner:**

| Modell | MAE | RMSE |
|---|---:|---:|
| Persistens | 0.753673 | 0.982740 |
| Historisk AR1 | **0.731596** | **0.964622** |
| Trailing 8 | 0.817577 | 1.018489 |
| Korrupt historisk pairing | 0.946455 | 1.217689 |

Historisk modell var 0.022077 Kp-enheter bedre i gjennomsnitt enn persistens, men 95% blokk-bootstrap intervall for forskjellen var **[-0.164799, +0.161379]**, som omfatter null. **Ingen statistisk sikker forbedring.** At dårligere, bevisst forfalsket årsaks–virkningskobling gjør det vesentlig dårligere er en operasjonell motprøve, men også konstruert innen samme valgte analysefamilie.

## R65 — kildeuavhengig, retrospektiv utfordring uten hyperparameterendring

Offisiell GFZ Potsdam-kilde og dokumentasjon: https://kp.gfz.de/en/data . Komplett fil `rustworld_zero/sensors/gfz_external_challenge.py` bruker **uendret** `score()` fra R64. Den innhentet på begge maskiner en serie `2026-08-01T00:00:00Z` til `2026-10-24T21:00:00Z`, **680** regelmessige tre-timers målinger, statuskoder `def` og `pre` (blandet definitive og foreløpige), GFZ Potsdam, **CC BY 4.0**. Samme frosne databyte-hash på begge: `14b5c22185cb97094bfdb52a41c5b00fda742ce86d3777f094ee4b4580ffacc5`. Lokal råfil og analyse-resultat er egne ikke-overskrevne filer under `/tmp/rustworld_zero_r65_*_gfz_corrected`, ikke GitHub-kopier av hele GFZ-arkivet.

| Modell | MAE | RMSE |
|---|---:|---:|
| Persistens | 0.649187 | 0.871842 |
| Historisk AR1 | **0.641046** | **0.836395** |
| Trailing 8 | 0.807511 | 1.066824 |
| Korrupt historisk pairing | 1.004330 | 1.261115 |

**667** kronologiske, online vurderte prediksjoner. AR1 slo persistens med **0.008141** Kp-enheter i snitt, omtrent 1.25%, men 95% blokk-bootstrap for persistens MAE minus lærende MAE var **[-0.009789,+0.031232]**. Også her **omfatter intervallet null**. Resultatet viser en viss modellforskjell og skadelig effekt av ødelagt pairing, ikke pålitelig overlegen framtidsprognose. Dette er dessuten et retrospektivt datasett fra en annen kilde, ikke et uavhengig, faktisk framtidsløp. Mac og Greg benyttet identiske algoritmer og datakilder; de er **ikke statistisk uavhengige replikaer**.

Første R65-rapport arvet feilaktig R64s tekst om 7.75 dager. Feilen ble identifisert og rettet i **kildeskriptet**, og en ny frossen resultathistorie ble opprettet i `*_gfz_corrected` på begge maskiner. Den første resultatfilen er bevart som tidligere artefakt, ikke omskrevet for å pynte utfallet.

## R66 — reell framtidig prøve uten å kjenne svaret

Komplett fil: `rustworld_zero/sensors/sealed_forward_kp.py`. Bruker nøyaktig samme R64-prediksjonsregel og den tidligere frosne NOAA-vitnefilen. Den opprettet en immutable JSON-forpliktelse på hver maskin **før målevinduet er ferdig**, og overførte disse to eksakte individuelle forpliktelsene til GitHub PR #21 før senere observasjoner.

For vinduet `2026-11-02T18:00:00Z` til `2026-11-02T21:00:00Z` var siste tilgjengelige forrige Kp 1.67 (15:00). To forpliktelser:
- Greg `2026-11-02T18:49:54.166213Z`, fil `research/gaia/2026-11-02_R66_GREG_SEALED_KP_FORECAST.json`.
- Mac `2026-11-02T18:50:02.215545Z`, fil `research/gaia/2026-11-02_R66_MAC_SEALED_KP_FORECAST.json`.

**Begge predikerte:** AR1 = **1.80625778**, enkel persistens = **1.67**. AR1s lærte koeffisient fra tilgjengelig historikk var **0.629149151**. Datakilde-SHA og hver verdens forskjellig effektive mottakeridentitet ligger i hver JSON-fil. Forpliktelsen er lagret lokalt med `xb` (ingen overwrite) og i separate GitHub-commits **før vinduet avsluttes**.

Vurdering kan bare skje når `18:00`-posten for dette tre-timersintervallet er publisert *og* intervallet faktisk er avsluttet. `evaluate` krever fryst forpliktelsesfil og en **ny separat** råfil fra samme NOAA-produkt, verifiserer målt tidsmerke og skriver ny resultatfil med `xb`; den endrer aldri den opprinnelige prediksjonen. **Utfallet er ukjent på dette tidspunktet.** Ett datapunkt vil uansett ikke bevise forbedring av læring.

## Fysikk, bevissthet og arkitektur — OPEN

Det er ennå ingen kildeautorisert sann instrumentmåling som har lov til å endre Core-feltet. Kp-prediksjonsmodellen er et separat observatorium, **ikke** endogen læring i alle RustWorld-noder; dette er en faktisk manglende bro. Våre GTRCM-tolkninger skal ikke gjøre navnet, journalen, statistikken eller simulatoren til naturens iboende objekter. Den generative mikrohendelsesregelen, tilstrekkelig seleksjon blant fysikker, sterk Core/Skin OS-isolasjon, verifiserte noder og hele Gaia/RustWorld er fortsatt **ikke utledet**.

**Bevar pilene:** Sølves tidligere forskning er kildehistorie; R63–R66 er en egen Neo-videreføring. R64–R65 er ærlige, svakt positive og statistisk uavklarte eksperimentelle resultater; R66 er en åpen og forseglet framtidsprøve.
