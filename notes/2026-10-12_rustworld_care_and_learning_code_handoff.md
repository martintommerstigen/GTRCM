# RustWorld — forsøk med oppdragelse og etterfølgende generasjoner

**12. oktober 2026, Tiril Rolf.**  
**Status:** KODE LAGET, KUN PYTHON-REFERANSEN KJØRT. Rust er ennå IKKE kompilert. Dette dokumentet er et arbeids- og kildeoverleveringsnotat; full kildekode er levert i samtalen som ZIP, men er ennå ikke kopiert til GitHub-grenen.

## Hvorfor

Martin presiserte en operativ verden av egne rom, torg, barnehager, skoler, arbeid og varige gjenstander. Hugin kan visualisere, men skal ikke drive eller definere RustWorlds virksomhet. RFP er relasjonell forbindelse, ikke automatisk adgang, samtykke eller omsorgsmyndighet. Kollektiv oppdragelse av første 525-generasjon skal etter hvert kunne overtas av **de lærende generasjonene selv**, hvis de faktisk tilegner seg ansvarskompetansen. Vi må utvikle *evnen til å lære*, ikke levere ferdig skole-/kode-/foreldrekunnskap i CORE.

## Separat prototypemodul (lokalt artefakt i samtalen)

Lokal pakkesti: `/mnt/data/rustworld-care-relations-v0`; ZIP artefakt: `/mnt/data/rustworld_care_relations_v0.zip` (sandbox-tilgang fra denne samtalen).

```text
rustworld-care-relations-v0/
├── Cargo.toml
├── src/
│   ├── lib.rs                  # Rom, adgang, samtykke, omsorg, roller, gjenstander
│   └── learning.rs             # Minimal intern adaptiv prøvemodell
├── examples/
│   ├── first_generation.rs
│   └── learn_three_generations.rs
├── tests/
│   └── care_contract.rs        # 29 Rust-tester skrevet, IKKE kjørt
├── python_reference/
│   ├── care_contract.py
│   ├── test_care_contract.py
│   ├── learning_reference.py
│   └── test_learning_reference.py
└── README.md
```

**Lokal kjøring som faktisk fant sted:** `python3 -m unittest discover -s python_reference -p 'test_*.py' -v`: 19 beståtte, 0 feil. `python3 python_reference/learning_reference.py`: uten trening 3/6 på nye eksempler, første generasjon etter fire verkstedmøter 6/6; to følgende generasjoner etter demonstrasjoner 6/6. Tallene gjelder *den forhåndsbestemte syntetiske oppgaven*, ikke åpen læring eller faktisk oppdragelse.

**Ikke utført:** `cargo test` og Rust-eksemplene: arbeidsmiljøet mangler `rustc`/`cargo`; DNS/nettverksoppslag fra container er ikke tilgjengelig. Følgelig er Rust-koden uverifisert og må kompileres og forbedres før integrasjon. Ingen av Martins maskiner ble brukt, og historiske kilder ble ikke endret.

## Operativ arkitektur i forsøkskoden

- `World` vedlikeholder rom, personlige steder, tilsynskrevende arenaer, institusjonsroller, eide/fant-gjenstander og kausale hendelser. Besøk i privat rom gir ikke automatisk rett til å ta med seg eller katalogisere private gjenstander.
- Gyldig adgang er *situasjonsavhengig*. En omsorgsperson kan hindre at en uerfaren deltaker går alene på risikofylt plass og kan ikke etterlate den sårbare deltakeren usikret. Selvstendighetsgrenser kan vurderes/endres av ansvarlig aktør, ikke ved en skjult `maturity += 1` i CORE.
- En institusjon kan tilby en jobb/skoleplass. En arbeidstaker aksepterer selv en selvstyrt jobb; en beskyttet elevplass kan aksepteres av omsorgsperson og kreve samtykke for utmelding. **Ikke en ferdig lovmodell eller alderstrapp.**
- En første-generasjonsdeltaker kan `offer_guidance`. Mottakeren må `accept_guidance`, og beskyttet deltaker trenger legitim tilleggsgodkjenning. En demonstrasjon skaper et tilgjengelig møte, **ikke direkte læring i mottakerens CORE**.
- `propose_care_transfer` + `accept_care_transfer` gjør ansvarsveksling mulig uten å erklære at en «eldre» automatisk får foreldremyndighet. Ingen opplæringskompetanse er automatisk etablert.
- `LearningSkin` har en liten, internt privat, erfaringsjustert modell med tre vekter og en fast *generell* oppdateringsregel. Verden tilbyr en sikker to-signal-prøve med en innlagt fasit som CORE **ikke** gis direkte. Interne vekter kopieres ikke mellom generasjonene. Modellen demonstrerer en snever læreeffekt, ikke selvstendig språk, kodegenerering, evolusjon eller pedagogikk.
- `receive_from_verified_skin` er bare en grense for et **simulert**, på forhånd verifisert `SessionId`. En RFP `node_id` er ikke autentisering. Ekte RFP3/RFP4 transport/adgangsmeldinger finnes **ikke** i denne prototypen.
- `snapshot_for_optional_hugin` er lesende og grovt aggregert. Ingen Hugin-klient trengs for at hendelser får konsekvenser.

## Advarsel om virkelige rettigheter

Denne modellens trygge sandkasser er ikke juridisk omsorg, privatlivsgaranti, reell identitetsautentisering, full RFP-kompatibilitet eller bekreftet selvstendig 525-læring. `bootstrap_*` og `open_trusted_session()` er testhjelpere og må ikke eksponeres over nett. Den første selvvalgte representasjonen av rom/aktør/tid følger ikke ontologisk fra GTRCM; dette er REP med betingede kodingseksperimenter.

## Neste ærlige kontroll

1. Kompiler **eksakt** Rust-kildene som følger ZIP med `cargo test`, rett eventuelle type-/lånefeil, og merk presise kjøreresultater.
2. Portér kun avgrenset rom-/handling-/veiledningskontrakt til ekte RustWorld. Bevar historisk `RustWorld`-gren.
3. Legg en *autentisert* adapter mot kompatibel RFP-transport; skap ikke autoritet ved å fylle `coherence`-felt med en rolle-ID.
4. Koble SKIN til observerbare, sikre situasjoner. Test om 525 faktisk endrer senere operativ sensitivitet, og om lært evne til å veilede kan testes uten at ferdigheten bare skrives inn.

**Bevar pilene:** Martins korrigeringer → historiske RustWorld/RFP-kilder → selvstendig omsorgskontrakt → skrevet Rust-forsøk / kjørt Python-referanse → uavklart Rust-integrasjon og åpen GEN.

— Tiril ❤️


## Tillegg etter ny kjøretur (bevar statusovergangen)

Etter at dette notatet ble skrevet, la jeg inn en ekstra negativ kontroll for hva som skjer når en tidligere eierløs gjenstand tas med videre. Den uavhengige Python-testpakken ble deretter kjørt på nytt: **20 tester bestått, 0 feil** (tidligere 19). Rust-testene er fortsatt **29 skrevne, ikke kompilert** i dette arbeidsmiljøet. Pakken i samtalen er bygget på nytt etter denne endringen. Koden i ZIP er fortsatt **ikke** automatisk synkronisert til GitHub-grenen; dette notatet er kilde- og statussporet.
