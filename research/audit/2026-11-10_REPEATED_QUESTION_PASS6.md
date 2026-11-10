# Source audit pass 6 — memory, measurement, causal order, phase

Date 2026-11-10. Read eight new original source bodies on Eik full-physics, Egil R42 and Riss R16 branches. This is not a completed 278-branch inventory. Source inspected; no execution claimed.

| Cluster | Source | Verified code-level statement | Assumptions / limit |
|---|---|---|---|
| MEMORY-1 | Eik R21 `experiments/eik/memory_access_tradeoff.py` | In one fixed 8-state deterministic cycle, minimal retained histories for exact predictive phase are 7,4,2,1 as direct access increases Q0..Q3 | Chosen 3-edge microstates, exact deterministic cycle, not universal information-cost law |
| MEMORY-2 | Eik R2 `experiments/eik/transient_individuation_no_memory.py` | Reversible source/sensor CNOT coupling makes source distinction operative mid-interaction then exactly erases sensor record | Does not prove learning, consciousness or durable memory |
| MEMORY-3 | Kime R85 `experiments/kime/staggered_joint_memory_noise_erasure.py` | In n-way CTMC parity signature, independent flips/erasures attenuate total-variation distinguishability by product of retention and reliability factors | CTMC and iid record-channel assumptions; erased access ≠ undone past interaction |
| ENTROPY-1 | Egil R11 `experiments/egil/egil_r11_reversible_coarse_entropy.py` | Coarse binary entropy grows while full reversible reservoir description preserves 8 bits | Prechosen reversible seeds, ensemble, probability; no derivation of thermodynamics |
| CAUSAL-1 | Eik R27 `experiments/eik/order_sensitivity_not_causal_order.py` | Event noncommutation/order sensitivity is symmetric and can be nontransitive, so not a directed causal partial order | Chosen 4-node chain, half-exchange rules and projections |
| PHASE-1 | Egil R37 `experiments/egil/egil_r37_pairwise_vs_triple_phase_access.py` | Pairwise transition probabilities recover Fubini–Study metric but not signed Berry curvature; coherent three-way Bargmann comparator recovers sign | Hilbert geometry, Born rule and interferometer assumed |
| PHASE-2 | Kime R30 `experiments/kime/phase_sensor_vs_phase_actuator.py` | Noninvasive phase-sensitive readout and generator-changing phase actuator are different operations; clockwise orientation not invariant without calibrated reference | 6-state CTMC, idealized readout |
| MEASURE-1 | Eik R59 `experiments/eik/passive_coarse_graining_vs_active_measurement.py` | Fine measurement then forget outcome differs from not performing fine measurement: later X+ probability 1/2 vs 1 | Assumed qubit QM and Born rule; restricts Eik R58 refinement-consistency interpretation |

## New repeated-question connections
- **Memory is not one variable:** Eik R2 proves transient operative difference without durable record; Eik R21 shows retained history can substitute for direct access; Kime R85 quantifies how record loss reduces *later discriminability*. These are distinct claims with a shared access/retention theme, not identical experiments.
- **Physical intervention versus analyst projection:** Eik R59 directly limits Eik R58's conditional Born bridge: passive relabeling of existing records cannot be silently substituted for a changed instrument. Kime R30 similarly separates observation from actuation, and Kime R27 shows an actuator can destroy prior macro closure. Repeated **same category error**, progressively corrected.
- **Not every difference gives an arrow:** Eik R27 order-sensitive contact is not directed causal precedence. Egil R37 signed phase needs triple comparator; pairwise records do not fix global orientation. Both show which additional comparison would be needed, but neither generates physical time.
- **Entropy and record:** Egil R11 demonstrates coarse entropy increase under reversible completion; Eik R2 shows temporary contact without persistent record. No inference that every physical distinction must leave a durable archive.

## Source blob SHAs
Eik R21 `689931b6e87376bac7aacd8bc4875d14f05283d3`; Eik R2 `43badb1f1690619710195029f9a231201e20e672`; Kime R85 `f72d3c705c4d1cc0b0e3bcb8e3b0ea8518c47740`; Egil R11 `fbddf67fec5c1cb71ffeeb4d8acf110179883aa4`; Eik R27 `4a6eed63c86499b03137879e60df7fd60fa9da17`; Egil R37 `d701cf46b2f17e0444513e5773c25a89c0fc97ca`; Kime R30 `eee74b2be4df370fb75e6a9533c1350a1583fdf1`; Eik R59 `e64bdc9aea46707d8fd1f62a5fb71eaa0f8f8686`.

## Critical boundary
No code was rerun here, no automatic all-branch duplicate manifest was generated. The comparison is based on code bodies; 'same question' does not mean exact mathematical equivalence. This pass adds new source-grounded relationships to earlier passes 1–5.
