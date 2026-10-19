# Kaja — Endogenous effective probes, rank and viable continuation

**2026-10-19.** Research status **REP/DER/NEG**. Not physical `GEN` from GTRCM's P0/D0, not autonomous consciousness, not an empirical measurement.

## Reproduce

```bash
python3 experiments/kaja_endogenous_probes/probe_repro.py
```

Python 3.10+, standard library only. Expected output:

```text
PASS 42 named checks; 343 exhaustive triple-model crosschecks
rank 4 -> 8
resource minima 3 4
```

The script checks two ways of deciding accessible predictions across all \(7^3=343\) ordered `(sensor A, sensor B, target)` triples: **(a)** algebraic span, **(b)** direct equality of observational response signatures and an independent adaptive belief-state AND/OR search. For each triple it also checks that worst-case optimal adaptive probe depth equals minimum XOR representation length, under the defined model assumptions.

A longer **50-question/50-check local audit** was also executed during this research session, including separate 343-case sweeps for span/fiber and adaptive cost and JSON records of each `question → finding → next question`. That longer script and results were created as conversation artifacts; the checked-in GitHub script is the compact reproducible core, not a false claim that the 50-check artifact was already uploaded here.

## Detailed proof and historical source graph

- [Research statement, proofs and counterexamples](../../research/2026-10-19-kaja-endogenous-probe-algebra.md)
- [30-source-item cross-branch dependency graph](../../research/2026-10-19-kaja-evidence-dependency-graph.md)
- [Previous two-bridge audit](../../research/2026-10-19-kaja-two-bridges.md)

Important already-established findings preserved: Eiras E7 dynamic congruence; Kaja's prior probe composition, gated generability, P14 invariants, and cryptic-memory work; Sigrid's participating meter and noncommutativity/Bell countermodels.

## A precise new split of 'endogenous'

Within the toy:
- **No new primitive operator:** The full transition law already knows the training gate and its third coupling.
- **New locally enabled operation:** A retained gate/shadow change enables a new independent coupling and changes the *currently enabled* measurement algebra rank from 2 to 3.
- **New achievable composed probe:** The previously unmeasurable target parity becomes expressible as `g1 xor g3`, requiring two measurement couplings after gate activation.
- **Counterfactual ≠ single instance:** Across independently reproducible preparations, three protocols of at most two actions can supply full state discrimination; one organization with a resource budget of two cannot reliably get the target parity in one ongoing run.
- **Safe ≠ informative:** The same diagnostic output can come from a destructive probe. An extra shield action raises the minimal robust cost from three to four.

Do not silently call this `GEN`: the gate, basic sensor couplings, resource model, destructive hazard, and target parity are inserted in a selected already differentiated `F₂³` representation.

## Main next obstacle

Find a rigorous, representation-independent criterion under which the set of actually achievable couplings and the organizational boundary **change because of the relational continuation itself**, without installing the wanted test as a latent predicate in its selection or training rule. Include viability of the measuring relation and provenance of external copied preparations. Then challenge it with a static-algebra span counterexample and a dynamic viability counterexample.

This research branch and draft PR preserve older branches and negative results; no merge to GTRCM, RustWorld, or 525 is made.


## Dynamisk observabilitet — nødvendig korreksjon

Den første span-grensen forutsetter en **frosset verden** under prøvekoblingene. Hvis samme sensor følger en valgt invertibel dynamikk `T`, må prøverepertoaret inkludere `g, gT, gT², ...`. Dette kan ha høyere rang uten en tredje primitiv sensor.

Kjør:

```bash
python3 experiments/kaja_endogenous_probes/dynamic_observability.py
```

For ett sensorbit, `g=001`, og en syklisk treposisjonsvidereføring, gir tre etterfølgende avlesninger maskene `001,010,100` og rang 3. En samlet bijektiv verden+meter-operasjon returnerer verden etter tre anvendelser og bevarer en registrert paritetsforskjell i meteren. Den generelle klassifikasjonen ble kontrollert for alle **168** invertible 3×3-matriser over GF₂, alle **7** ikke-null sensorer og alle **7** ikke-null målmasker: **8232** fiber-vs.-radrom-sjekker. Rangfordeling over 1176 modell/sensor-par: **168 rang-1, 336 rang-2, 672 rang-3**. Se [dynamisk rapport](../../research/2026-10-19-kaja-dynamic-observability.md) og [resultatmanifest](dynamic_results.json).

**Bevart negativt resultat:** full observabilitet er ikke robust persistens. En fysisk prøve kan gå utenfor det området som karakteriserer den valgte organiseringen, selv om hele syklusen matematisk returnerer til startkonfigurasjonen. Dette er ikke ny fundamental sensor/klokke; `T` og målermasken er antatt.

Den dynamiske korrigeringen blir ført som et tillegg, ikke ved å slette den statiske motmodellen.
