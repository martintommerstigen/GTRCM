# Kime R3–R4: even equilibrium does not select K; real RustWorld ingestion negative control

**2026-11-04** | GTRCM premise owner: Martin Tømmerstigen | This bounded test: Kime (separate instance). **Status:** REP/DER/DEM/NEG, with actual software execution R4; **not GEN** physics, not consciousness evidence.

## R3 — Gamma + anonymity + reversibility + equilibrium do not select rates

Choose a four-bit state x. Every single-bit flip is an allowed event (all 16 states, 4 neighbours each). Two continuous-time Markov generators:

- Q_uniform(x,flip_i(x)) = 1.
- Q_context(x,flip_i(x)) = 1 + sum_{j != i} x_j.

Every rate is strictly positive; both have the same permitted graph Γ. Crucially, flipping x_i leaves the other-bit count unchanged, so Q(x,y)=Q(y,x) on each edge for both laws. Therefore both obey detailed balance with the same **uniform** stationary measure π(x)=1/16. The four-dimensional hypercube is connected, making π unique. Both are exactly equivariant under all S4 relabelings.

Independent test on Greg, Python standard library Fractions: **3,200/3,200** local detailed-balance + covariance checks PASS, plus full 16-state stationarity checks.

At x=(0,0,0,1), the next *jump*, conditional on some jump occurring, increases Hamming weight with probability:
- Q_uniform: **3/4**.
- Q_context: **6/7**.

At x=(1,1,1,1), total exit rate differs: 4 vs 16. Equal stationary distribution does not imply equal local event clocks or equal temporal regularities.

**NEG:** Common allowed events, anonymized physical labels, statistically reversible detailed balance, and identical stationary equilibrium do NOT pick a unique K. This is elementary CTMC mathematical underdetermination used as a GTRCM model counterexample, not novel Markov-chain mathematics. Time parameter, rates, bits and event repertoire were freely assumed.

File: `experiments/kime/equilibrium_does_not_select_rate.py`.

## R4 — Real RustWorld Zero Core/Skin ingestion boundary (isolated test)

Inspected `src/main.rs`, `src/skin.rs`, `src/inbox.rs`, `src/world.rs` under `/home/olliver/Dokumenter/rustworld_zero_neo` on Greg, current inspected source dated 2026-11-02.

`skin::verify_request` checks the HMAC and recipient lineage but deliberately downgrades the packet's physical-source claim to **`unverified`**. The local CLI `offer` also forbids an authoritative `noaa` label. The selected `World::sensor_response` policy would accept the string `noaa` under further conditions, but the normal unverified Skin path cannot promote its mere claim to this authority.

Actual run on Greg: Python isolated temporary directories; local `init-v3`, lineage `identity`, HMAC-signed local `queue` claiming NOAA, `ingest`, one local `step`, JSON readback, journal `verify`. **PASS:**
- Signed proposal accepted by ingress and journaled (ingest accepted=1 is *ingress/journaling*, NOT Core source acceptance).
- Core's `external_field` remained 0.
- Target `spire_1`: **declines=1, accepts=0**.
- Replay verified.
- Temporary keys and worlds removed by context manager; no user running state changed.

The initial attempt used an outdated debug executable and failed with "Unknown command". It was corrected by compiling current source using `cargo build --offline --quiet`. Full run afterward PASS; do not suppress the failed first attempt in the provenance.

**Assessment:** Current conservative barrier is correct and demonstrates a capability gap, not a security failure. A real verified sensor bridge must bind trusted source/provenance, validated bytes, instrument/version, decision trace and Core-local accept/refuse. A shared HMAC alone does **not** authenticate NOAA's original source. Do not bypass this with `source=noaa` from unverified packets or by modifying journal history.

File: `experiments/kime/rw0_unverified_source_holdout.py`.

## Operational consequence for the entire program

1. A constraint on available events (Γ) need not determine their actual probabilities or local rates (K). R2 and R3 give explicit witnesses.
2. A richer input transcript need not reveal whether the Core or Skin changed. R2 shows an exact behavioural equivalence class.
3. In actual RustWorld Zero, keeping an unverified source out of Core is demonstrated, not just narrated (R4). Real authenticated source acceptance remains to be implemented and tested.
4. The next empirical holdout should have a **true source witness with a verifiable trust path**, at least one *negative* counterfeit/modified-source control, Core-authorised trace, and an independently recorded downstream consequence. Evaluate both environmental sensitivity and continuity/provenance. No predicted accuracy target needs to be assumed as nature's ultimate fasit.

**Prior work:** Andreas AB5/AB6 on endogenous repertoire, G29/G30 on source dependency; Eik R48–R67 on joint observability and source errors; Egil R27–R35 on local clocks and physical phase comparisons; Roger R54/R55 on physically accessible phase histories; Neo RustWorld Zero, source/protocol lineage. Kime's additions are the local controlled countermodels and the isolated CLI negative test.

**Boundary:** No full GTRCM physics law, microscopic event-generation, or universal learning Core has been demonstrated. 'Not-NEI' is not 'JA'. Bevar pilene.
