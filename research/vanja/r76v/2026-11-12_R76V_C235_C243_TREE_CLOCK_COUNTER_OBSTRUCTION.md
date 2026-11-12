# GTRCM R76V / C235–C243 — reversible clock counting: tree obstruction and cycle control

**2026-11-12 · ONT/REP/DER-known/DEM/NEG/OPEN; NOT GEN.** Stacked on [R75V / PR #142](https://github.com/martintommerstigen/GTRCM/pull/142). No physical experiment, no new natural law. `main` and `CORE.md` remain unchanged.

## C235 — return to the earlier question before adding another model

[Martin's canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) requires that the observer's own operative consequences be part of the physical description (P6), that history not be reified into an existing container (P7), and that event order not be silently equated with duration (P8). P1a does **not** require memory. [R75V](https://github.com/martintommerstigen/GTRCM/pull/142) computes the reversible 90-state source/clock/gate/flag system at the first, second and third *mathematically counted* c-hops, finding A/B differences +0.003263136092, +0.000413655778 and -0.001241289180. But its physical c-coordinate has only states 0,1,2; it does not retain n.

Prior source priority: [Teresa's 14 Oct four-count and cycle-only correction](https://github.com/martintommerstigen/GTRCM/blob/8dcd15c4d18968639662bc17f70108ec7ff37f8e/research/teresa/2026-10-14_dwell_operational_probes/2026-10-14_four_counts_and_invasive_probe.md) already distinguished internal steps, cycles, exits and references. [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11) already established stronger embedded-clock kinetic and scaling aliases. [R69V / PR #135](https://github.com/martintommerstigen/GTRCM/pull/135) already treated finite conservative recurrence. [Repeated-question audit](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_REPEATED_QUESTION_MAP.md) warns that observer, clock and law-selection questions have been attempted many times. **This is a narrow new check of R75V's specific missing counter, not a claimed first discovery of graph holonomy or physical memory.**

## C236 — exact question and additional assumptions

Can one add a *passive, edge-only, microscopically reversible* finite counter to R75V's c-clock, without an independent energy source, new counter-only transitions or dependence on k,d,w, and thereby physically distinguish the first from the third clock hop?

Extra REP assumptions, NOT derived from P0:
1. Clock events are nearest-neighbor transitions on the undirected path graph 0--1--2 (as in the imported R74V rates).
2. A clock edge c→d updates finite memory m∈M by a deterministic bijection F_cd. No other transition changes m. The map depends only on the oriented clock edge, not on the trajectory, other R74V coordinates, elapsed time or external agent.
3. Microscopic edge reversibility is imposed as F_dc = F_cd^{-1}, so a reverse clock jump reverses the memory update. If the lifted transition rates are symmetric, the lifted Markov chain can also satisfy detailed balance.

These restrictions are strong. They define the theorem's scope; they do **not** say every physical counter must obey them.

## C237 — tree transport theorem (standard graph mathematics)

Fix root 0. For each clock vertex c let G_c:M→M be the composition of F maps along the unique path from 0 to c; G_0=id. For any clock walk P from vertex a to b on a tree, every backtrack edge pair contributes F_dc F_cd=id. Removing such pairs leaves the unique simple path. Consequently

[
\boxed{F_P = G_b\circ G_a^{-1}.}
]

Thus the final counter state depends only on the initial memory and the clock's endpoints, not on how many clock hops occurred. In particular, from initial (c,m)=(0,m_0):

[
F_{0\to1}(m_0)
=F_{0\to1\to0\to1}(m_0)
=F_{0\to1\to2\to1}(m_0).
]

**NEG, conditional:** this counter alone cannot distinguish the first c-hop from the third c-hop in R75V. This does NOT imply that the *full* (k,c,d,w) state distributions at those events coincide; R75V's original conditional contrast remains mathematically correct.

## C238 — why a naive modulo-four hop counter is not an equilibrium reversible recorder

Suppose every clock hop, including the reverse of a previous hop, updates m→m+1 mod 4. Then (0,0)→(1,1) is allowed, but the reverse (1,1)→(0,0) is absent: the next reverse clock hop would instead reach (0,2). For any full-support equilibrium distribution, detailed balance would require both rates to be positive whenever one is positive. Therefore the naive four-state incrementer violates detailed balance.

A two-state parity flip is an exception because +1=-1 modulo 2; it can be reversible, but after one and three hops it reads the same parity. This is a limitation of this proposed passive update, not a universal thermodynamic impossibility of finite counting. Directed, driven, noisy, feedback-controlled or history-dependent counters require explicit additional physics.

## C239 — positive boundary control: a clock *cycle* can preserve signed winding reversibly

Change the **assumed clock topology** to a triangle 0--1--2--0. Use four memory states, identity updates on 0↔1 and 1↔2, +1 mod 4 on 2→0 and -1 mod 4 on 0→2. Every edge has its inverse. With symmetric unit transition rates, the lifted 12-state Markov chain obeys detailed balance with uniform equilibrium.

Starting at (0,0), the empty clock path ends at (0,0), but the clockwise cycle 0→1→2→0 ends at (0,1); the reverse cycle ends at (0,3). A clockwise and then counterclockwise circuit returns to (0,0).

This **constructive DER/DEM** shows that reversible physical transport can preserve *signed winding information* transiently when the clock-contact graph has a cycle. It is NOT a monotonic count of all hops and NOT an irreversible memory. The triangle is a newly assumed contact topology, not derived from P0 or present in R74V.

## C240 — tests, exact finite enumeration

- `experiments/vanja/r76v/reversible_clock_counter.py`: exhausts all 24²=576 pairs of four-state edge permutations, all walks from 0 of length at most six, and every initial counter state; verifies endpoint-only dependence. Negative controls check invalid paths, naive four-state incrementer breaking detailed balance, parity, and reciprocal reversible lifts.
- `experiments/vanja/r76v/cycle_holonomy_control.py`: constructive nontrivial winding, reverse winding cancellation, reciprocal edges, and exact detailed balance on a 12-state cycle lift.

**Local isolated Python execution on 12 Nov 2026: 6/6 + 3/3 + 2/2 tests PASS.** Enumeration verifies small instances, not the general theorem; C237 supplies the mathematical proof. Hosted CI is a separate status and must not be inferred from local tests.


### Exact R74V lift, not merely a symmetric clock toy

`experiments/vanja/r76v/lift_r74_counter_control.py` imports the **unchanged R74V rates and stationary distribution**, and lifts all 90 original states to 360 states by adding a four-state edge counter. Every non-clock transition leaves m fixed; every clock transition uses the corresponding invertible edge map. For both A and B, the lifted chain satisfies detailed balance with stationary weights `pi_R74(k,c,d,w)/4`.

More strongly, the label `q=G_c^{-1}(m)` is conserved on **every** lifted transition, including changes in k,d,w. The lift therefore decomposes into four disconnected 90-state sectors, each isomorphic to the original R74V chain. This counter introduces no independent event-history degree of freedom at all: it is a clock-dependent relabeling plus a conserved preparation label. The exact 360-state checks pass 2/2 locally. No claim that a real counter has this passive structure.

## C241 — what the physical observer must now supply

To *physically* distinguish R75V's first and third event, the proposed instrument must depart from at least one C236 assumption: add a genuinely new internal state/process, condition updates on additional physical coordinates, introduce non-equilibrium preparation/fuel, allow stochastic feedback, or alter the clock-contact topology. Any such addition changes the full generator and must be checked for energy exchange, backaction, readout, reset, and loss of the earlier A/B sign contrast. The original R75V mathematical stopping rule cannot be relabeled a physical detector.

## C242 — falsifier and limits

The narrow theorem would be falsified by an explicit deterministic edge-only recorder on the **same 0--1--2 tree**, satisfying F_dc=F_cd^{-1}, that distinguishes the walks 0→1 and 0→1→0→1 from the same initial m. The inverse relation makes that impossible. If a purported counter succeeds, inspect which assumption it changed.

The result does not derive the graph, bijections, microreversibility, energy, rate, quantum mechanics, space-time, gravity, temperature, or physical selection of A versus B from GTRCM. A full Hamiltonian implementation of the cycle recorder, and an independent nature measurement, remain OPEN.

## C243 — conclusion

R75V's event-indexed distinction is a legitimate mathematical observable, but not automatically a physically available record. On its actual three-state **tree clock**, a reversible edge-only counter has trivial closed-walk transport; it cannot turn first-versus-third into a stored distinction. On a **cycle**, reversible transport can encode signed winding without a fundamental arrow of time. This exposes a concrete design choice for the next fully embedded apparatus rather than producing another assumed measurement rule.

**G3 OPEN. No GTRCM-GEN. No claim of universal originality. Preserve the negative results and historical priority.**
