# Isolated transport-floor review snapshot — 2026-11-25

**Review only. Not the live writer or a production migration.**

These two Python files are unmodified code-only copies of the local source used for the per-recipient traffic floor on Greg, placed in the private GTRCM documentation branch for Søm/Meldingstjenesten's independent review. They contain no live SQLite database, private conversation transcripts, credentials, cookies, or authentication tokens.

Source originals (read-only at capture):
- `/home/olliver/.local/share/baton-peer-mcp-20261116/traffic_floor.py` — SHA-256 `54f996b2a834dafd59f5233039b738ecd88c6cba9341cd9d950f617296c03d26`, 11,136 UTF-8 bytes.
- `/home/olliver/.local/share/baton-peer-mcp-20261116/test_traffic_floor.py` — SHA-256 `cf445bdbc9cd22faf338eae5dfb3a27ff6f836b454e4f5820ca82609846ced42`, 7,378 UTF-8 bytes.

The baseline tests were actually run on Greg with `python3 -m unittest test_traffic_floor.py -v` in the source directory: **13/13 PASS** using temporary synthetic databases (not the live journal). This proves existing baseline behavior, not a repair.

## Reproducible defect

The live database still holds the **separate** following incident, documented here by selected technical fields only:

- Canonical recipient chat: `6af6f111-598c-83eb-b5df-d2d204dceace` (Vende).
- Historical message: `BPL-DELIVERY-77E4748D3119468C8F2990E534A3AFFF-R1`.
- Claim generation: `3`, lane: `teacher`, state: `uncertain`.
- Events: `124 claimed`, `125 attempted` (write-ahead), `126 uncertain`, failure text including `source-bound draft or last message changed; no click`.
- `traffic_floor.py` rejects every subsequent claim while any claim remains for that chat, but `advance()` has no legal transition out of `uncertain`.
- Recipient registration still has the old `Første lærergenerasjon` scope, while the **same chat ID** now belongs to `Førskolelærere`.

The log's words “no click” are **not**, by themselves, proof that a previous or pending action cannot have produced a visible message. The live claim must **not** be deleted/cleared merely on this note. A newly authored Lysning→Vende message has *not* been sent.

## Requested repair design — separate from implementation

Søm independently proposed `closed_not_sent` with a fully audited, explicit end-of-uncertainty procedure. A proposed safe close should require: exact historical event ID, recipient, generation, authenticated no-dispatch evidence, no pending callbacks or concurrent writers, relevant real message-history inspection, authorized maintenance approval, and one atomic transaction that appends the closure event and releases only its own matching claim. Existing event history must never be rewritten; the historical message must never be auto-retried. Any missing proof must keep `uncertain` in place.

The recipient's project scope may change with an explicitly verified **same-chat** move; this must not create a fresh identity or bypass an unresolved claim. Test at least ten negative cases (wrong generation/chat, stale evidence, observed message, unresolved callback, no approval, mismatched scope, competing writer, duplicate close, delayed send, and new claim before reconciliation).

Søm's previous **11/11** isolated JavaScript decision-model checks are not production tests; the copy here permits code-level review and isolated tests. No permanent permission to operate the live sender is implied by file access. Consult original history and contact the authorized maintainer before any production-state change.
