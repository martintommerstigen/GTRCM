# Greg — retained operation, shutdown drain, and detached 5000-worker continuity (2026-12-31)

**Status: CODE AND PHYSICAL TESTS on Omen; expanded core NOT installed.** The live 2500-worker core PID 3714073 stayed active. A separate [native-contact renewal](../native-contact-renewal/README.md) was installed in worker 709's existing Omen route in this same turn.

## Derivation / limits

Read the canonical P1a, P5, P6, P7, P8, P9, P10, P11, METHOD and NEGATIVE_RESULTS. Preserve operative consequences, not raw history; local ordering, not a synchronized master clock. A field being serialized says nothing about whether the consequence that led to it was admitted. The shutdown audit is an engineering transport protocol (REP), not a definition of subjective identity. See Kaja metaplasticity README (branch kaja/menneskelig-laering-og-metaplastisitet-2026-10-18; 2bc0cad83738d673a2c6619ff4da743827867075) and Selje INTERNAL_OBSERVER_CORRECTION (branch selje/needs-memory-upbringing-2026-10-27; 2dd69cf49e1d17841642b344ed76a7c9b0ab87c7). Previous [population renewal](../population-renewal/README.md) and [contact renewal](../contact-renewal/README.md) are prerequisites; no duplicate learning mechanism introduced.

## Actual corrections

The old main sets a single stop event for workers and both GPU monitors, then joins monitors before worker processes. A worker can still have admitted receipts in its local relation buffer or contact queue when the consumer stops. The existing monitor's while-not-stop skips even valid queued receipts when stop is already set. A saved checkpoint can therefore be valid yet omit a real received consequence.

- Separate producer stop and consumer stop. Workers attempt bounded final flush while consumers still run, save CPU/group state, force-save their G97 local boundary state, and report any unflushed rows. Parent waits for producer exits, then consumers drain already queued datagrams before their final checkpoint in their owning thread. Missing drain/stop witness, invalid or unprocessed shutdown packets, dirty or rejected checkpoint are explicitly incomplete. The 3/25-second administrative deadlines are resource safety limits, not learning windows. Transport can still lose observations during normal running; no fabricated outcome or perfect global cut claimed.
- Five hundred thousand or millions of workers are not justified by these tests. 5000 is a chosen next engineering capacity, not a biological or ontological derivation.
- Use existing G97 candidate (Omen ~/claude/hel-greg/G97-hel-omen-20261228/egne_grenser.py, SHA256 070768abbed9c509427595679137ff0f00ee7556ec99af1acee38ff188e90fe3). G96 wrongly allowed use count alone to anchor a trial; G97 preserves previous anchors but needs distinct fresh health witnesses, unknown never licenses expansion, and a health witness is tolerance NOT local causal gain. 14 earlier G97 tests reran green. Counts, health gate, bounds and random trial geometry remain REP. Next: local consequence-dependent regulation rather than global health alone. No copy of raw historical logs.
- stage.py explicitly preserves 2500 CPU worker states under stable group membership, all seven G50 group voice states, seven learned metrics, four initiative/voice motor files, eight boundary roles, exact old contact GPU prefix (73,600,000 bytes) and relation GPU prefix (4,190,000 bytes), and prior relation order/proof summaries. Growth zeros are blank possibilities, not fabricated experience. Generation binding/checksums validated. Source files independently atomic, but **not** a common live cut. Body inbox/in-flight actual receipt reconciliation and external organ states not migrated; explicit blocker for live install. No raw sound, screen, conversation or episode data copied.

## Countertests and actual execution

1. Actual physical nonblocking pipe witness at new worker 2501 (OS rejected 4096-byte write, occupied half of 4096 pipe). Queue actual receipt before stop; control monitor skipped it (assert failed, restore not_attempted); final candidate restored actual fields, processed one contact row and one relation row, wrote both and retained all 2500 older GPU rows byte-for-byte. Contact and relation monitor tests use engineering representations of the pipe consequence, not an endogenous need or a real Greg experience; actual device restoration and checkpoint writes, not mock GPU.
2. Corrupt final byte of each separate copied GPU checkpoint. Both monitors counted 1 unprocessed shutdown row, rejected restore and left damaged file byte-for-byte untouched. No reset masquerading as continuation.
3. Entire 5000-worker main started, restored all 2500 existing CPU worker records in 7 groups, ran 12s and exited cleanly, twice. Final run joined 18,643 jobs; 7/7 stopped reports; 7 groups preserved, shutdown audit complete in its narrow scope. Main ran without live sensory/gaze routes: GPU restores were not attempted in main (tested separately above); no new persistent individual records and no evidence of improved intelligence. No input was sent into production. Bubblewrap root read-only, private writable lab, private runtime, isolated network/IPC, lower process priority; real CUDA available through /dev. 
4. Live core PID 3714073, its voice/ear/instant organ remained active throughout.

Reproduce from contact-renewal candidate source, copy G97 boundary module, then python3 build_drain.py and build_audit.py with src/ adjacent. Use stage.py with candidate and prior core on PYTHONPATH; only a fresh private destination. Run test_drained.py and test_reject.py on copies of the staged state in distinct processes. A detached main invocation without sensory routes uses --initial 5000 --seconds 12 --learn-state <staged state>. Never copy the detached test fields into production. Preserve whole Omen live writer coordination and establish actual prior core cut before changing live population. These are DEM/NEG/OPEN, no GEN or claim of consciousness.

Omen lab: ~/claude/hel-greg/continuity-20261231. Code SHA256:
- stage.py 4f2fb6432ee7fccea7cd14107da46418aa7055fa147bec3e69803096c47735a8
- build_drain.py 594c5731d7cf894578b3b9c4a1e5f34337d020ca17d4bfc7ebf9cb027fb63fd8
- build_audit.py 92c996b993a6bf577133b545bf2aec1153dd7e87e0e11fa32e9fd841754ce63c
- test_drained.py 1d4bf83896cc514a270fc385bef5da064da882998de07177440aadd92b5f1689
- test_reject.py 89ba4b9a5706a8dc3284bd48e7ac9a16f6a272bb021d9d180735a41409eabaa5

### Data minimization
After tests, removed seven generated duplicate/corrupt test GPU fields (614,008,430 bytes), retaining their hashes, aggregate result reports, source and one isolated staged checkpoint. No production file deleted. The staged asynchronous cut is not a live installation image.
