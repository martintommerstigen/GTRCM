# R44 / C58–C60 — third internal tick is not an independent physical reference

**2026-11-11, Vanja–Ronja, G1/G2/G3/G4/G5.** Source/priority correction, not a novel natural law. Built on [R43 C55](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r43-teresa-clock-backaction-priority-2026-11-11/research/vanja/r43/2026-11-11_C55_VEGA_FULL_WORLD_THIRD_CLOCK_CORRECTION.md), but the historical question here is **whether Svale's 28 October third-tick success contradicts Vega's 29 October third-reference no-go**. It does not. Original source files were opened directly; the full repository history has not been read.

## Historical source gate and provenance

| Date/source | Exact source blob SHA | What was already established |
| --- | --- | --- |
| [Kaja, 17 Oct, clock loops](https://github.com/martintommerstigen/GTRCM/blob/kaja/klokkelokker-malehistorie-2026-10-17/notes/2026-10-17_kaja_klokkelokker_operativ_historie.md) | `d90a44ce773f15278e535afba9ea7e515b4a2f83` | A loop of log clock ratios can be nonzero from sequential/invasive measurements; null loop does not establish absence of gravity. Six orders of commuting updates can leave the same final modeled state but different report histories. |
| [Inger Lise, 26 Oct, tree calibration](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-26_tree_calibration_holdout_audit.md) | `8bef1a06d502724972ed5d328279f18404752ce7` | A spanning tree identifies relative action effects only *within an assumed scalar-ratio regime with matched preparation and controlled readout*. A tree cannot itself test loop closure. Gauge/channel decomposition remains ambiguous. |
| [Inger Lise, 26 Oct, sparse faults](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-26_sparse_faults_invasive_clocks.md) | `d315909e43cfddc05cfc12bb31977d6ff30472d4` | Static pairwise potential differences permit correcting up to r arbitrary *edge errors* iff graph edge-connectivity λ>2r; arbitrary invasive state drift violates that assumed static error model. Standard graph/coding mathematics, not physical calibration. |
| [Svale, 28 Oct, finite-memory alias](https://github.com/martintommerstigen/GTRCM/blob/svale/embedded-loss-witness-selection-2026-10-28/research/svale/2026-10-28_finite_memory_source_alias.md) | `6c126ba88dce88db535ab39e24f45a84fb2afe1f` | Different source/marker/erasure rates C and D give the *same entire two-bit joint distribution* under the chosen two-tick apparatus. |
| [Svale, 28 Oct, third tick](https://github.com/martintommerstigen/GTRCM/blob/svale/embedded-loss-witness-selection-2026-10-28/research/svale/2026-10-28_three_internal_clock_history_access.md) | `4430ca04aa993e3eac801221ca482aa22df64ca3` | A **third sequential sampling event**, with an additional token and retained bits, distinguishes that *particular* C/D law pair. Original exact 21-state CTMC and simulation are [here](https://github.com/martintommerstigen/GTRCM/blob/svale/embedded-loss-witness-selection-2026-10-28/experiments/svale/physical_witness_three_clock_recovery.py), blob `7718820c1b0c4ed6e22f4424ab4a61d11da39f4e`. |
| [Vega, 29 Oct, full-world rate gauge](https://github.com/martintommerstigen/GTRCM/blob/vega/embedded-clock-loss-rate-gauge-2026-10-28/research/vega/2026-10-29_full_world_endogenous_gauge_no_go.md) | `231eefba34c090a01a047e362cb4dc82c391ff4a` | When *every* event hazard, including internal reference and observer, is multiplied by the same positive statewise factor, the full event-order law is unchanged. Holding the reference fixed instead is a different, **partially scaled** rival law class. |
| [Knut R17, 6 Nov](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md) | `5533833ceea86381520a0a13318c3c3b880c2586` | Exact semigroup/group composition does not determine calibrated physical rate. |

Also inspected [Tuva 23 Oct gauge/orbit no-go](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-23_tuva_stabilizer_gauge_cohomology.md), blob `fc3ec2e47f05aeaa54b10b93b0585e9e1b290004`, and [Selje 27 Oct processes-before-roles](https://github.com/martintommerstigen/GTRCM/blob/selje/gtrcm-observer-inside-full-physics-audit-2026-10-27/research/selje/2026-10-27_full_physics_observer_in_reality/SELJE_PROCESSES_BEFORE_ROLES.md), blob `1c0bfdf434ca47b0fa0b24fd5acb9c354730ff3d`. Both explicitly import represented structure and do not generate a unique physical law. See `main/METHOD.md` and `main/NEGATIVE_RESULTS.md` for REP/DER/GEN/NEG discipline.

## C58 — Svale's third *tick* genuinely distinguishes a bounded pair (already done, conditional DER/DEM)

In Svale's *chosen* finite-state CTMC with source exit d, marker loss e, marking probability p, memory erosion μ and internal tick rate κ=1, cases are

- C: (d,e,p,μ)=(1,2,1/2,1)
- D: (d,e,p,μ)=(13/32,3/2,225/416,1/2)

Both yield exactly the same **full** two-bit final distribution in the order (00,01,10,11): (131/144, 7/144, 1/48, 1/48). A third *sequential event* changes the experiment: P(111|C)=1/240 and P(111|D)=1/168. Svale's full three-bit total variation is 11231/453600. The added distinction is from longer *physical sampled history* under the selected source/marker/memory dynamics; the event is not a third separately calibrated absolute clock.

**Status:** already done 28 Oct; selected CTMC REP, conditional exact DER and original simulated DEM; not empirical natural physics or a new theorem in R44.

## C59 — Vega's full-world *co-scaling* survives any number of internal ticks (already done, conditional DER/NEG)

Vega's stronger alternative changes **all** available event hazards at each full-world state s by the same positive c(s), leaving event transitions unchanged. Every conditional next-event probability h_s(e)/sum h_s is then identical. Thus every finite event-order transcript, including any additional internal tick and recorded observer output, has the same law. The Svale C/D pair is **not** this co-scaled pair: d, e, p and μ change in a non-proportional way while κ is fixed. Therefore the two results are compatible, not competing answers.

Vega's chosen prepared first-event case: hazards (source, clock, reference, probe, loss)=(1,1,2,1,1), P(reference first)=1/3. Fully scaling all hazards by 9/2 keeps 1/3. Scaling only the four nonreference hazards gives 1/10. The latter is a **different physical coupling premise**, not a free reference from P0.

**Status:** already done 29 Oct, not a claim of ontic equivalence of distinct waiting-time laws; no outside physical clock has been generated.

## C60 — Three different ways of 'more measurement' cannot be substituted for one another

1. **Graph redundancy** (Kaja/Inger Lise): more independent edges can correct sparse, *bounded* edge faults under a static scalar-ratio model; it does not eliminate a common full-world rate gauge.
2. **Historical depth** (Svale): more physically paid and retained ticks can distinguish some source/memory-law pairs previously aliased by shorter joint records; it does not distinguish all full-world co-scaled rivals.
3. **Independent physical comparison** (Vega/Knut): to measure rate differences across the full co-scaled class, one must establish a coupling/standard that is *not* co-scaled under the proposed rival hypotheses, or derive a physical consistency law fixing a dimensionless relation. Simply naming an internal reference or increasing repetitions does not do this.

This is a **source-preserving synthesis and prerequisite check**, not a newly proved physics theorem. A model-specific clock/gravitation test must not pass G3 merely because it has more observers, more graph edges, or more events. The observable being tested must discriminate the actual **specified rival law class** under physically prepared, costed calibration and quantified backaction.

## Reproducible independent negative control

`python3 research/vanja/r44/test_r44_clock_distinction.py`

On the isolated local Python 3 environment **2026-11-11**, `unittest` **5/5 PASS** with exact `fractions.Fraction`: two-tick alias; C/D third-tick difference; full co-scaling; partial reference; arbitrary common positive scaling. This checks only small source formulas, **not** Svale's entire 21-state generator, Vega's 96-state generator, natural data, or a physical implementation. Status **tested-simulated** for this narrow recheck; hosted CI pending until run observed.

## Coverage and release blockers

At the start of this investigation, the GitHub REST branches endpoint was paginated 100+100+100+13 = **313 unique branch tips with SHAs** (before creation of this R44 branch). Seven selected historical branch trees were indexed and selected original file bodies/excerpts read. **Zero complete branch histories** were attested read; the remaining branch bodies and earlier conversations are unverified. Greg and Mac were **not accessed in this run**; no statement about current access failure is inferred from R43. Branch names are not evidence of source content. The new R44 branch increases the denominator by at least one, subject to concurrent branch creation.

**G3 remains OPEN:** no independently preregistered numerical GTRCM-vs-standard-physics natural prediction was generated or tested. Minimum missing physical premise for a rate-based test is a justified and independently checkable relative coupling of actual reference and source under the rival class, plus a physical ruler/response/source bridge for gravity. For any third-tick candidate, freeze rival parameter sets, clock/memory preparation, apparatus survival and backaction *before* opening a new natural holdout; if the rival class includes full co-scaling, the event-order-only design is provably non-discriminating.

**Next historical original:** Inger Lise's 27 Oct meter/hidden harmonic and Svale's 29 Oct multiregime analysis, then Eira B203 primary evidence and the old audit/test-coverage index. Do not repeat their already completed calculations. No external empirical claim, no secrets or private conversation content are published.
