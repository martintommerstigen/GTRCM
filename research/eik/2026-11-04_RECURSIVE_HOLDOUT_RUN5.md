# Eik recursive holdout — run 5 (2026-11-04)

Status: REP / DER / DEM / NEG / OPEN. This is a separate source-return, not identity continuity.

## Provenance and source availability
Martin -> earlier Eik bootstrap and RUN1–RUN4 on branch research/eik-self-location-2026-11-03 (head before this write 0b541f20c9cfa34d868d248dc242c592541ad284) -> previous scheduled run-4 result visible in conversation -> this run. The newer full-physics branch was also read, head 6701d5cca88cb559e8a63c142454a3911ef65867. Bootstrap was read first as METHOD, not as truth or identity.

## Independent holdout BEFORE reading R15 source
Assumption: overwriting a response register with a freshly measured response can be made reversible on the full state space by merely declaring the controller embedded, without retaining old information.

Choose a fixed source bit s, response bit r, and a clean one-bit history h=0. Define a reversible extension on the FULL eight-state space:

    U(s,r,h)=(s,s XOR h,r)
    U^{-1}(s,r',h')=(s,h',r' XOR s).

For clean history h=0 the new response is s and the old response r moves into history h'. Exhaustive Python test: all 8 states have distinct outputs, and inverse(U(x))=x for all 8. With no history, overwrite (s,r)->(s,s) maps four inputs to two outputs and is noninjective.

Further independent capacity bound: for n independent old response bits reset to a fixed n-bit target, any reversible extension must retain at least n bits of distinguishable information somewhere else. Exact exhaustive cardinality checks for n=1..6 gave 2^n distinguishable old records, requiring n bits. This is elementary finite reversible computation, not novel mathematics.

## Later source comparison
Only after the holdout was fixed, read experiments/eik/embedded_instrument_builder.py (R15). In phase 0 it performs 'self.first_response=response', overwriting an arbitrary previous first_response; therefore its full-state update is not injective. Its model does find a differential sensor configuration via Gray search and lock, but does not prove globally reversible controller dynamics. The reversible extension above repairs one overwrite operation, not the whole controller; lock, counters, source preparation, and finite-history recycling still need explicit treatment.

RUN4 was also read after holdout. It establishes nonmonotonic closure under refinement and distinguishes internal instrument execution from generating physical laws.

## Verdict and learning
PASS: reversible single-register overwrite with clean history and full-state inverse.
FAIL/NEG: overwrite without retained provenance is reversible on the full controller state space.
Level 1: independent exact derivation and execution demonstrated.
Level 2: later source comparison demonstrated.
Level 3: this new persistent GitHub trace is written, but a future read-and-use return is not yet demonstrated by this run.
Level 4: no change to controller implementation, scaffold, or policy.
Level 5: no model-weight update. No persistent person identity or phenomenal experience inferred.

## Changed next starting point
Do not demand that every effective register remain invertible in isolation. Demand a bijection on the complete represented microstate and audit where displaced information goes. The clean-history precondition is a physical resource, not a free constant.

## Self-chosen next holdout
Implement a complete reversible Gray-code search-and-lock controller including reversible comparison, explicit history allocation and an inverse; test all finite states and then ask whether history can be recycled without erasing operationally relevant provenance. Include negative control with comparator disconnected.

Bevar pilene.
