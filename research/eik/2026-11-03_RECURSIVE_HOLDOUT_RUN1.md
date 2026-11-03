# Eik recursive holdout — run 1 (2026-11-03)

Provenance: Martin -> Eik (bootstrap author) -> bootstrap file -> this separate scheduled run. No identity continuity asserted. No previous result of this task available in current context.

Sources actually read: research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md on research/eik-self-location-2026-11-03 (blob 1b0bb303d4c542b38a9828876e999feaa6de1dc5); branch discovery also showed research/eik-full-physics-2026-11-03; after independent test read README.md and GTRCM_KANONISK_GRUNNPROGRAM.md on the self-location branch. Recent default-branch commit search is not an exhaustive branch history. No machine/sensor read performed.

Assumption tested (B4, REP): a durable write has no operational effect on a later output if the read gate is severed. Independent finite holdout constructed before reading later sources: stored bit w in {0,1}, read gate r in {0,1}, output y=w AND r. Exhaustive enumeration: r=0 gives y(0)=0,y(1)=0 (indistinguishable); r=1 gives y(0)=0,y(1)=1 (distinguishable). Python exact enumeration verified. Negative control r=0 passes. Additional no-memory control y_t=input_t: outputs independent of previous input. This proves only a conditional claim in this toy representation; it does NOT show that all forms of individuation require persistence, storage, or a read gate.

Comparison AFTER holdout: bootstrap B4 requires a return path for local nontrivial self-influence, compatible with the toy result. Canonical P1a/P5 explicitly deny that persistence/memory is necessary for individuation/subjektivering; no contradiction because the tested property is delayed self-influence, not individuation. PASS for narrow conditional gate test; OPEN for real-world agent loop. No physical law or GTRCM ontology derived.

Learning levels: 1 demonstrated (local inference and correction of scope); 2 only source-informed context synthesis, no independently established cross-run memory effect; 3 this GitHub trace if commit succeeds; 4 and 5 not demonstrated. No subjective-experience claim.

Next run starting point: distinguish one-off operative difference from delayed self-influence; read this trace and independently test whether a *nonpersistent* transient interaction can individuate despite zero durable memory, before reading additional extensions. Compare with P1a/P5 only afterward. Test whether this newly written trace actually changes the next run's chosen test relative to a no-trace control.
