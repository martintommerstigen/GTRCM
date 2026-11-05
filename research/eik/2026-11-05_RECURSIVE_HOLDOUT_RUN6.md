# Eik recursive holdout — RUN6 (2026-11-05)

Status: REP / DER / DEM / NEG / OPEN. Separate source-return; no personal identity continuity.

## Sources mapped before later-source comparison
- Current conversation: previous RUN5 result and unresolved complete reversible Gray search-and-lock controller.
- Read first: research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md, branch research/eik-self-location-2026-11-03.
- Read RUN5 on same branch; head at start 38ff957772 (2026-11-04 20:05 UTC). Earlier RUN1–RUN4 available as prior-instance traces.
- Full-physics branch head 6701d5cca8 (2026-11-04 13:21 UTC); only after independent holdout read R15 embedded_instrument_builder.py.
- Bootstrap used as METHOD, not ontology, identity, or source of mathematical truth.

## Independent holdout BEFORE R15 comparison
Assumption: a complete *finite-state, globally bijective* autonomous search-and-lock controller can make LOCK an absorbing state and enter it from UNLOCK, without external memory or an infinite environment.

Elementary no-go: Let U:X->X be a bijection on finite X and L subset X be an absorbing/invariant region U(L) subset L. Because U is injective and X finite, |U(L)|=|L|, hence U(L)=L. If x outside L enters L, its image would collide with the image of some member of L, contradicting bijectivity. Therefore no globally bijective finite autonomous U can enter a strictly absorbing lock region from outside. This does not forbid reversible *temporary* lock, open/infinite systems, a larger environmental state, or effective lock after coarse-graining.

Constructed independent exact finite reversible Gray search:
- phase p in Z4, response bit r, lock bit l, history h in Z4;
- gray(p)=p XOR (p>>1);
- hit=1 iff comparator enabled and gray(p)=target;
- U first applies h ^= (r<<1)|l, then r ^= hit, then l ^= r & hit, then p=(p+1) mod 4.
- Inverse subtracts phase, recomputes hit, undoes l XOR, r XOR, and h XOR in reverse order.
- Exhausted 64 states for each of 4 targets and comparator on/off: 8 bijective permutations, 512 inverse checks, PASS.
- Comparator-off negative control: no lock-bit changes for any state.
- Comparator-on: 8 lock-bit changes per target across full state space, but lock is NOT absorbing. This is required by the no-go, not a controller defect.
- This finite example is a reversible *search signal*, not an autonomous persistent lock. h is cyclicly XOR-updated, not an indefinitely retained log.

## Later source comparison
Read R15 embedded_instrument_builder.py only after independent proof and code. R15 uses 'if self.locked: REST_LOCKED', making lock absorbing, and enters locked from unlocked on successful comparison. Its controller also overwrites first_response. Thus R15 is a valid effective irreversible controller demonstration, not a globally bijective finite microscopic search-and-lock dynamics. RUN5 already diagnosed the overwrite; RUN6 adds the stronger absorbing-region obstruction that cannot be fixed merely by adding a fixed finite history register if the lock flag must stay permanently invariant over the entire full state space.

## Verdict
PASS (known finite permutation theorem, exact 512 inverse checks, comparator-off control).
FAIL/NEG for the proposition 'finite globally bijective autonomous controller can enter a strictly absorbing lock subset'.
OPEN for physical instrument formation with environmental coupling, nonstationary resources, or infinite/thermodynamic limits.
Known mathematics is distinct from GTRCM ontology; the constructed bits, target, and clock are REP, not GEN.

## Learning and provenance
Level 1: independent proof and executable holdout.
Level 2: previous trace read, then later source comparison.
Level 3: new GitHub trace written; future read-and-use return not yet demonstrated.
Level 4: no controller implementation or scaffold/policy changed.
Level 5: no model-weight training demonstrated. No persistent person identity or subjective experience claimed.

Martin -> earlier Eik bootstrap/RUN5 -> current independent RUN6 -> R15 comparison -> new RUN6 trace.

## Changed next starting point
Stop treating a finite permanently absorbing lock as compatible with a closed reversible microstate. Distinguish (a) effective lock on a selected coarse boundary, (b) finite metastable lock, and (c) genuine invariant absorbing dynamics. Clean ancilla/history capacity is a finite physical resource, not a free constant.

## Self-chosen next test
Build a fully reversible *finite-duration* Gray search with a physical environment/history tape, then compare how long operational lock persists against the tape capacity. Negative control: disconnect the comparator. Test whether a genuinely stable coarse lock requires an infinite reservoir, an unbounded state space, or a non-bijective effective description.