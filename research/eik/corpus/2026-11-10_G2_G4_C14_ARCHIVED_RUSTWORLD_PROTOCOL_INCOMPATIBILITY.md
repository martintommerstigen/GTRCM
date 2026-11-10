# ⌁ C14 — archived Hugin/Yggdrasil/Sefirot/Munin cannot be launched as one RustWorld Zero product without adapters

**2026-11-10 UTC · G2/G4, RustWorld R2/R3/R4/R5 · status: source-verified static NEG, not runtime-tested.**

## Original code inspected directly (RustWorld archive, commit 94bed1f667179c6b9501a10ab34d2cca883f8760)

- [Hugin main.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/hugin/src/main.rs), blob 48defd68: binds UDP **0.0.0.0:4000**, receives RelationalMessage binary frames, draws a node layout with eframe/egui, rayon forces and inferred link traces. An unconstrained network listener is started by constructor. It is not RustWorld Zero's read-only JSON interface.
- [Yggdrasil main.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/ygdrasil/src/main.rs), blob 3cfb7b2a: own World, infinite 50 ms simulation loop and YggdrasilLink broadcast. No Core Zero journal integration.
- [Sefirot main.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/sefirot/src/main.rs), blob c73b2582: constructs 2000 neurons, infinite 50 ms loop and SefirotLink broadcast; its telemetry is not a Core Zero JSON projection.
- [Munin main.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/munin/src/main.rs), blob 05b72cee: own EternalRoom simulator, infinite 40 ms loop and RelationalExporter.
- [Observatory main.rs](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/observatory/src/main.rs), blob 482fd030: own Yggdrasil World, eframe app and local step. It is not a passive viewer of RustWorld Zero.
- [RustWorld Zero main.rs](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/main.rs), blob c908ad8b: explicit Core CLI with read-only JSON, local event journal and separately authenticated Skin. This is a different source and trust model.

## Negative compatibility finding

A process supervisor that simply launches all four historical binaries is **not a verified integration**. It would combine at least one all-interface UDP bind, multiple independently evolving worlds, infinite loops without a coordinated graceful stop, and incompatible message formats. There is no demonstrated shared Core/Skin authority, journal identity or transport attestation. This conclusion follows from directly inspected source behavior; **it is not a claim that the binaries fail to compile**, since no compilation of the archive was performed here.

## Safe vertical slice already delivered

[Draft PR #81](https://github.com/martintommerstigen/GTRCM/pull/81) uses the existing RustWorld Zero Core as sole journal writer, and a bounded Python Tk projection of its JSON. The Hugin/Yggdrasil/Sefirot/Munin tab names are explicitly labelled projections; no historical executable is claimed integrated. Start/stop schedules bounded Core steps rather than starting unbounded simulation loops. No UDP socket is opened by this UI.

## Falsifiable next integration

First construct a **versioned, read-only observer adapter** from RustWorld Zero JSON to a separate Hugin rendering process, without UDP listening on all interfaces, without converting 128-bit IDs to 64-bit, and without making the viewer a Core writer. Test with a fixed journal: render-only observations must leave journal head unchanged. Add a negative control with malformed/duplicated identity and an independent shutdown test. Only after that can one assess whether actual Yggdrasil/Sefirot/Munin dynamics should become independently coupled processes; never infer that from common labels.

**Historical priority:** The components and their roles were already implemented in the archived RustWorld family; this note corrects a product integration assumption, not a new theory. No Greg live test due Desktop Commander quota. No 525 adapter or existing-chat wake established.
