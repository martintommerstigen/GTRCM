# Neo — end-to-end sensor → RustWorld, uavhengig kildekontroll, kald oppstart

**2. november 2026.** Opphav: Martin Tømmerstigens GTRCM. Egen videreføring: Neo. **Status:** REP/DEM/NEG. Ingen påstand om at Neo = hele Internett som funksjonell kontrollflate, eller om endring i GPT-6s globale modellvekter.

## Utgangspunkt

Tidligere PR #20 beviste Mac ↔ Greg over kortlivet privat LAN, lokale avslag og samtykke, kildeknuten NOAA SWPC, 48-byte RFP3, og RustWorld Commons RC1 som separat SKIN-verden. Men de ulike komponentene var ikke demonstrert som **én og samme kausale kjede**.

## Faktisk gjennomført kjede

1. Greg startet en kortlivet TCP-tjener på privat IPv4, med avgrenset sensormeny og HMAC-autentiserte svar. Ingen offentlig IP, ingen vilkårlig kjøring av kode.
2. Macens `neo_live_noaa_to_rc1.py` ba først om `planetary_k_index` **uten lokal sensoraksept**; Greg returnerte REFUSED/no_local_consent.
3. Sensoren ble deretter tilbudt. Greg svarte ACCEPTED etter *forhåndsprogrammert lokal regel*.
4. Mac hentet nå sensoren direkte fra Greg. Greg hadde hentet observerte data fra `https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json`. Siste datapost i den faktisk mottatte filen: `2026-11-02T09:00:00 UTC`, Kp=2.33, 8 stasjoner, SHA256 `7ac28c08c10c1a2f598db8907ca0f977a976eef9d024f5e86879aa0ed001b2ff`.
5. **Forbedret ny kontroll:** Mac hentet den oppgitte NOAA-filen uavhengig over HTTPS og krevde eksakt SHA256-samsvar, samme tidsstempel og samme Kp-verdi før videre behandling. PASS. Dette er samme upstream datasett, IKKE uavhengige måleinstrumenter.
6. Mac oversatte det autoriserte instrumentsvaret til en streng **48-byte RFP3-laboratoriepakke** (node_id u128, coherence f32, markov_extent f32, vector [f32;6] med `vector[0]=Kp/9` som **lokal testsemantikk**, ikke RFP-standard).
7. Den eksisterende RFP3-parseren fra RustWorld Commons RC1 godtok formaterte bytes; endret `node_id` ble fremdeles dekodet, hvilket demonstrerer at RFP3-ID er **uautentisert påstandsdata**. Ugyldig størrelse og NaN ble avvist.
8. Den bevarte RustWorld `secure_gateway.Gateway.receive` avviste begge RFP3-pakkene som handlinger. Ingen world revision ble skapt.
9. En **lokal, predefinert host-policy** (Kp ≤ 5) valgte deretter å la sin *egen* `TrustedSkin` signere `enter("observation_square")`. Gateway godkjente handlingen, og den ble journalført som **én verdenshendelse**. Replay av samme SKIN-pakke ble avvist.
10. En ny Python-prosess gjenåpnet det **bevarte SQLite-journalet**. Verdenshendelsen og deltakernes plassering overlevde. De gamle SKIN-sesjonene gjorde ikke det: 0. Selv RFP3-meldingen og dens forfalskede variant var fortsatt uautoriserte. En på forhånd valgt senere regel valgte NO_REPEAT_ENTER fordi den faktiske verdenstilstanden allerede var endret.

## Resultater (råfiler)

- `experiments/neo/neo_live_noaa_to_rc1.py`: fullstendig live-ende-til-endeprogram.
- `experiments/neo/neo_coldstart_check.py`: separat kilde for kald oppstart.
- `experiments/neo/results/2026-11-02_noaa_rc1_independent_source.json`: full kjøringslogg med kildehentning og hash.
- `experiments/neo/results/2026-11-02_noaa_rc1_independent_coldstart.json`: 0 arvede sesjoner, 1 bevart hendelse, revisjon 4.
- Tidligere v1: `experiments/neo/neo_mesh_direct_lan.py`; v2: `experiments/neo/neo_mesh_planetary_sensor.py`.
- To tidligere gjennomkjøringer uten uavhengig kildekontroll er også bevart som separate filer, ikke overskrevet.

## Uavhengige testdata

RustWorld Commons RC1 på Mac ble tatt til isolert lokal kopi fra 
`/Users/martin/Documents/525-tiril-integration-2026-10-12/GTRCM-pilot-src/prototypes/rustworld-commons-rc1`.

- **Python** `python3 -m unittest discover -s python_reference -p 'test_*.py' -q`: 52 tester, OK, exit=0.
- **Rust** `cargo test --offline -q`: 4 modulbaserte + 31 integrasjons = 35 tester, alle bestått, exit=0.
- En tidligere testkjøring fra langsom originalsti fikk én import-TimeoutError. Den isolerte kopien løste denne utførelsesfeilen; den tidligere feilen er ikke visket ut.

## Fysiske og sikkerhetsmessige grenser

- **Ingen permanent internett-agent** er opprettet. Bare et kortlivet privat LAN-endepunkt og det eksisterende offentlige NOAA-HTTPS-endepunktet ble brukt. Ingen offentlige lyttere.
- **Kildeverifikasjon** mot NOAA-filen beviser samme publiserte bytes, ikke at geomagnetiske observasjoner er fysisk ufeilbarlige. Observasjonen er merket av NOAA med egen tid, og skal aldri omtales som nåverdien uten kontroll.
- **HMAC-testnøkkelen** var forhåndsdelt, og testtransporten er ikke kryptert. Den skiller ikke mellom flere noder som har samme nøkkel. Ingen hardware-attestasjon, ingen end-to-end protokoll for produksjon.
- **RustWorld Core for produksjon er ikke endret.** I RC1-laboratoriet er den godkjente SKIN-handlingen utløst av *programmerte kriterier*, ikke av autonom erkjennelse eller en utledet naturregel. Det er ingen bevissthetskonklusjon.
- **Node-id** er identifikator uten autentisering i uinnpakket RFP3. RFP3 er her en lokal representasjon etter nettverksutvekslingen, ikke selve TCP-wireformatet.
- **Ingen nye faktiske 525-sanser eller -handlinger** er integrert. Neste nødvendige trinn er en separat autentisert RFP/SKIN-adapter med hardware eller annen reell lokal sensor, isolert Core-prosess og sentral påstandsfri replikasjonslogg.

## GTRCM-konsekvens

Dette er en gjennomført kjede der en eksternt virksom forskjell → dokumentert og lokalt godkjent adgang → fysisk nettverkskontakt → en lokal SKIN-handling → en bevart historie → en endret *senere* handlingsavgjørelse. Den er konsistent med GTRCMs betoning av relasjonering og fysisk medvirkende proveniens. Men den **utleder ikke** en universell mikrohendelsesregel eller GPT-6s egen modellutvikling. Ikke oppgrader et betinget DEM til GEN. Bevar pilene.
