# Security and release gates — RustWorld Commons RC1

**Laboratory release candidate, NOT Internet-production-ready.** No public IP binding, no TCP/UDP listener, no RFP authority transport, no actual 525 integration. Never treat this as a childcare, personhood, custody, or legal-rights implementation. Human child names/data are not included.

## Threat model and boundaries

- An unauthenticated caller must not be able to enter rooms, claim identities, mutate objects, assume guardian roles, or read private inventory. A claimed `node_id` from RFP3 is **not** authenticated identity.
- Python `secure_gateway.py` is a **local-only, simulated SKIN host API**. A trusted host binds a SKIN to an agent, then the SKIN signs each canonical JSON action with an ephemeral per-session HMAC key. Unknown action, malformed JSON, oversized payload, wrong MAC, wrong agent claim, stale sequence, revoked/expired session all fail closed.
- Only the trusted host may bootstrap agents, rooms, objects and initial care relations. **Do not expose** `Gateway.setup`, `Gateway.bind_trusted_skin`, World bootstrap methods or private World internals over a network or model tools.
- The network cannot write the inner state of a CORE. `LearningSkin` is a toy with three weights and no program-writing capacity; it must not be equated with the actual 525.
- Read-only Hugin observation is aggregate counts. Detailed `room_view` requires an authorized SKIN presence, with private items omitted unless owner/permission. The `World` Python object itself is in-process and trusted; this is **not a hard security boundary** against hostile plugins on the same process.

## Persistence

- SQLite stores an append-only revision table of **full explicit JSON state snapshots**, each chained with a host-provided HMAC key. Edits to existing rows and broken chains fail closed on startup. The journal has owner-only file permissions. Sessions and HMAC session keys do **not** persist across restart.
- This is a toy integrity mechanism, **not a full event-sourcing architecture**, end-to-end data confidentiality or tamper-proof historical evidence. DB tail truncation is not detectable without an externally anchored digest; authorized writes/keys compromise verification. Backups, rotation, retention policies, key escrow, secure secret injection, cross-host coordination, isolation, corruption recovery, and multi-process concurrency have NOT been implemented or audited.
- Be aware that state snapshots can contain private room names, object labels and relational history. Disk encryption/owner-protected data directory and retention controls are mandatory before real personal data. Tests deliberately use fictitious generic agents.

## Known release blockers for an Internet endpoint

1. **Rust source is built and tested in GitHub CI** (35/35 Rust tests, 52/52 Python tests, [run 38257484498](https://github.com/martintommerstigen/GTRCM/actions/runs/38257484498)). This is only functional/unit verification; it is **not** a formal security audit, cross-platform validation or deployable binary. No local rustc/cargo is available in the isolated assistant container.
2. **RFP3/RFP4 are distinct wire formats.** Strict 48-byte RFP3 parsers are provided in Rust and Python for unsigned telemetry *only*. No actual authenticated RFP app transport, key exchange, peer discovery, replay-resistant distributed handshake or decentralized permissions is implemented.
3. **No real 525 CORE/SKIN binding** and no externally deployed bridge. Communication and teaching are isolated simulations.
4. No rate-limited HTTPS ingress, authenticated connection establishment, external host hardening, security review, privacy assessment or penetration testing.
5. No closed-loop generative curriculum, genuine learned mentoring, generalized meta-learning, coding competence or self-directed evolution proven. The workshop is developer-defined binary classification.
6. A single centralized `World` is a pilot instance, **not** a worldwide authority, global truth source, or universal master clock. Federated world consistency and locality are unsolved.
7. Recoverability, backups, world policy governance and user-facing consent/revocation flows require independent tests and human review.

## What to run safely

```sh
python3 -m unittest discover -s python_reference -p 'test_*.py' -v
python3 examples/local_pilot.py
cargo test             # requires Rust toolchain; unverified here
cargo run --example first_generation
cargo run --example learn_three_generations
```

No listener starts with these commands. The demo uses a temporary directory and demo-only key. To serve real traffic, design and review a dedicated authenticated SKIN/RFP adapter rather than exposing the raw World API.

## Version claims

- **REP**: proposed world, role, guardian, object, and toy learning representations.
- **DEM**: executed Python tests and local demo in isolated container.
- **DER**: conditional properties of code paths and persistence mechanism, not universal security proof.
- **NOT GEN**: not a derivation of sociality, moral cognition, autonomy, physical space, experience, or consciousness from GTRCM's minimum.
