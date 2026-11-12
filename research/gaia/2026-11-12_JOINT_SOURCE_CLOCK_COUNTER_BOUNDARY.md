# Narrow source-return: a clock tree can coexist with a history-carrying joint-contact cycle

**12 November 2026 — evidence categories:** source-inspected prior work; exact finite **REP/DEM/conditional DER**; NO GTRCM-GEN, no nature data, no physical event-indexing or energy/reset proof.

## 1. What was checked before attempting this

The user asked us to find a question we did **not** already investigate. The first likely proposals were rejected as repetitions after a fresh GitHub search:

- The main [canonical P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [research branch guide](https://github.com/martintommerstigen/GTRCM/blob/main/RESEARCH_BRANCH_GUIDE.md), [repeated-question map](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_REPEATED_QUESTION_MAP.md), [verified prior-work handoff](https://github.com/martintommerstigen/GTRCM/blob/main/research/audit/2026-11-11_VERIFIED_PRIOR_WORK_HANDOFF.md) and [negative-results register](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) already address many variants of physical law, event choice, calibrated clocks, observable histories, and source identity.
- [Teresa, 14 October: four count observables and an invasive probe](https://github.com/martintommerstigen/GTRCM/blob/teresa/dwell-operational-probes-2026-10-14/research/teresa/2026-10-14_dwell_operational_probes/2026-10-14_four_counts_and_invasive_probe.md) distinguishes steps/cycles/exits/references; not a new invention.
- [Kaja, 17 October: measured clock loops and order effects](https://github.com/martintommerstigen/GTRCM/blob/kaja/klokkelokker-malehistorie-2026-10-17/notes/2026-10-17_kaja_klokkelokker_operativ_historie.md) already studies clock-loop holonomy, six probing orders, same endpoint/different observable records and the impossibility of diagnosing closure solely on a tree.
- [Andreas PR #34](https://github.com/martintommerstigen/GTRCM/pull/34) already formalizes holonomy and gauge equivalence on K3,3, distinct from a physical clock counter; [Vanja R35/PR #89](https://github.com/martintommerstigen/GTRCM/pull/89) correctly cites older Eira/Vera/Teresa/Kaja priority.
- [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11) already establishes bidirectionally coupled internal meter models with free physical conductances and clock-law aliases.
- [R74V PR #141](https://github.com/martintommerstigen/GTRCM/pull/141) defines the *actual* 90-state reversible coupled source/clock/ready/flag A/B generators, with exact common equilibrium and rate-dependent finite-time readout.
- [R75V PR #142](https://github.com/martintommerstigen/GTRCM/pull/142) already computes the first/second/third internal clock-event-indexed A/B readout, but uses a mathematical n-th event oracle.
- [R76V PR #143](https://github.com/martintommerstigen/GTRCM/pull/143), original [C236–C243 source](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r76v-tree-clock-counter-2026-11-12/research/vanja/r76v/2026-11-12_R76V_C235_C243_TREE_CLOCK_COUNTER_OBSTRUCTION.md), already **proves** that a finite reversible recorder using fixed edge maps \`F_{c→d}\` on the **clock's tree** must be endpoint-only. It also **already tests** a positive triangle-cycle recorder, and lifts a clock-edge-only counter to the unchanged R74V rates, obtaining four conserved 90-state sectors. **Those questions are closed at their stated assumptions and not reexamined as new here.**

GitHub inventory was paginated over the currently visible branches (349 GTRCM, 83 Baton at check time), and relevant recent PR titles/source bodies were searched; branch names alone were not treated as content reads. This is **not a claim to have examined all contents of all branches**, and no universal novelty assertion is warranted. Source/code search on the default branch does not index unmerged draft bodies; this note uses the explicit R74–R76 original refs instead.

## 2. Narrow difference not tested in the nearest prior work

**Can a reversible recorder acquire a path-dependent trace while the *clock variable itself still has a tree topology*, if the recorder's clock-edge update is conditioned by a second physical coordinate and the unchanged original coupled source–clock dynamics supplies joint cycles?**

R76V C236 forbids dependence of \`F_{c→d}\` on the source, port or flag. We relax **only** that constraint. The new lifted update is

\[
  (k,c,m) \xrightarrow{\ c\to d\ } (k,d,m\oplus [k=1]).
\]

The inverse clock move at the same \`k\` applies the same bit-flip, hence is microscopically reversible. Source transitions leave \`m\` fixed. The clock graph is still an interval, but the **joint \`(k,c)\` graph has square cycles**. This is known holonomy mathematics in a new, specifically bounded source–clock control; not a new general graph theorem or an original concept of physical memory.

## 3. Eight-state exact control

Choose two-source-state \`k∈{0,1}\`, a two-clock-state \`c∈{0,1}\` and one memory bit \`m∈{0,1}\`. Each \`k\` flip is symmetric rate 1. Each \`c\` flip is symmetric rate 1 and toggles \`m\` **only when \`k=1\`**. All eight states are reachable, the stationary distribution is uniform 1/8, and every transition satisfies exact detailed balance. No new clock-only transition or external drive is needed in this selected model. Preparation at \`(0,0,0)\` is **assumed**, not derived.

At each mathematically specified next \`c\` hop, the two-state source has exact transition probabilities \`P(k'=k)=2/3\`, \`P(k'≠k)=1/3\`, obtained by a geometric race between the two unit-rate flips. The clock edge updates the bit conditional on \`k'\`. Therefore:

| Event-indexed readout | Exact \`P(m=1)\` |
|---|---:|
| after first \`c\` hop | 1/3 |
| after third \`c\` hop | 4/9 |
| difference | 1/9 |

The clock coordinate is \`c=1\` at **both** odd indices. The auxiliary bit has become statistically sensitive to source–clock history, even though the projected clock is a tree. It cannot determine the event index perfectly: both readouts can yield either bit. An external analyst is still choosing which n-th hop to sample. Calling this a self-contained physical n-counter would be FALSE.

Controls: when the bit toggles identically on *every* clock edge (R76V-like source-blind map), odd events all leave \`m=1\`, so first and third are indistinguishable. When source transitions are disabled, \`k=0\` throughout and the context-sensitive bit never flips. Both are negative controls against an invented result.

## 4. Extension on the **exact original R74V 90-state A/B dynamics**

Import \`experiments/vanja/r74v/reversible_flag.py\` **unchanged** from the R76V stacked source. Lift each original state \`(k,c,d,w)\` to \`((k,c,d,w),m)\` with two values of \`m\`. For either A or B generator:

- A \`c\` edge when \`k=1\` toggles \`m\`; any other edge leaves \`m\` unchanged.
- All rates stay exactly equal to R74V's original rates when marginalized over the bit; thus the original 90-state dynamics is preserved.
- The exact stationary weight for a lifted state is \`π_R74(k,c,d,w)/2\`; microscopic detailed balance follows edge by edge from R74V's original exact detailed balance.
- Unlike R76V's four disconnected clock-edge-only sectors, the new **180-state lift is connected** because a square in the already-present \`k,c\` graph changes the bit while returning to the same base state. No new \`c=2→0\` edge is added.

For an explicit positive-rate path, fix \`d=w=0\`. Start at \`(k,c)=(0,0)\`. A direct \`c:0→1\` ends at \`(0,1,m=0)\`, after **one clock hop**. The allowed detour

\[
  (0,0)\to(0,1)\to(1,1)\to(1,0)\to(0,0)\to(0,1)
\]

ends at the **same R74V base state after three c-hops** but has \`m=1\`. This is a concrete counterexample to the **overgeneralized** statement “a tree-clock can never be part of a reversible history recorder.” It does **not** contradict the actual R76V theorem, which disallows k-conditioned updates.

## 4b. Additional source-specific readout on the *unchanged* original R74V A/B rates

The first/third hop marginal distinction is not limited to the symmetric eight-state toy. A separately coded sparse next-clock-event absorbing-jump propagation on the **180-state lift** of the original R74V generators gives the following **numerical DEM**:

| Original R74V variant | After c-hop #1: \`P(m=1)\` | After c-hop #2 | After c-hop #3 | #3 − #1 |
|---|---:|---:|---:|---:|
| A | 0.34085854510033 | 0.38981241077594 | 0.42806701750117 | +0.08720847240084 |
| B | 0.42683818305538 | 0.41108659304635 | 0.45286215716767 | +0.02602397411229 |

Code: \`experiments/gaia/joint_r74_clock_marginals_2026_11_12.py\`. It imports the **same exact rational R74V generator** and uses its rate ratios to propagate only until the next internal clock transition, with no externally chosen continuous time threshold. For each step the remaining unabsorbed probability was below \`1e-13\`, and total probability was within \`1e-10\` of one. The convergence bound is on *unabsorbed mass* only; the reported decimals are **not rigorous interval certificates for floating-point roundoff**. The test makes no appeal to physical n-counting, natural data or an independently realized reader.

These two distinct source laws produce different auxiliary memory distributions, but **neither produces a unique decoded clock-event number**. Both signs of the difference (#3 minus #1) are positive here; this auxiliary bit does NOT reproduce R75V's separate R-flag sign inversion. No calibrated natural law is selected.

## 5. Strict limitations and next falsifier

This construction makes no claim that the universe uses these rates, that the memory bit is free to initialize or reset, that energy accounting is closed, that an observer can select the third event without another clock/counter, or that a single memory reading identifies how many hops occurred. The bit changes on selected transitions but **does not feed back into R74V**, so the observer–system boundary P6 remains only partly represented. \`Q_A/Q_B\` remain chosen REP laws, not GTRCM consequences.

The meaningful next falsifier is **not another bare cycle or counter**: introduce a finite physical reader and reset with energy/backaction, and test whether the small \`1/9\` sensitivity persists when the reader is part of the joint dynamics. Before calling that experiment new, inspect R67–R74 finite-reader and clock-gate work again, and distinguish the actual operational observable from mathematical n-index selection. A full raw-data physical discrimination has NOT occurred.

## 6. Reproducibility

\`python3 -m unittest -v experiments.gaia.joint_source_clock_counter_2026_11_12\`

The self-contained eight-state exact controls and the R74V 180-state lifts use only Python's standard library. The separate numerical next-clock-event readout also uses only Python's standard library. A separate CI workflow checks compilation and all controls. Preserve full test and CI outcome, rather than claiming success from code presence.

**Status: question newly isolated against nearest cited originals, model-level answer if tests pass; not a first discovery of holonomy, not a derived physical law. Bevar pilene.**
