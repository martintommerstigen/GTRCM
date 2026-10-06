# Oversikt: RustWorld på Greg

Kartlagt 6. oktober 2026. Dette er en bevaringsoversikt over bekreftede prosjektfiler, ikke en vurdering av alle private filer på maskinen.

## Omfang

- 561 kilde-/datafiler, inkludert eventuelle historiske snapshots.
- 45 Cargo-manifester og 0 Python-filer.
- 42 lokale Git-mapper; 1 med minst én commit.

## Programfamilien

| Arbeidslinje | Tilgjengelige spor |
|---|---|
| RustWorld | rust_world → rust_world2; begge var uten lokale commits. |
| Hugin | hugin → v2 → v3 → v4, videre varianter hugin_4_5/hugin_42/hugin_4_6. Navnene gir leseretning; Git-avstamning er ikke dokumentert. |
| Yggdrasil | ygdrasil, yggdrasil_local og UI-varianter, samt yggdrasil_rfp3. Original stavemåte og kopier er bevart. |
| Munin og Sefirot | Tidlige varianter, RFP3-varianter og Sefirot RFP4. |
| Relasjonelle kjerner | relational_core samt relational_core2 i RFP3, Beviser og RFP4. Cargo-stiene viser de lokale tilkoblingene. |
| RFP3 → RFP4 | Separate generasjoner. Lest rfp4_node/packet.rs serialiserer ti f32 til 40 byte. Lest Tor-nettverkskode bruker også en 12-byte-struktur. Kompatibilitet mellom alle komponentene er ikke testet. |
| Beviser | attractor, quantum/quantum2, double_slit/double_slit2, orbit, wave, galaxy/galaxy2, mass_emergence, observer, disruptor. Dette er forsøksnavn, ikke bekreftede fysiske resultater. |
| 525 Core/Skin | Swift/Xcode-kopier i Dokumenter og DelteFiler, samt teksteksporter i 525. Kopier beholdes selv når filene er identiske. |

## Cargo-prosjekter

| Original mappe | Pakke | Edition | Lokale avhengigheter |
|---|---|---|---|
| DelteFiler/gtrcm/world | rtx-world | 2021 | Ingen |
| Dokumenter/RFP3/Beviser/attractor | attractor | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/disruptor | disruptor | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/double_slit | double_slit | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/double_slit2 | double_slit2 | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/galaxy | galaxy | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/galaxy2 | galaxy2 | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/hugin_42 | hugin42 | 2024 | relational_core2 → ../relational_core2 (finnes) |
| Dokumenter/RFP3/Beviser/hugin_42/src | hugin42 | 2024 | relational_core2 → ../relational_core2 (mangler) |
| Dokumenter/RFP3/Beviser/mass_emergence | mass_emergence | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/observer | observer | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/orbit | orbit | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/quantum | quantum | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/quantum2 | quantum2 | 2024 | Ingen |
| Dokumenter/RFP3/Beviser/relational_core2 | relational_core2 | 2021 | Ingen |
| Dokumenter/RFP3/Beviser/wave | wave | 2024 | Ingen |
| Dokumenter/RFP3/hugin_4_5 | hugin_v4_5 | 2024 | relational_core2 → ../relational_core2 (finnes) |
| Dokumenter/RFP3/hugin_4_5/src | hugin_v4_5 | 2024 | relational_core2 → ../relational_core2 (mangler) |
| Dokumenter/RFP3/muninRFP3 | munin_rfp3_rfp3 | 2021 | relational_core2 → ../relational_core2 (finnes) |
| Dokumenter/RFP3/relational_core2 | relational_core2 | 2021 | Ingen |
| Dokumenter/RFP3/sefirot_rfp3 | sefirot | 2021 | relational_core2 → ../relational_core2 (finnes) |
| Dokumenter/RFP3/yggdrasil_rfp3 | yggdrasil | 2021 | relational_core2 → ../relational_core2 (finnes) |
| Dokumenter/RFP4/hugin_4_6 | hugin_4_6 | 2021 | relational_core2 → ../relational_core2 (finnes) |
| Dokumenter/RFP4/relational_core2 | relational_core2 | 2021 | Ingen |
| Dokumenter/RFP4/rfp4_node | rfp4_node | 2024 | Ingen |
| Dokumenter/RFP4/sefirot_rfp4 | sefirot_kubuntu | 2021 | Ingen |
| Dokumenter/RFP4/tor_rfp4 | tor_rfp4 | 2024 | Ingen |
| Dokumenter/World/gtrcm-kindergarden | gtrcm_kindergarten | 2021 | Ingen |
| Dokumenter/hugin | hugin | 2021 | relational_core → ../relational_core (finnes) |
| Dokumenter/hugin_v2 | hugin_v2 | 2024 | relational_core → ../relational_core (finnes) |
| Dokumenter/hugin_v3 | hugin_v3 | 2024 | relational_core → ../relational_core (finnes) |
| Dokumenter/hugin_v4 | hugin_v4 | 2024 | relational_core → ../relational_core (finnes) |
| Dokumenter/kindergarden | kindergarden | 2024 | relational_core → ../relational_core (finnes) |
| Dokumenter/munin | munin | 2021 | relational_core → ../relational_core (finnes) |
| Dokumenter/noise_test | noise_test | 2024 | Ingen |
| Dokumenter/observatory | observatory | 2021 | yggdrasil → ../ygdrasil (finnes) |
| Dokumenter/relational_core | relational_core | 2024 | Ingen |
| Dokumenter/sefirot | sefirot | 2021 | relational_core → ../relational_core (finnes) |
| Dokumenter/ygdrasil | yggdrasil | 2021 | relational_core → ../relational_core (finnes) |
| Dokumenter/ygdrasil2_ui | yggdrasil2_ui | 2021 | yggdrasil → ../yggdrasil (mangler) |
| Dokumenter/ygdrasil_ui | ygdrasil_ui | 2021 | ygdrasil → ../ygdrasil (finnes) |
| Dokumenter/yggdrasil_local | ygdrasil_local | 2021 | Ingen |
| Dokumenter/yggdrasil_local_ui | yggdrasil_local_ui | 2021 | ygdrasil_local → ../yggdrasil_local (finnes) |
| rust_world | rust_world | 2021 | Ingen |
| rust_world2 | rust_world | 2021 | Ingen |

## Kontroller og funn

Alle inkluderte kilde-/datafiler er kontrollert med SHA-256. Cargo-manifester og Python-syntaks er lest statisk. Kode er ikke kompilert eller kjørt.
- source/Dokumenter/RFP3/Beviser/hugin_42/src/Cargo.toml: Lokal avhengighet mangler på denne stien: relational_core2 → ../relational_core2
- source/Dokumenter/RFP3/hugin_4_5/src/Cargo.toml: Lokal avhengighet mangler på denne stien: relational_core2 → ../relational_core2
- source/Dokumenter/ygdrasil2_ui/Cargo.toml: Lokal avhengighet mangler på denne stien: yggdrasil → ../yggdrasil

80 grupper av identiske kildefiler finnes i prosjektindeksen. Like byte er filekvivalens, ikke identitet mellom hele prosjekter. Alle varianter er bevart.

## Historikk

- DelteFiler/gtrcm: 696f77ee02afeba0f460eca788650c987f83436f		2026-02-04T23:07:11+01:00	Initial GTRCM RTX-World setup

Den lokale committen er bevart som metadata og 45 historiske kildefiler under history/DelteFiler-gtrcm/<original commit-SHA>/. Tidligere innlagte byggeprodukter og rå Git-objekter er ikke eksportert.

## Avgrensning

Byggeprodukter, virtuelle miljøer, Xcode-brukerdata og skjulte system-/innloggingsfiler inngår ikke. Enkel mønsterkontroll fant ingen kjente private nøkkel-/tokenmønstre i de inkluderte filene; den er ikke en garanti for å oppdage alle sensitive opplysninger.

Private mediemapper, ukjent Archive.zip og den uavklarte frie tekstfilen i Dokumenter er ikke gjennomgått eller lastet opp. Originalfilene er ikke endret.
