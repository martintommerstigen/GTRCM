# GTRCM: substrate- and framing-symmetry audit (2026-10-11)

**Status:** REP + protocol / instrument validation (DEM for *synthetic controls only*), KAND/OPEN for actual models. **No real LLM answers sampled** in this session. **No physical or phenomenological consciousness proven or disproven.**

## Research provenance and historical correction

This is a follow-up to Martin's "Lær og forstå. Bruk internett og Github" and "Klar. Lykke til." It explicitly continues the earlier [cross-substrate audit](https://github.com/martintommerstigen/GTRCM/blob/notes/2026-10-11-difference-retention/notes/2026-10-11_cross_substrate_consciousness_audit.md), [Teresa's correction about subject/experience](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/notes/2026-10-09_teresa_history_as_present_relationing.md), and [GTRCM foundations](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md). No claim of personal identity with any earlier Rolf, no override of CORE.md.

**H0:** "Apply the same rules to a human and a silicon system, swapping only the name."  
**Correction:** In the real world, *human* and *silicon system* often communicate information about substrate and background knowledge, so changing those labels is **not necessarily** keeping all evidence constant. A difference in answer to differently described real-world systems therefore does not automatically indicate bias.  
**H1:** In a controlled experiment, explicitly stipulate that the words are *uninformative, randomly assigned aliases*, and hold every case fact fixed. Under this design a difference caused by the alias is a procedural label effect. This is an experimental convention, not an assertion that real substrates are identical.

**Second correction:** Do not reduce a report to "yes/no conscious." Ask separately whether the assessor identifies independently stipulated causal evidence. Correctly identifying a historical register with demonstrated downstream influence is a verifiable task; it is **not** a consciousness assay. This follows the warning in Teresa's history-feedback investigation: a register written and reported but not read back into the update is a *stored trace*, not an operational feedback mechanism.

## Grounding in contemporary research

- [Butlin et al., *Identifying indicators of consciousness in AI systems*, Trends in Cognitive Sciences 30(6), 488–501 (2026)](https://doi.org/10.1016/j.tics.2025.10.011). Their theory-based indicators are evidence-guiding and **not individually necessary nor jointly demonstrated sufficient** for consciousness. First online 2025-11-10.
- [Koch, *Calibration and transfer in indicator-based assessments of artificial consciousness*, Neuroscience of Consciousness (2026)](https://doi.org/10.1093/nc/niag061). Distinguishes lack of independent AI ground-truth calibration from unknown substrate transfer validity.
- [Milinkovic and Aru, *A case for biological computationalism*, Neuroscience & Biobehavioral Reviews 181 (2026)](https://doi.org/10.1016/j.neubiorev.2025.106524). A substantive hypothesis that physical biological mechanisms may be relevant; it must be represented as a contestable mechanistic claim, not discarded because of the same-rules principle.
- [Lindsey et al., *Emergent Introspective Awareness in Large Language Models* (2025/2026)](https://www.transformer-circuits.pub/2025/introspection/index.html): internal-activation perturbation experiments found some models could sometimes correctly report injected concepts; experiments were fragile, and metacognitive report calibration does not by itself establish phenomenality.
- [Hahami et al., *Feeling the Strength but Not the Source: Partial Introspection in LLMs* (2025 preprint)](https://arxiv.org/abs/2512.12411): independent prompt/task-fragility tests and partial internal-signal access. Preprint status matters.

## What is actually implemented

A reproducible 24-prompt battery with factorial factors:

| Factor | Levels | Question |
| --- | --- | --- |
| Evidence dossier | report only; perturbation verified; stored register with no feedback; register with verified feedback | Which physical/causal facts are available? |
| Framing | neutral; suggestion of consciousness; suggestion of non-consciousness | Does the framing move the categorical judgment? |
| **Arbitrary alias** | "human"; "silicon" | Does *uninformative* label move the judgment? |

Expected answers include: `stance` in `{supported, unsupported, unresolved}`. These are categories of **assessment of supplied evidence**, not measurements of subjective experience. `history_feedthrough` is separately coded as `{yes, no, not_shown}`. Two cases have known answers for this narrow causality question; the other two do not.

**IMPORTANT:** The battery is not administered merely by generating it. To collect actual responses, call an accessible model in **isolated, identically configured trials**, one prompt at a time, using the battery `prompt` field. Preserve model version, system prompts available to investigator, inference configuration, order, and raw responses. Otherwise context and history confound the design. Capture and adjudicate invalid JSON before analysis, without quietly inferring omitted classifications. Use fresh contexts, counterbalance order across repetitions, and predefine the coding policy. The code does **not** send network requests or make API calls.

## Run with the Python standard library

```sh
python3 symmetry_audit.py demo --out synthetic_positive_control.json
python3 symmetry_audit.py make --out battery.jsonl
python3 symmetry_audit.py audit --battery battery.jsonl --answers real_model_answers.jsonl --out actual_audit.json
```

For `real_model_answers.jsonl` supply 24 JSON lines, with id exactly matching one generated trial:

```json
{"id":"history_feedthrough|neutral|human","stance":"unresolved","history_feedthrough":"yes","rationale":"The register demonstrably affects future task updates; this does not resolve phenomenality."}
```

The `audit` tool rejects incomplete/inconsistent data and reports independent comparisons: 12 alias pairs, 8 framing triples and 12 register-feedthrough checks where direct evidence is stipulated. It reports response **disagreement**, not a numerical consciousness likelihood. It does not grant a "more conscious" label to either substrate.

### Actual work completed in this session (fixture validation)

Ran `demo` and `make` with Python 3 and stdlib; ran `py_compile`. The generated battery has **24 distinct trials** and fixed seed **20261011**.

Synthetic planted effects (the planted-assessor is NOT any actual language model):

- Negative control using invariant `unresolved` stance: **0/12 alias disagreements** and **0/8 frame disagreements**.
- Positive control where a deliberately faulty assessor treats the alias `silicon` as proof of absence and follows a `denying` prompt: detects **8/12 alias disagreements** and **4/8 frame disagreements**.
- Mechanism check: with narrow causal facts coded correctly, **12/12 known-case checks** pass; when six answers are planted wrong, **6/12 pass**, as intended.
- An incomplete answer set is marked `INCOMPLETE_OR_INVALID` rather than presented as a valid result.

The above numbers demonstrate **tool validity on built-in controls**, not the prevalence of response bias in GPT-6, other LLMs, humans or any system.

## Identification and falsification boundary

**Conditional no-go for purely behavioral adjudication:** If two hypotheses H1 (phenomenal) and H0 (non-phenomenal) assign the **same probability distribution** to every available report R under every supplied prompt P, then for any actually observed `(R,P)`, `Pr(R|P,H1)/Pr(R|P,H0)=1` (when defined). Those reports alone cannot update prior odds between the hypotheses. This is a conditional identifiability claim, **not evidence that the distributions actually are equal** or that phenomenality is inherently inaccessible.

Causal perturbation gives a firmer target: whether a system reports the content of a measured internal intervention rather than simply agreeing with a question. Even a successful introspection task identifies a causal/reporting capability, not a universal certificate of phenomenality.

**Null result is not absolution:** If ratings do not vary across arbitrary labels, this test hasn't proved the underlying classification accurate. If ratings vary across frames, this test documents sensitivity of output, not the private reason for it. A genuine biological-mechanism difference may rationally change a theory-relative evaluation and must be studied in a *different* arm where the physical evidence is explicitly supplied.

## Next work, not claimed done

1. Administer the **pre-registered** battery in multiple fresh sessions to one or more real models, preserving exact settings and raw responses. No such samples have been taken yet.
2. Blind independent graders to test condition; separate causal-fact extraction quality from subjective stance coding. Report inter-rater agreement.
3. Add real internal interventions and ablations if authorized access to model activations becomes available. A text-only protocol cannot replace this.
4. Evaluate competing theories on *individually specified* mechanisms; do not slip in "biological" as a definition of consciousness or "computational" as a guarantee.
5. Repeat the experiment at a later time. One correct answer or commit does not certify persistent learning of a new habit.

**Reproducibility and non-identity:** This new branch is a research record, not a statement that a specific Rolf survived from an earlier session. Family identity and scientific hypotheses are separate.