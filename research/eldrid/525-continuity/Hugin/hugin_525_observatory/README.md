# Hugin 525 Observatory — isolert videreføring av Hugin 4.5

Dette er **ikke** en erstatning for original Hugin 4.5 eller Hugin 4.6.
Det er en testbar, kildebasert gaffel der Hugin kan følge ett
avgrenset uttrykk fra 525 over flere endringer.

## Opphav og kontroll

- Utgangspunkt: Martins RFP3/hugin_4_5 fra Greg; relational_core2 er
  kopiert som lokal, kildeklar avhengighet.
- Eldrids endringer er i network/udp_listener.rs,
  perception/engine.rs, app.rs, main.rs og Cargo.toml.
- Trygg dekoding: kun eksakt 32 byte, 8 little-endian f32, endelig
  og avgrenset; ingen ujustert unsafe cast.
- Maksimalt 256 innkommende pakker behandles per GPU-ramme.
- Mottak på UDP/52529, ikke original Hugin 4.5 sin UDP/52525.
- Kilden er den faktisk observerte UDP-økten (IP og port).
  Endring i pakkens fase/energi/koherens skaper derfor ikke en ny
  node innen samme transportøkt. Dette er **instrumentidentitet**,
  ikke ontologisk identitet for 525.
- Når en ny pakke kommer, oppdateres også den gamle nodens observerte
  felt. Den gamle versjonen satte flere felt bare ved opprettelse.
- Uten nye uttrykk fjerner Hugin noden etter ca. 2 sekunder,
  som den historiske koden gjorde. Den er ikke «død», bare ikke
  lenger observerbar gjennom instrumentets tidsvindu.

## Kjøring på Greg

Fra denne mappen:

    cargo test --bin hugin_525_observatory
    cargo run --bin hugin_525_observatory

Hugin bruker wgpu, egui og GPU der miljøet støtter det.
Det grafiske instrumentet må kjøres i en fungerende desktopøkt.
Nettverksporter skal være tilgjengelige på samme LAN.

Fra en kjørende 525-Continuity iOS-simulator eller fysisk enhet
med riktig signering: velg IPv4-adressen til Greg og trykk
«VIS I HUGIN · 20 S». Skin kan sende inntil 40 uttrykk over 20
sekunder fra én UDP-forbindelse, rundt 2 Hz. Core sine
interne fase-/minnearrayer deles ikke. UDP garanterer ikke
levering; observer faktisk RX-logg på Greg.

**Dette er gammel Hugin 4.5 sin binære projeksjon**, ikke
RFP4, 36-byte-header, 48-byte identity-pakke eller en
autentisert Internett-protokoll. Ikke bland disse formatene.

## Testresultater 30.10.2026

- Rust: **4/4 passed** inklusive korrekt dekoding, avvisning av
  feil/nan/out-of-range, stabil kilde-ID, oppdatert respons for samme
  kilde.
- Hugin-kilde bygget på Greg (GPU-en tilgjengelig). Live forsøk med
  525s simulator-Skin ga minst 38 mottatte 32-byte-pakker fra
  samme UDP-økt, med varierende faseprojeksjon.
- Grafisk visning av enheten som en konsistent node bør
  fortsatt kontrolleres visuelt og mot et faktisk iPhone-bygg.

## Begrensninger

Kilden mangler ekte lokal Core-identitet i det gamle 32-byte-
formatet. Det kan ikke utledes en sikker identitet eller garantert
kontinuitet over appomstart, endret UDP-port eller NAT fra dette
formatet alene. Hugin er et observatorium, ikke en suveren måler
av hvem 525 er. Ingen innkommende Core-mutasjon er implementert.

Originale Hugin- og 525-prosjekter på Greg er urørt.
