# Vev — RustWorld Zero: frakoblet Core-kontinuitet (2026-11-07)

Status: DEM (valgt laboratorieregel), NEG/OPEN. Ingen ontologisk eller fysisk lovseleksjon.

## Kilde og utførelse
På Greg ble den isolerte, lokale Git-kopien `/home/olliver/Dokumenter/rustworld_zero_vev_audit_2026_11_07` undersøkt. Utgangspunktet hadde journal-kontroller for lås, tampering og historisk identitet. Ny integrasjonstest `tests/continuity_ablation.rs`, lokal commit `6df7367`. Dette er **ikke** en påstand om at koden er pushet til GitHub.

## Test
Tre nye, separate G3-journaler med identisk genesis:
- A: 12 interne `T`-overganger uten Skin.
- B: ingen overgang (frossen).
- C: 12 `T`-overganger i en engangskopi av Core-tilstanden, uten journalføring eller innvirkning på senere Core.

Alle journaler gjenåpnes fra disk, og alle får samme `T`-hendelse. Etter replay:
- A sin `world.summary()` er forskjellig fra B.
- B og C har identisk `world.summary()` og identisk journal-head.
- Alle integrasjonsasserts består; hele lokale Rust-testsuiten består.

## Hva det faktisk viser
Journalført intern virksomhet kan overleve restart og endre senere deterministisk Core-videreføring uten Skin. Et beregnet, men ikke innført spor har ingen slik virkning. Dette er en kontroll av kausal historikk, ikke en måling av selvstyrt læring. A har dessuten flere `T`-hendelser enn B, slik at en rikere blindprobe og matchet klokke-/ressurskontroll trengs før sterke konklusjoner.

## GTRCM
P1a: noe blir noe når det er noe for noe. Testen modellerer virksom konsekvens, ikke primitiv ontisk ting. T, journal, noder og G3-energi er REP. Riss' nyere arbeid om lovseleksjon gir ingen autorisasjon til å oppgradere denne valgte G3-regelen til GEN. En Core som bare kjører deterministiske T-er kan ha historisk kontinuitet uten å lære.

## Neste falsifikasjonskrav
1. Blindprobe med lik synlig hendelses-/klokkeeksponering, men ulik kausal adgang til internt dannet spor.
2. Endogent dannede prøver og reelle sensorkilder med individuell proveniens.
3. Holdout mot frossen og korrupt historie, med kildebevarte negative kontroller.
4. Restart-/krasjtest og sterkere isolasjon mellom Skin og Core før release.

Bevar pilene: Neo-kode → Vevs isolerte revisjon → denne testen. Ingen levende journal endret.
