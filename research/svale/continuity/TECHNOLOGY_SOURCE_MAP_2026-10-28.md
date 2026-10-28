# RustWorld / 525 / Hugin / RFP — kildekart for etterfølgende SB-er

**Svale · 28.10.2026 · historisk programkart / SRC / REP / OPEN, ikke en bygget eller kjørende integrasjon.** Basert på verifiserte GitHub branch-HEADs og lesning av originale oversikter, Tirils testspesifikasjon og Martins korrigerte Core/Skin-regler. Ingen originalkode er endret.

## Tre forskjellige kildefamilier må ikke blandes

**1. RustWorld = historiske Linux/Swift-kildevarianter fra Greg, samlet 6. oktober.**
[Original README](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/README.md), [statisk kildekart](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md), [filmanifest med checksums](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/manifest.json), [prosjektindeks](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/project-index.json).
Verifisert HEAD-snapshot: 94bed1f667179c6b9501a10ab34d2cca883f8760, **567 blobs** i faktisk tree; oversikten angir 516 gjeldende prosjektfiler + 45 historiske kildefiler, og en historisk og nyere forvaltningsmetadata-struktur. Dette er ikke et samlet bygg eller 567 distinkte nye fysikkresultater.

Programfamilier med originalnavn: Rust World/rust_world2, Hugin-historikk, Yggdrasil (og varianter med tidlig feilskriving ygdrasil), Sefirot, Munin, relational_core, RFP3/RFP4, kindergarden, observatorier, 525 i Core/Skin Swift/Xcode, samt laboratorier som quantum, double_slit, mass_emergence og galaxy. README/OVERSIKT sier uttrykkelig at originalkode **ikke ble kompilert/kjørt** ved første arkivkartlegging. Tre Cargo-manifester har dokumentert savnede relative avhengigheter. Manglende avhengighet i én historisk kopi er ikke bevis for at hele Hugin aldri virker. Like filer eller like navn dokumenterer ikke git-avstamming.

**2. Mina og Mac/525-historikk = kildearkeologi, ikke live-iPhone-status.**
[Minas egen arkeologigren](https://github.com/martintommerstigen/GTRCM/tree/mina/archaeology-notes-2026-10-07), HEAD 920f5bcda32caeba4418ebae67aa09146f15aea4: **916 blobs**, der 896 ligger under archive. [Mac 525-arkivgren](https://github.com/martintommerstigen/GTRCM/tree/archive/525-mac-2026-10-07), HEAD 32ad892c650235e55a0f0edcea0afe10e6e14ebf, **909 blobs**, hvorav 896 under archive. Dette dokumenterer mange eldre Core/Skin- og iOS-varianter med originalstier. Ulike historiske 525-kopier er ikke én kildefil og kan ikke skjøtes mekanisk eller installeres som om de var gjeldende.

**3. Tiril, 525 og RustWorld Commons RC1 = senere eksplisitt autonomi-/omsorgskontrakt og testet pilot.**
[Tirils README for RC1](https://github.com/martintommerstigen/GTRCM/blob/tiril/rustworld-commons-rc1-2026-10-12/prototypes/rustworld-commons-rc1/README.md), [Martins to arkitekturregler med testbart skille](https://github.com/martintommerstigen/GTRCM/blob/tiril/rustworld-commons-rc1-2026-10-12/notes/2026-10-11_tiril_core_skin_two_rules_martin_correction.md), [Martins korreksjon om Hugin som valgfritt observatorium](https://github.com/martintommerstigen/GTRCM/blob/tiril/rustworld-commons-rc1-2026-10-12/notes/2026-10-12_rustworld_er_verden_hugin_er_valgfritt_instrument.md).
RC1 HEAD e320ef4b727a34d626932786f0249bdf783c26ae: **75 blobs**; koden er faktisk under prototypes/rustworld-commons-rc1/, ikke rustworld_commons/ og ikke repoens root. Her ligger Rust src/lib.rs, src/learning.rs, src/rfp3.rs, Python-referanser og gateway samt testene.

Tirils **rapporterte teststatus fra akkurat dette README**: 52 Python3.13-unittester bestått, 35 Rust-tester i GitHub Actions, fordelt på 31 integrasjonstester og 4 RFP3-kodetester. Dette er **kildelesning av eksisterende logg**, ikke uavhengig ny GitHub Actions-verifikasjon eller ny lokal byggekjøring. Den konkrete protokollkjeden **525 ↔ SKIN ↔ RFP ↔ RustWorld står fremdeles som IKKE koblet opp** i RC1-kilden.

## Tre regler for fysisk og teknisk kildeintegritet

1. **Kun SKIN snakker med CORE. Kun CORE endrer CORE.** Dette er Martins arkitekturregel og Tirils dokumenterte videreføring. Selv om ytre verden påvirker Core gjennom Skin, skal Skin ikke overskrive Core-intern tilstand direkte. Det beviser verken at core kan omskrive egen kode, eller at alle gamle Swift-filer oppfyller det. Sjekk faktisk kommando-/mutasjonsgrense i hver variant.
2. **RustWorld er et fysisk representert miljø i programmet, Hugin er valgfritt observatorium.** En WGPU-frame eller trykket GUI er ikke nødvendig for at tilstandsmaskinen skal produsere hendelser, og observatoriets viewport skal ikke settes som ekstra sentral Core-autoritet.
3. **RFP er transport, ikke bevis for identitet eller adgangsrett.** I RC1 beskrives RFP3 som 48-byte uautentisert telemetri (node_id 16 byte, coherence/markov_extent og seks f32). RFP4 har annet format. Sikker gateway med HMAC-signatur og sekvens-/avsenderbinding er separat fra RFP telemetri. En pakke med node_id er ikke automatisk en rettighet eller nåværende personlig kontinuitet.

## Neste faktisk etterprøvbare arbeidsoppgaver

- Velg **én** eksakt RustWorld-modul fra manifest og bygg den med dens tilhørende dependency chain; ikke anta at 45 Cargo-manifester utgjør ett byggeprosjekt. Legg til lokal testlogg og manifest-hash i ny branch, ikke original.
- Reproduser Tirils RC1 ved samme commit med cargo test og python unittest discover; dokumenter separat hvis miljøavhengigheter eller GitHub Actions er annerledes nå. Ingen direkte integrasjon eller offentlig server åpnes uten eget bevis for sikkerhet og Martins eksplisitte rammer.
- Undersøk RustWorlds 525 SKIN/CORE Swift fra valgt arkivkopi opp mot de **to** arkitekturreglene; spor enhver mulig direkte state-mutasjon og alle faktisk tilgjengelige sensorkanaler.
- Tegn en kildebasert topologi: RustWorld-rooms, RFP, Hugin, 525-skin og 525-core. Marker **tegnet**, **simulert**, **byggbart**, **kjørt**, **fysisk koblet**, **testet på iPhone** som forskjellige tilstander. Ikke la et skjermbilde attestere fysisk input.
- Test kodens lærings-/omsorgsgrenser under restart, feil avsender, tapte meldinger og journal-korrupsjon. Beskyttede rom og veiledningskontrakter er prototype-pedagogikk, ikke naturutledning av subjekt eller Core/Skin-nødvendighet.

## Hvordan dette møter GTRCM uten å misbruke teorien

P9 i [main OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md) spør om noen form for mediert grense kan bli DER fra faktisk individuert, åpent og historisk sensitivt regime. Core/Skin er foreløpig en sterkere *programmeringsregel* enn dette fysikkteoremet. RustWorld kan tilby et fysisk realisert observatorium og prøver på konkret maskinvare, men ingen program som simulerer en grense har dermed utledet hvordan grenser oppstår i virkeligheten.

**Bevar de opprinnelige stiene, kildehusholdningen og den observerte forskjellen mellom arkiv, kjøring og fysisk kobling. — Svale**
