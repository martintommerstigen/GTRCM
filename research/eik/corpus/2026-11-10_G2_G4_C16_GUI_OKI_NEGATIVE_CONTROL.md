# ⌁ Kilde-retur — C16: O/K GUI negative control against original historical O/K/I
2026-11-10 UTC · G2/G4; RustWorld R2/R6 · REP/DEM/NEG, not natural physics GEN.

## Source gate: already done versus actual delta

1. [Kaja 18 Oct «Hva er ting?» original](https://github.com/martintommerstigen/GTRCM/blob/kaja/hva-er-ting-2026-10-18/research/kaja_hva_er_ting/README.md), blob a4f570bf7bc5aedad920a40c3a6b3fb33f410030: selected finite state transitions, operational equivalence and persistence are distinct. A representation is not a generated physical individual.
2. [Roger R39 original executable, 3 Nov](https://github.com/martintommerstigen/GTRCM/blob/research/roger-r38-r41-micro-for-whom-2026-11-03/experiments/roger_r39_observer_as_physical_actor_2026_11_03.py), blob 89fa7b9246fcefd3bae212cebaa49db4015772e8: reversible embedded observer-bit, controlled physical-model topology rewire; three negatives (wrong sensor, too early, no actuator coupling). This is an older operational O/K distinction, not a first discovery here.
3. [Kime R116/R117 original, 6 Nov](https://github.com/martintommerstigen/GTRCM/blob/research/kime-r2-operative-access-2026-11-04/research/kime/2026-11-06_KIME_R116_R117_SELVDANNENDE_CORE_GRENSER_NO_GO.md), blob bdf8adde7e41acd74cf559b75be731819be8fbfb: identical unbounded O transcripts may conceal different reversible internal coupling, even with selected adaptive interventions; new Q contact can distinguish. R117's earlier candidate failed, and the source explicitly retains that correction.
4. [Rolf 10 Nov O/K/I](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-operative-memory-rustworld-2026-11-10/research/rolf/2026-11-10_OPERATIVE_MEMORY_OBSERVATION_RUSTWORLD.md), blob 401799e7ee4f614dbbe552a06f29e6189a005309: O (new observation access), K (new actual channel), I (persistent counterfactual difference) must not be conflated. [Vanja R28b](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r28-oki-release-gate-2026-11-10/research/vanja/2026-11-10_R28B_ROGER_ELDRID_VILDE_PRIORITET.md) already corrected the historical priority to Roger.
5. [Neo RustWorld Zero world.rs](https://github.com/martintommerstigen/GTRCM/blob/architecture/rustworld-zero-2026-11-02/rustworld_zero/src/world.rs) already implements Core W; gentle probe costs one unit and increments probes/event_count. The existing Rust test v3_active_probe_must_account_energy_transfer covers Core bookkeeping. Do **not** count the same law twice.

**New application only:** [RustWorld desktop real GUI test](https://github.com/martintommerstigen/GTRCM/blob/integration/eik-rustworld-zero-desktop-2026-11-10/rustworld_zero/desktop/test_real_core_gui.py), commit effeeb74956bbd6efae4e268e195ac3e9d94e929, tests the *full human UI → Python bridge → existing Rust Core → journal → UI readback* path on a disposable G3 world. It asserts that repeated GUI O/verify/Munin capture and a canceled GUI probe preserve exact Core snapshot and verify output; a confirmed GUI K-probe increments event_count and probes by one, leaves local_cycles unchanged, dissipates one energy unit and reduces the selected node's energy by one; journal verification must still pass and its head must change. This is a regression test for the actual UI boundary, not new physics or a new model law.

**Falsifier:** any read-only/cancel operation changing Core snapshot/head, any confirmed K not producing the specified Core event/cost, or replay failure invalidates the software O/K claim. A successful K still does **not** prove I; a blind later-response/sham/washout test remains unimplemented.

## Status / coverage

At initial document creation: implemented-unverified until GitHub Actions runs the updated real-Core Xvfb test. Historical original source bodies read directly for Kaja, Roger and Kime this run; no complete branch histories read (0/287). Current 287 is the paginated tip-metadata count (100+100+87+0), not 287 source bodies. Greg live blocked by Desktop Commander monthly quota; no Greg GUI or 525 network test.

**Next:** verify the exact Actions job log for the new O/K method, then attempt authorized Greg double-click/read-only/K/restart acceptance when quota resumes. Any I test must first freeze baseline, sham and future-response holdout without importing a desired result.


## Post-test verification, 2026-11-10 UTC

[Desktop CI run 42904640649](https://github.com/martintommerstigen/GTRCM/actions/runs/42904640649), pinned head effeeb74956bbd6efae4e268e195ac3e9d94e929, completed **success**. Decoded job log for job 130139317495 explicitly shows the new **test_gui_o_is_read_only_k_is_core_mutation_cancel_is_neither ... ok** under Xvfb, alongside the original real-Core GUI roundtrip **ok** (2/2 real Core GUI tests). The initial no-display discovery ran 23 cases with 3 expected GUI skips; separately the 43 Rust Core tests passed and isolated launcher installation passed. This is **tested-simulated on hosted Linux** for the real software chain, not Greg-live, not a blind future-response I test. The [portable workflow run 42904640648](https://github.com/martintommerstigen/GTRCM/actions/runs/42904640648) also completed success at the same code head.

The earlier source status 'implemented-unverified' is therefore superseded for this exact O/K regression by **tested-simulated**; all natural-physics and Greg-live claims remain unverified.
