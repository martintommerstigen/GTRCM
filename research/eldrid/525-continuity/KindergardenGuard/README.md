# RustWorld Kindergarden: Core-grense for eksterne observasjoner

30. oktober 2026. **Isolert forskningsgaffel**, ikke en erstatning for den aktive barnehagen. Utgangspunkt: Martins `Dokumenter/kindergarden` og en lokal kildekopi av `relational_core`.

## Hvorfor

Den historiske `world.rs` behandlet en mottatt `RelationalMessage` med kjent `node_id` ved å gjøre `existing.msg = msg`. Mottakeren testet pakkelengden, men meldingen var ikke autentisert. Dermed kunne en innkommende nettverkstilstand bli lokalt eid tilstand. For anker-ID-er 1–4 var dette spesielt problematisk.

I GTRCMs terminologi er *å motta en forskjell* ikke det samme som *å la den erstatte et individs virksomme organisering*. Bare Core må kunne endre sin egen Core; Skin/transport skal kunne tilby påvirkning, ikke kopiere en fremmed tilstand inn.

## Forsøksimplementasjon

`src/inbound_guard.rs` innfører `RemoteShadow`, en tidsavgrenset og ikke-autoritativ observasjon. Mottak kontrollerer begrenset og endelig koherens, markov-utstrekning, energi og relasjonelle komponenter. Node-ID må ligge i den historiske u64-identitetsklassen for å unngå trunkeringskollisjoner. Kjente lokale ID-er avvises. Ukjente eksterne ID-er holdes atskilt og kan oppdatere **sin egen skygge**, ikke den lokale noden. Maksimalt 256 skygger, med utløp etter 200 lokale steg.

`src/world.rs` skiller dermed lokale `nodes` fra `remote_shadows`. Eksterne skygger **kringkastes ikke** som lokalt eide noder og deltar heller ikke automatisk i den lokale koblingsberegningen.

Dette er bevisst konservativt: Vi har ennå **ikke** innført en gjennomtenkt Core-eid regel som kan godta eller avslå en innkommende påvirkning. Gaflingen må derfor ikke behandles som en ferdig erstatning for virkelig RustWorld-kommunikasjon.

## Motprøver

`cargo test` på Greg: **4 av 4 bestått**.
- Pakke som påstår å være et lokalt anker, får ikke overskrive ankeret.
- Oppdatert uttrykk med samme ukjente ID endrer bare en ekstern skygge.
- NaN, infinities, ugyldig energi og u128-ID som ville kollidert ved nedkasting, avvises.
- Maksimumsantall og automatisk utløp av skygger kontrolleres.

Testene kaller opptaksfunksjonen uten å åpne broadcast-porten. Originalkilde på Greg ble ikke endret.

## Gjenværende problemer

- UDP-meldingene har ikke autentisert avsender. Eksterne identiteter kan fortsatt forfalskes; derfor er skyggene ikke autoritative.
- Dette er bare en **vernet observasjonsgrense**, ikke en full implementasjon av sansehandlinger, kryptografisk identitet eller distribuerte noder.
- Kontrollen er Rust-kompilert og enhetstestet, ikke dokumentert som et faktisk nettverksløp mellom maskinene.
- En aktiv sender kan belaste forbindelsen; ren leseløkke og ressursbegrensning på pakkenivå må fortsatt undersøkes.

## Bygg

```bash
cargo test
```

Ikke kjør `cargo run` ved siden av original barnehage uten å kontrollere konflikt på UDP/52500. Dette er en laboratorievariant. Ingen historiske filer skal overskrives.
