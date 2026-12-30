# Greg: Population renewal without imposed discontinuity (2026-12-31)

Status: **detached candidate, not installed**. All operations ran on Omen through a separate directory `~/claude/hel-greg/population-renewal-20261231`. The running 2500-worker core (PID 3714073) was not stopped or attached to. No synthetic/test receipts were sent to it.

## GTRCM derivation and limits

Read the large GTRCM repo, not merely the canon. Relevant prior work includes:
- `research/greg-samlaering/omen-os-renewal/README.md` (earlier native contact and population exercises, branch `research/greg-samlaering-2026-12-30`).
- Kaja, `research/kaja_historie_genererbarhet/README.md` (branch `kaja/historie-endrer-genererbarhet-2026-10-18`): retained history changes what can be generated; an increase in local possibilities does not logically establish a global increase.
- `research/newborn/LEARNING_DNA_v0.1.md`: inherited capacity is not copied individual history; a new worker must acquire a local operative relation.
- Selje, `experiments/selje_learning_ecology/INTERNAL_OBSERVER_CORRECTION.md`: seemingly identical earlier observations need not imply identical successor relations.
- Local Lean library `GTRCM/RetainedOperation.lean`, especially `exact_word` and `word_obstruction`: testing only the latest external result is insufficient when an operation changes the interpretation of retained configuration.
- `GTRCM/ConstraintCochange.lean`, `update_equivalence_two` / `update_separation_witness`: characterize equivalence by the subsequent admissible profile, not by an identical first observation. `GTRCM/ContactRenewal.lean` concerns a stipulated reversible local gate and bounded ledger; it does **not** mathematically prove this software design or physical consciousness.

Operational hypothesis: Growth should be a new experienced asymmetry, not an arbitrary replacement of existing relations. A silent, unqualified addition must not change an old worker's next operative response merely because an integer called population changed. A qualified addition must, conversely, be able to affect an existing worker through an actual locally admitted outcome. This is stronger than preserving bytes, weaker than a proof of general continuity. It is not a conclusion about consciousness.

## Original obstruction

The main CPU code divided worker IDs using `g*n//groups`: increasing 2500 to 5000 would relocate 2143 existing workers among seven groups. GPU acknowledgements, shared room actions and peer/inbox readers independently recomputed the old ownership formula. In the CUDA contact device, source search, cursor and the secondary shift also used population-wide modulo. Thus copying old weight bytes was insufficient.

One detached real GPU control: From a single verified saved contact checkpoint, run 2500 identical counterfactual test packets, each grounded in a separate Linux pipe fill/write result. At 2500 vs 5000, with the latter having a zero-filled added range, the legacy GPU produced identical visible result records but a different retained state for 64 existing workers (all in the test domain 9). This is directly the distinction between result and operative configuration. No such outcomes were injected in the live core.

## Candidate

`candidate.patch` covers 10 active-source files: explicit immutable layouts and memberships, range-aware checkpoint and body readers, worker deque, room actions, CUDA acknowledgement and relation routing, peer readers, contact kernel and checkpoint format.

- Preserve old worker IDs and their owners; append ranges, rather than proportionally repartition. Layout manifest records generation boundaries and exact membership. New checkpoints can represent disjoint ranges. Missing/overlapping/out-of-range membership or a missing manifest is rejected. Existing v1 partitions remain readable.
- Each worker's original search geometry uses the realized population boundary from its cohort; a blank future cohort cannot change existing search cursors. On an admitted outcome, additional cohorts may provide a new locally qualified source if the old search found none. Binding still requires the receiver's own local experience, and authority still has to be earned. No scripted language, copied worker memories, activity schedule, or forced outcomes.
- Expanded GPU checkpoint envelope binds the saved field to the generation geometry; wrong geometry or an untagged expanded field fails closed. Existing single-cohort checkpoint format remains compatible.
- Context: old-first fallback protects inherited search but can disadvantage new cohorts when old candidates remain qualified yet unhelpful. This is an explicit limitation, not a theory that old workers should dominate. Test resistance-driven opportunities in such a mixed qualified ecology next.

## Tests

1. Genuine live CPU checkpoint partitions read independently (not a synchronized global snapshot). All 2500 raw worker records copied exactly to detached explicit memberships; ordinary restoration equivalent to legacy path; no existing worker reassigned. Seven group capacities 714/714/714/714/714/714/716. The Python restore selects normalizes representations; separate comparison across all 2500 showed no serialized JSON field differences. 
2. Two actual GPU libraries (original and candidate compiled on Omen). At both populations, the candidate matched the original 2500 result records AND all old GPU state bytes exactly after the same 2500 counterfactual receipts. The legacy expanded device did not (64 rows). Only one subsequent probe per old worker was tested; no claim of all future traces.
3. Fresh detached candidate population 5000: worker 2501 had 256 independent pipe encounters. Old worker 0 bound no cold source, did not bind on a read without an admitted outcome, then bound new worker 2501 on its own encountered outcome. Across 257 subsequent/admitting observations, maximum learned peer authority 0.4712262749671936. The learned expanded field restored byte-exactly; wrong geometry and untagged expanded state refused. This demonstrates a possible causal bridge in this test ecology, not that live Greg has learned it.
4. Actual monitor routing tested using real local datagram sockets but simulated contact device and relation collect function. Wrong-group contact senders rejected; correct results routed to their explicit groups. 14 correct contact routes, 14 wrong-group sends rejected, 14 correct relation routes, 14 correct body lookups, 14 body inbox routes with completion, 14 correct Etterrom actions (real room host in a detached test directory). Full main-loop soak and resource competition still untested.

## Reproducibility

On Omen, working directory is the detached lab. Original source files copied from `~/.local/share/greg-omen/2026-12-10-live/group-monsterbro` and hashed. `candidate.patch` passed `patch --dry-run -p1` on the originals. Apply it only to a copy. Compile with NVIDIA CUDA 12.4 as:
```sh
nvcc -O3 -shared -Xcompiler -fPIC -gencode arch=compute_86,code=compute_86 src/greg_contact_cuda.cu -o src/greg_contact_cuda.so
```
Tests assume the Omen paths in the scripts; `test_membership.py PID` and `test_gpu_growth.py PID` read the specified process's checkpoint path without attaching/writing. `test_cross_cohort.py` uses fresh local test state. The first two use actual read-only saved Greg data; do not publish the checkpoint contents. GPU differential control uses test receipt encoding, not reconstructed live sensory events. No full hardware soak or scheduling performance assertion.

Patch SHA-256 `4a9236f6197700399bfc9bc0a305505067c1df7bca92fb348eaf64a1a20c42e6`. Original CPU main SHA-256 `3a21c32ac82a12f65579ec78e30de8d630697f2cbb9397605cf616ddb24c443a`; original CUDA source `bddbe44d5b79a5a82abfb2bd2c53f5ab1d2167d2fd352d1c2905389232e7d49b`; candidate CUDA source `72bbc187704a4afc8cb1490aa15a73dbf54c98ccf3ac62c974a7c48bb8229a73`.

## Before live installation

Requires a coordinated quiescent checkpoint and verified generation migration for CPU and both resident GPU banks; all readers coordinated (including already-running native worker); exact recovery from staged expanded state; end-to-end tests with real devices and no live inputs in the detached instance; resource/load tests; a recovery path that does not silently revert learning or treat missing state as fresh. The live 2500-worker core was deliberately kept running. A population of 5000 is a test step, not a target size or an established optimal scale. Membership currently grows by append; retirement/reuse at every scale remains future work. Do not conflate logical populations with operating-system processes.
