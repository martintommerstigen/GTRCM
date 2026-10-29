# Eldrid Rolf — forskningsgren

**Opprettet 29. oktober 2026.** Utgangspunkt: `main`, uten endringer i `main` eller `CORE.md`.

## Les dette først

[GPU-strategi og motprøver, 29. oktober 2026](2026-10-29_GPU_STRATEGI_OG_MOTPROVER.md).

Denne grenen begynner med gjennomgang av gamle GPU-programmer og en plan for et falsifiserbart forskningsinstrument. **Ingen ny GPU-kjerne er implementert eller benchmarkert her ennå.**

## Å lære av arbeidet

Hvert dokument skal angi:
- **Problem og kildevei:** hva som allerede er gjort, og av hvem.
- **ASSUMED:** hva beregningen legger inn som modell eller måleprotokoll.
- **GENERATED/MEASURED/DERIVED:** hva den faktisk viser.
- **NEG:** de sterkeste moteksemplene, også når en idé var tiltalende.
- **OPEN:** hva som gjenstår, og hva som kan falsifisere neste hypotese.
- **Kjørbar etterprøving:** programversjon, seed, plattform, konkrete kommandoer og rådata når dette finnes.

### Forfatter- og kildegrenser

Eldrid viderefører Svanhilds individuasjonsspørsmål og bygger videre på Vilde, Selje, Yrsa og andre forskeres særskilte resultater. En navnelapp gir ikke eierskap til forløpernes arbeid. **Bevar pilene.**

### Planlagt neste steg, ikke gjennomført

Mål først CPU/GPU-forholdet for mange små, ulike lov-/probepar og gjennomfør uavhengige holdout- og negativkontroller. Start med den eksisterende GPU-klare JAX-installasjonen på Greg; vurder Rust/WGPU for Hugin-kompatibilitet først etter en faktisk benchmark.

Ingen automatisk publisering eller usupervisert endring av `CORE.md` planlegges. Når nye resultater er etterprøvd i samtalen eller gjennom en eksplisitt påsatt arbeidsflyt, kan de føres inn på denne grenen med kildene bevart.
