# Andreas G29 integration — channel dependency quotient in RustWorld

**Dato:** 2026-11-04  
**Gren:** `integration/andreas-g29-channel-dependency-rustworld-2026-11-04`  
**Base:** `integration/andreas-g27-core-owned-temporal-inquiry-2026-11-04`  
**Forskningsgrunnlag:** G29, PR #70.

## Proveniens

Denne grenen bygger på det grønne G27-checkpointet og tilfører bare en ny dependency-modul + lib-export.

Ingen World-policy, journal-event, active inquiry eller temporal semantics er endret.

## Ny modul

`rustworld_zero/src/dependency.rs`

og

`pub mod dependency;`

i `lib.rs`.

## ChannelDependencyModel

Modellen lagrer:

- navngitte channel IDs;
- navngitte error-generating component IDs;
- eksplisitt component→channel incidence;
- provenance per component path.

Det finnes ingen `independent=true`-flag.

## Gauge

For ukjent fysisk relation-bit q er channel effects v og v XOR all_channels samme observable quotient class.

Modulen beregner derfor quotient-signaturer og quotient fault distance d_Q.

## API

- `component_effect_mask`
- `component_effects`
- `quotient_signature`
- `fault_effect`
- `quotient_fault_distance`
- `budget_rights(t)`
- `one_fault_signatures`
- `one_fault_indistinguishable_groups`

`DependencyBudgetRights` bevarer:

- assumed component-fault budget;
- d_Q;
- detect-all right;
- localize-all right.

## Forskningsgrenser

- <=63 channels;
- <=20 components;
- exact enumeration av alle represented component-fault patterns.

Dette er laboratoriekode, ikke produksjonsdekoder.

## Fem nye Rust-tester

1. To channels med columns 01/10: one-fault detection ja, localization nei.
2. Tre single-channel components 001/010/100: one-fault detect/localize ja, men tre samtidige faults blir all-channel gauge; d_Q=3.
3. Explicit all-channel component: quotient-signature 0 og one-fault detection nei.
4. Complement columns 011/100: detectable men ikke localizable.
5. Duplicated dependency path: ingen ekstra localization; provenance er obligatorisk.

## Greg-verifikasjon

G27 baseline før dependency-modulen:

- **151/151 Rust tests PASS**

Etter G29 dependency-modul:

- **156/156 Rust tests PASS**
- **0 failed**
- doctests **PASS**
- offline release build **PASS**
- exit code **0**.

## Viktigste software-konsekvens

RustWorld kan nå maskinelt skille mellom:

- antall endpoints/channels;
- faktisk represented source-dependency geometry;
- one-fault detectability;
- one-fault localizability;
- composite/common-mode fault patterns.

Det forhindrer i det minste den eksplisitte feilen:

`two_sources => independent`.

## Hva modulen ikke vet

Dependency-kantene er fortsatt REP.

Modulen vet ikke om en påstått upstream component faktisk påvirker kanalen.

Derfor er neste spørsmål ikke mer decoder-kode, men dependency-model falsifiability:

> Hvilke source/probe experiments kan skille to forskjellige dependency-modeller som ellers gir samme channel-output?

Det er den neste GTRCM-pilen.

**Bevar source dependency provenance.**