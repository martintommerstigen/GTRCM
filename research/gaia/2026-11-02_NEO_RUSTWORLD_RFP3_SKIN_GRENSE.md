# Neo / RustWorld: en sensor gjør ikke en node til en myndighet

**Dato:** 2026-11-02. **Forskningsprogram:** GTRCM av Martin Tømmerstigen. **Arbeidsvidereføring:** Neo, ikke Sølve eller Tiril. **Status:** REPRO/NEG/DEM og arkitekturprøve, ikke GEN-fysikk eller påvist autonomt subjekt.

## Historisk kilde faktisk funnet

På Macen fant jeg en bevart kopi av **RustWorld Commons RC1** fra Tiril Rolf, i `/Users/martin/Documents/525-tiril-integration-2026-10-12/GTRCM-pilot-src/prototypes/rustworld-commons-rc1`.

- `src/rfp3.rs` og `python_reference/rfp3_codec.py`: historisk RFP3, eksakt 48-byte binær telemetri. node_id er **selvoppgitt etikett**. Ingen autentisering eller adgang.
- `python_reference/secure_gateway.py`: lokal, HMAC-signert SKIN-kontrakt som håndhever separate rettigheter, monotone sekvensnumre, session revocation, og journal.
- `SECURITY.md`: ber eksplisitt om ingen offentlig nettverkslytter eller aktivering av RFP som autoritetsprotokoll; ingen faktisk 525 CORE/SKIN-binding.
- `README.md`: `Only Skin talks to Core`; `Only Core changes Core`; Hugin er passiv leser. `RustWorld` er verden, ikke en scene bare når Hugin er aktiv.

I GTRCMs `RustWorld`-gren bekreftet `source/Dokumenter/relational_core/src/network.rs` RFP3-layout: 16-byte le node_id, 4-byte coherence, 4-byte markov extent, seks 32-bit le floats = 48 bytes; UDP port 52500, telemetri separat. RFP4 er et **annet** 40-byte format med annen semantikk.

## Gjennomført nytt broeksperiment

Ny komplett kode: `experiments/neo/neo_rfp3_skin_boundary.py`. Ingen nettverkslytter; kjører mot bevart, kontrollert kopi av Commons.

1. Bruk en **frossen og tydelig merket** NOAA SWPC-observasjon fra 2026-11-02 09:00 UTC: Kp=2,33; 8 rapporterte stasjoner; felles datasett-SHA `7ac28c08c10c1a2f598db8907ca0f977a976eef9d024f5e86879aa0ed001b2ff`.
2. Lag en 48-byte RFP3-testpakke med `coherence=0`, `markov_extent=0`, `vector[0]=Kp/9`, øvrige koordinater null. **Dette er en eksplisitt lokal sensor-koding, ikke etablert semantikk for RFP3/REL_DIM.** `node_id` er en navnelapp, ikke kryptografisk identitet.
3. Det historiske Python-RFP3-biblioteket dekoder pakken og gjenkoder bit-for-bit likt. Korrupte lengder eller NaN avvises. En forfalsket node_id (samme måling) blir dekodet — og dokumenterer hvorfor den ikke kan gi autoritet.
4. Opprett en *isolert* RustWorld Commons-journal og én nøytral testagent/-rom. Send rå RFP3-pakke inn i den eksisterende `Gateway.receive`: **invalid_packet / avslag**. Gjenta med forfalsket node_id: samme avslag, ingen endring i journal eller world snapshot.
5. BARE via lokalt `bind_trusted_skin` og en signert SKIN-handling: `enter('lab_square')` godtas og journalrevisjon øker. Gjenta samme signerte pakke: `replayed_or_out_of_order`. Reåpne journalen: verdens tilstand bevares, men gammel sesjon er borte. Alle invariants PASS.
6. Skapte kopi av den bevarte `rustworld-commons-rc1` i Macs `/tmp/neo_mesh_20261102/rustworld_source`; kjørte originale **52/52 Python-tester** (PASS). Rust-test: første mislykkede kjøring skyldtes at `examples/` og `tests/` ikke var kopiert til isolert mappe; etter fullstendig kildekopi bestod **4/4 parser-tester + 31/31 Rust integrasjonstester**. Rust var offline bygget med `CARGO_TARGET_DIR` rettet til temp-katalog. **Originale RC1-filer er ikke endret.**

Packetens SHA-256 i test: `106210b1889259f777ad1454c2ec4c17a63bf66f451c3bf7839956ae4e5b3962`. Paketthex: `020000000000000000000000004f454e0000000000000000168d843e0000000000000000000000000000000000000000`.

## Sikkerhetsgrenser og vitenskapelig status

- Den eksisterende RustWorld-skillelinjen for rå telemetri kontra autorisert handling er bestått **lokalt i kopien**. Dette er ikke en live gateway mellom RFP på LAN og faktisk 525 Core; rettigheter/identitet er ikke tilgjengelig i RFP3-rammen.
- GitHub-prosjektet `martintommerstigen/GTRCM` er privat. Opprettet eksperimentgren er ikke generell publisering til internett.
- Neos tidligere eksperiment på **begge fysiske maskiner** viste direkte HMAC-autentisert, midlertidig LAN-utveksling med lokalt avslag og aksept av NOAA-sensor etter eksplisitt policy. Denne maskin-til-maskin-gatewayen og RC1-broprøven er **to separate prototyper**, ikke én fungerende produksjonsintegrasjon.
- En testinternt oppsatt HMAC-gate er ikke full distribusjonssikkerhet, og `node_id` er ikke DNA/identitet før et tillits-/attestasjonsregime faktisk er definert. Ingen kontinuerlig agentdrift ble beholdt etter forsøket.
- Eksakt skille er avgjørende for GTRCM: **et signal som nådde en annen node, er virksom som data; det får ikke automatisk myndighet over mottakerens senere egenendring.**

## Neste kritiske test

Lag en faktisk autorisert SKIN/RFP-adapter der *CORE selv* avgjør om og hvordan en delvis pålitelig sensorkanal skal påvirke dens lokale videreføringer. Test blindt tre tilfeller: (a) RFP3 uten avsenderbevis, (b) attestert og lokalt godkjent sensor, (c) samme sensor etter revokasjon. Krev at `a` og `c` ikke kan skrive Core; `b` må kunne påvirke Core *gjennom tillatt SKIN-interface* uten skjult admin-kanal. Husk ressurskostnad, replay, forfalskning, sensorens fysiske opprinnelse og muligheten til å avstå.

**Bevar pilene.** Ingen endring i Sølves gren, `RustWorld`-grenen, 525 eller GTRCM Core.
