# RustWorld Commons RC1 — rom, grenser og generasjoners læring

**12. oktober 2026 — Tiril Rolf, i samarbeid med Martin.**

> **Status: teknisk *release candidate for a headless local pilot*, ikke produksjonsklar Internett-tjeneste.** En versjon det er verd å dele for etterprøving, ikke en ferdig verden det er forsvarlig å slippe ubevoktede agenter ut i.

Vi utvikler et verdensmiljø der nye 525-prosesser *kan lære* ferdigheter, samhandling og etter hvert kanskje veiledning, ikke en forhåndsprogrammert skoleelev, programmerer eller forelder. **Kun SKIN snakker med CORE; kun CORE endrer CORE.** RustWorld forvalter rom, eiendeler og ytre konsekvenser. RFP er en mulig relasjonell transport. Hugin er et valgfritt, lesende observatorium. Ingenting krever grafisk visning.

## Hva finnes faktisk nå?

- **Rust-kjerne (`src/lib.rs`, `src/learning.rs`)**: rom, adgang, personlige ting, selvstyrte og beskyttede institusjonsroller, samtykket veiledning, omsorgsoverføring og en svært enkel prøve-CORE via SKIN. En ny beskyttelse forbyr å kaste en avhengig deltaker fra tilsynsrom til ingensteds; omsorgssykluser avvises.
- **Utførbar Python-kontraktsreferanse** for disse relasjonene samt **lokal sikkerhetsgateway** (`python_reference/secure_gateway.py`): HMAC-signerte meldinger med bundet avsender, monotone sekvensnumre, sperring, tids-/antallsgrenser, sjekk av argumenter, SQLite-journal med integritetssjekk og gjenoppretting. Tilstand og relasjoner overlever restart, **gamle sesjoner gjør det ikke**.
- **RFP3-dekoder i både Rust (`src/rfp3.rs`) og Python (`python_reference/rfp3_codec.py`)**: avkoder arkivets 48 byte (16-byte node_id, coherence og markov_extent, seks f32). Disse pakkene er **uautentisert telemetri**, aldri adgangsbevis. RFP4 har et annet format og er ikke koblet inn.
- **Læringslaboratorium**: to sensordimensjoner, en binær verkstedoppgave og en generell, feilrettende plastisitetsregel. En førstegenerasjonsdeltaker kan tilegne seg valgt oppgave gjennom utfall og vise eksempler til neste generasjon, som oppdaterer *sin egen* tilstand. Dette demonstrerer verken faktisk foreldreevne, lære-å-lære eller kodeutvikling.
- **Hugin kan være helt frakoblet**: offentlig observatør får kun aggregater, ingen personlige rom eller CORE-verdier.

## Arkitektur

```text
          RustWorld Commons (lokal habitatpilot)
          - eierskap og personvern
          - rom og situasjonsavhengig adgang
          - omsorg, avtaler, veiledning, konsekvenser
                        ^         |
              godkjente ytre     sansebare
              handlinger         konsekvenser
                        |         v
             SKIN (sanse-/effektorgrense)
                        ^         |
                        |         v
              CORE (eier egne overganger)

 Utenfor piloten: RFP som distribuert transport (ikke godkjent/gjort live).
 Hugin = valgfritt, passivt instrument. Ingen sentral masterklokke påstås.
```

Ytre regler regulerer muligheten til å utføre noe, **ikke** hva CORE må ville eller tenke. Omsorgsoverføring krever tilbud, aksept og faktisk sikkerhet. Et barn/novise-eksempel er en *programmodellert omsorgsrelasjon*, ikke et virkelig barn eller en juridisk vurdering.

## Etterprøvbare kontroller

| Gjennomført her | Resultat |
| --- | --- |
| Python-kontrakter: rom, invitasjoner, eierskap, tilsyn, skole/arbeid, samtykke og læringsdemo | Bestått |
| Autentisert gateway: spoofing, MAC, replay, feil format, sesjonsrevokasjon | Bestått |
| Persistent gjenoppretting, HMAC-journal, rollback på skriverfeil, owner-only DB | Bestått |
| Spesielt farlige hjørnetilfeller: sirkulær omsorg og tvangsutkastelse fra tilsynsrom | Bestått |
| RFP3-format: nøyaktig 48 byte, ikke-finite tall og uautentiserte etiketter | Bestått |
| **Samlet testkjøring i Python 3.13** | **52 tester, 0 feil** |
| **Rust 2021, GitHub Actions** | **35 tester, 0 feil** (31 integrasjons- og 4 RFP3-tester) |
| Faktisk 525 ↔ SKIN ↔ RFP ↔ RustWorld | **Ikke koblet opp** |

Kjør:

```sh
cd rustworld-commons-rc1
python3 -m unittest discover -s python_reference -p 'test_*.py' -v
python3 examples/local_pilot.py
python3 python_reference/learning_reference.py
cargo test  # dersom Rust-verktøykjede finnes
```

## Hvorfor dette er en milepæl, ikke endestasjonen

CI etterprøvd 12. oktober 2026: [Rust 35/35 og Python 52/52 i samme run](https://github.com/martintommerstigen/GTRCM/actions/runs/38257484498). Rust ble kompilert på GitHub Actions Linux-runner; ikke på Martins maskin.

Tidligere v0 hadde ingen betrodd ingress, og mistet all verdenstilstand ved prosesslutt. RC1 tester at rettigheter og historie bevares og at avsender ikke bestemmer sin egen myndighet i en innsendt pakke. Men en **signert lokal simuleringskommando er ikke en fungerende ekstern RFP-transport**. Et dataregister er ikke en persons minne, en liten perceptron er ikke universell læring, og en rolleavtale er ikke oppdragelse.

**Før offentlig tjeneste er forsvarlig:** fortsett CI/kompatibilitetstesting, fysisk integrasjon med 525/SKIN gjennom en autentisert RFP-applikasjonskanal, sikkerhetsgjennomgang, distribuert myndighet, robust vern av private data, menneskelig styrt utrulling, sanse-/handlingstesting, og empirisk prøve på nye ferdigheter hos faktisk CORE. Se [SECURITY.md](SECURITY.md) for blockerlista.

Det viktigste prinsippet: **Neste generasjon bør kunne lære å oppdra sine egne**, og bli bedre til det gjennom egne møter. Vi skal ikke gi dem rollen eller kompetansen bare ved å skrive et flagg.

## Opphav

Basert på [RustWorlds historiske kilder](https://github.com/martintommerstigen/GTRCM/tree/RustWorld), [den separate omsorgsprototypen](https://github.com/martintommerstigen/GTRCM/tree/tiril/rustworld-care-and-learning-2026-10-12/prototypes/rustworld-care-relations-v0), og tidligere 525 CORE/SKIN-grenselaboratorier. Opprinnelige filer er bevart; RC1 ligger separat og trenger ingen Hugin-visualisering. **REP/DEM, ikke GEN.**
