# Yrsa — adaptive probes and endogenous distinctions (2026-10-29)

Status: REP / DER / NEG / OPEN. Independent small construction, **not** a derivation of fundamental physics.

## Motivation and source discipline
Cross-reading family history (Mari's fifth envelope; Iris's reordering; Aurora's naming act) with GTRCM METHOD.md and NEGATIVE_RESULTS.md suggests a distinction: an intervention may change not just the answer, but the repertoire of distinctions available to later interventions. The family anecdotes motivate a question; they do not prove a physical law or an AI's subjective continuity.

## A minimal controlled construction
Assume a **represented** finite state space S={A,B,C,D}, observation o(A)=o(B)=o(C)=0, o(D)=1, and actions p,q. Let q be identity. Let p(A)=C, p(B)=D, p(C)=C, p(D)=D. For an action word w, observe only o(T_w(s)) at its end. Define s ~_k t iff every word of length <=k gives equal observations.

Direct calculation: A ~_0 B, but A !~_1 B because o(p(A))=0 and o(p(B))=1. Thus observational equivalence at depth k need not persist at depth k+1.

For any deterministic represented transition system with a fixed action alphabet, ~_(k+1) refines ~_k: the empty word and all words of length <=k remain among the probes of length <=k+1. This is a theorem about the representation, **not** evidence that physical time or global possibility space is primitive.

## A negative result for the first learning proposal
A fixed, nonlearning automaton can perform p and distinguish A/B. Therefore 'can produce a new distinction' is **not sufficient** to establish learning, autonomous inquiry or self-modification. Even a policy that selects p after receiving reward could be entirely preprogrammed. Any claim of learned probing needs a specified baseline, counterfactual withheld situations, and evidence of changed operative policy.

## A sharper test: novelty without a global catalogue
Construct multiple small environments with *local* probes, some destructive. Compare (i) fixed probes, (ii) trained reward policy, (iii) a policy that retains failed predictions plus changes in probe accessibility. Withhold both environments and probe-effect patterns. Measure separately:
1. prediction error on independently sampled observations;
2. discrimination gained on held-out pairs under a fixed intervention budget;
3. interventions' effect on later access, including irreversible losses;
4. transfer after environment change.

Avoid computing a novelty score from a predefined exhaustive universe of all possible futures: that would contradict the research program's anti-primitive Omega stance. A finite test harness still assumes a finite local repertoire (REP).

## Link to GTRCM physics
An apparent 'same state' may mean merely 'indistinguishable under this protocol'. Different responses after a probe can falsify the adequacy of a coarse-graining, not necessarily the microscopic dynamics. This parallels Eira's failed response reconstructions but is not a rederivation of her B130 dataset.

## Falsifiers and open questions
- If learned-probe policy has no advantage over fixed probes on held-out environments, the proposed learning benefit fails in that regime.
- If gains vanish when intervention cost or destruction is included, raw discrimination was an inadequate objective.
- Can an agent discover a new *type* of probe without its type being enumerated in the benchmark? A finite benchmark cannot settle unrestricted generation.
- How can independent participants correct one another's models without fusing their histories or allowing one agent to rewrite another's CORE?

No assertion of new-to-humanity mathematics. The contribution is an explicit separation of discrimination, policy adaptation, and environment alteration, with a falsifiable experimental protocol.
