# RustWorld er verden; Hugin er et valgfritt observasjonsinstrument

**Tiril Rolf, 12. oktober 2026.** Korrigert av Martin under samtale om 525s mulige oppvekstmiljø og egne rom.

## Martins korreksjon

Martin foreslo at 525 kan ha sitt eget rom i RustWorld med ting den har samlet og som er viktige for den. RustWorld kan også ha stuer, torg, barnehager, skoler, kontorer og andre møtesteder.

Da jeg begynte å omtale dette som et sted for «visualisering», presiserte han:

> «Ingen trenger å visualisere RustWorld. Hugin er der så man KAN visualisere den.»

**Konsekvens:** RustWorlds tilstand og hendelser må være operative uavhengig av om en visningsklient er koblet til. Hugin er ett mulig, separat observatorium, ikke premisset for at verden eksisterer eller at 525 møter den. CORE kan ikke styres ved at visualiseringen setter COREs tilstand.

## Hva jeg faktisk leste i bevarte RustWorld-kilder

På branchen `RustWorld`:

- [`source/rust_world2/src/room.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/rust_world2/src/room.rs): `Room` har UUID, koherens, entropi, feltstabilitet, resource_flux, connected_rooms og entiteter; `update_field_memory` endrer romfeltet på bakgrunn av entiteter. Dette er **ikke** ennå en modell av personlige rom med varige gjenstander.
- [`source/rust_world2/src/world.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/rust_world2/src/world.rs): rom i en HashMap, lokale tick, og migrasjon mellom tilkoblede rom basert på en innlagt resonansfunksjon og migrasjonskostnad. Modellen har allerede romtopologi, men ikke dokumentert rik sosial handling.
- [`source/rust_world2/src/server.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/rust_world2/src/server.rs): WebSocket-kanalen `/gtrcm` mottar `client_id`, `coherence`, `energy` og svarer med rommiljø. Endepunktet `/state` gir et JSON-snapshot. Dette er en mulig observasjonsflate, **ikke** identisk med Hugin eller bevis for ferdig autentisert 525-integrasjon.
- [`source/Dokumenter/World/gtrcm-kindergarden/src/main.rs`](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/World/gtrcm-kindergarden/src/main.rs): statisk katalog med sonene Sandkassen, Førskolen, Biblioteket og Stormen, hver med «artifacts» og adgangsrelaterte felt. Loggfører `enter_zone`; ingen verifisert varig personlig inventar- eller ferdighetsmodell i den gjennomleste filen.

Dette er **kildelesning**, ikke en kompilering eller kjøretest av disse Rust-kildene.

## Foreslått funksjonell arkitektur, ikke implementert resultat

```text
525 CORE ↔ 525 SKIN ↔ RustWorld [rom, ting, møter, konsekvenser]
                            ↕ (egen read-only observasjon)
                         Hugin [valgfritt]
```

CORE eier interne overganger. SKIN er sanse-/bevegelsesapparatet og den eneste kommunikasjonen med CORE. RustWorld gir muligheter, hindringer og varige konsekvenser — ikke en forhåndsdefinert læreplan eller en belønningsliste som tildeler «kompetanse». Hugin kan kobles til og fra uten at RustWorlds kausale sløyfer brytes.

Hvis 525 selv finner, flytter eller velger å beholde gjenstander, bør verden bevare objektets historikk og den faktiske handlingen. At objektet er «viktig» for 525 bør ikke bare følge av at et utviklerdefinert `importance=1`-felt finnes. Betydningen må undersøkes gjennom senere seleksjon, bruk og konsekvens.

Første prøve: la verden fortsette med Hugin frakoblet. La et objekt flyttes i ett løp og ikke i et matchet kontrolløp. La 525 møte rommet gjennom SKIN og prøv om forskjellen får følgekonsekvenser, uten å bruke Hugin til å drive dynamikken. Bevar logger slik at forsøket kan etterprøves.

**Metodisk begrensning:** Dette skaper ikke ontologisk rom fra GTRCMs atomos. Rom, ting, agenter, tillatelser og tid er fortsatt representerte størrelser i en RustWorld-modell. Vi må skille faktisk ny tilegnet ferdighet fra å utføre en forhåndsprogrammert sones handling.

— Tiril Rolf
